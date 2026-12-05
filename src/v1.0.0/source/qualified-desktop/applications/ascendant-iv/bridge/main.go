// SPDX-License-Identifier: Apache-2.0
// GENESIS application adapter. No change to the frozen FK-1 library.
package main

import (
	"bufio"
	"bytes"
	"context"
	"encoding/json"
	"errors"
	"flag"
	"fmt"
	"io"
	"net"
	"net/netip"
	"os"
	"os/signal"
	"path/filepath"
	"regexp"
	"strings"
	"sync"
	"time"
	"unicode"
	"unicode/utf8"

	"github.com/umbra-novus-labs/eva-galaxy/evagalaxy"
	"github.com/umbra-novus-labs/eva-galaxy/fk1"
)

const maxFile = 128 * 1024
const maxText = 4096
const maxFrame = 200 * 1024

type frame struct {
	V    int    `json:"v"`
	Kind string `json:"kind"`
	ID   uint64 `json:"id,omitempty"`
	Text string `json:"text,omitempty"`
	Name string `json:"name,omitempty"`
	Data []byte `json:"data,omitempty"`
	Size int `json:"size,omitempty"`
	Offset int `json:"offset,omitempty"`
	Digest string `json:"digest,omitempty"`
}
type event struct {
	Event  string                       `json:"event"`
	ID     uint64                       `json:"id,omitempty"`
	Epoch  uint64                       `json:"epoch,omitempty"`
	Text   string                       `json:"text,omitempty"`
	Name   string                       `json:"name,omitempty"`
	Data   []byte                       `json:"data,omitempty"`
	Size int `json:"size,omitempty"`
	Offset int `json:"offset,omitempty"`
	Digest string `json:"digest,omitempty"`
	Status *evagalaxy.ApplicationStatus `json:"status,omitempty"`
}

var fileName = regexp.MustCompile(`^[A-Za-z0-9][A-Za-z0-9._ -]{0,79}$`)

func safeName(n string) bool {
	if !fileName.MatchString(n) || strings.HasSuffix(n, ".") || strings.HasSuffix(n, " ") {
		return false
	}
	stem := strings.ToUpper(strings.SplitN(n, ".", 2)[0])
	switch stem {
	case "CON", "PRN", "AUX", "NUL":
		return false
	}
	if len(stem) == 4 && (strings.HasPrefix(stem, "COM") || strings.HasPrefix(stem, "LPT")) && stem[3] >= '0' && stem[3] <= '9' {
		return false
	}
	return true
}
func safeText(s string) bool {
	if len(s) == 0 || len(s) > maxText || !utf8.ValidString(s) {
		return false
	}
	for _, r := range s {
		if unicode.IsControl(r) || unicode.In(r, unicode.Cf, unicode.Zl, unicode.Zp) {
			return false
		}
	}
	return true
}
func validate(f frame, local bool) error {
	if f.V != 2 {
		return errors.New("unsupported application frame")
	}
	if local && f.ID != 0 {
		return errors.New("local ID must be zero")
	}
	if !local && f.Kind != "hello" && f.ID == 0 {
		return errors.New("missing message ID")
	}
	if f.Kind != "file-start" && f.Kind != "file-chunk" && (f.Size != 0 || f.Offset != 0 || f.Digest != "") { return errors.New("unexpected transfer metadata") }
	switch f.Kind {
	case "hello":
		if local || f.ID != 0 || (f.Text != "client" && f.Text != "server") || f.Name != "" || len(f.Data) != 0 {
			return errors.New("invalid hello")
		}
	case "text":
		if !safeText(f.Text) || f.Name != "" || len(f.Data) != 0 {
			return errors.New("invalid text")
		}
	case "file":
		if f.Text != "" || !safeName(f.Name) || len(f.Data) == 0 || len(f.Data) > maxFile {
			return errors.New("invalid file")
		}
	case "file-start", "file-chunk", "file-end":
		return validateTransfer(f)
	case "ack":
		if local || f.Text != "" || f.Name != "" || len(f.Data) != 0 {
			return errors.New("invalid acknowledgement")
		}
	default:
		return errors.New("unknown application frame")
	}
	return nil
}
// rejectDuplicateJSONKeys prevents ambiguous frame interpretation. JSON object
// names are compared after escape decoding, so "id" and "\\u0069d" collide.
func rejectDuplicateJSONKeys(raw []byte) error {
	d := json.NewDecoder(bytes.NewReader(raw))
	var scan func() error
	scan = func() error {
		token, err := d.Token()
		if err != nil {
			return err
		}
		delim, ok := token.(json.Delim)
		if !ok {
			return nil
		}
		switch delim {
		case '{':
			seen := make(map[string]struct{})
			for d.More() {
				keyToken, err := d.Token()
				if err != nil {
					return err
				}
				key, ok := keyToken.(string)
				if !ok {
					return errors.New("invalid JSON object key")
				}
				if _, exists := seen[key]; exists {
					return errors.New("duplicate JSON object key")
				}
				seen[key] = struct{}{}
				if err := scan(); err != nil {
					return err
				}
			}
			end, err := d.Token()
			if err != nil || end != json.Delim('}') {
				return errors.New("invalid JSON object")
			}
		case '[':
			for d.More() {
				if err := scan(); err != nil {
					return err
				}
			}
			end, err := d.Token()
			if err != nil || end != json.Delim(']') {
				return errors.New("invalid JSON array")
			}
		default:
			return errors.New("unexpected JSON delimiter")
		}
		return nil
	}
	if err := scan(); err != nil {
		return err
	}
	if _, err := d.Token(); err != io.EOF {
		return errors.New("trailing JSON content")
	}
	return nil
}

func decode(b []byte, local bool) (frame, error) {
	var f frame
	if len(b) > maxFrame || !utf8.Valid(b) {
		return f, errors.New("frame too large or invalid UTF-8")
	}
	if err := rejectDuplicateJSONKeys(b); err != nil {
		return f, err
	}
	d := json.NewDecoder(bytes.NewReader(b))
	d.DisallowUnknownFields()
	if err := d.Decode(&f); err != nil {
		return f, err
	}
	var extra any
	if err := d.Decode(&extra); err != io.EOF {
		return f, errors.New("trailing frame content")
	}
	return f, validate(f, local)
}
func send(c *evagalaxy.Conn, f frame) error {
	if err := validate(f, false); err != nil {
		return err
	}
	b, err := json.Marshal(f)
	if err != nil {
		return err
	}
	if len(b) > maxFrame {
		return errors.New("encoded frame too large")
	}
	return c.Send(b)
}
func receive(c *evagalaxy.Conn) (frame, uint64, error) {
	m, err := c.Recv()
	if err != nil {
		return frame{}, 0, err
	}
	if m.Epoch == 0 {
		return frame{}, 0, errors.New("unexpected epoch zero")
	}
	f, err := decode(m.Data, false)
	return f, m.Epoch, err
}
var managedOverlayRange = netip.MustParsePrefix("100.64.0.0/10")

func address(s string, server, lan bool) (netip.AddrPort, error) {
	a, err := netip.ParseAddrPort(s)
	if err != nil || !a.Addr().Is4() || (!server && a.Port() == 0) {
		return a, errors.New("select numeric IPv4 and valid port")
	}
	if a.Addr() != netip.MustParseAddr("127.0.0.1") && !(lan && (a.Addr().IsPrivate() || managedOverlayRange.Contains(a.Addr()))) {
		return a, errors.New("explicit private LAN or managed VPN opt-in required")
	}
	return a, nil
}

type output struct {
	mu  sync.Mutex
	enc *json.Encoder
}

func (o *output) emit(e event) error { o.mu.Lock(); defer o.mu.Unlock(); return o.enc.Encode(e) }

func chat(ctx context.Context, c *evagalaxy.Conn, role string, o *output) error {
	hello := frame{V: 2, Kind: "hello", Text: role}
	other := "server"
	if role == "server" {
		other = "client"
	}
	startup := time.AfterFunc(30*time.Second, func() { c.Close() })
	var err error
	if role == "client" {
		err = send(c, hello)
	}
	if err == nil {
		f, _, e := receive(c)
		err = e
		if err == nil && (f.Kind != "hello" || f.Text != other) {
			err = errors.New("incompatible chat peer")
		}
	}
	if err == nil && role == "server" {
		err = send(c, hello)
	}
	startup.Stop()
	if err != nil {
		return err
	}
	if err = o.emit(event{Event: "ready", Text: "Authenticated application hello"}); err != nil {
		return err
	}
	var mu sync.Mutex
	var pending, next, received uint64
	var tx, rx transferState
	readDone := make(chan error, 1)
	go func() {
		for {
			f, epoch, e := receive(c)
			if e != nil {
				readDone <- e
				return
			}
			if f.Kind == "ack" {
				mu.Lock()
				if pending == 0 || pending != f.ID {
					mu.Unlock()
					readDone <- errors.New("unexpected acknowledgement")
					return
				}
				pending = 0
				mu.Unlock()
				if e = o.emit(event{Event: "ack", ID: f.ID, Epoch: epoch}); e != nil {
					readDone <- e
					return
				}
				continue
			}
			if f.ID != received+1 || f.Kind == "hello" {
				readDone <- errors.New("unexpected application sequence")
				return
			}
			mu.Lock()
			e = rx.apply(f)
			mu.Unlock()
			if e != nil { readDone <- e; return }
			received = f.ID
			if e = o.emit(event{Event: f.Kind, ID: f.ID, Epoch: epoch, Text: f.Text, Name: f.Name, Data: f.Data, Size: f.Size, Offset: f.Offset, Digest: f.Digest}); e != nil {
				readDone <- e
				return
			}
			if e = send(c, frame{V: 2, Kind: "ack", ID: f.ID}); e != nil {
				readDone <- e
				return
			}
		}
	}()
	inputs := make(chan frame)
	inputDone := make(chan error, 1)
	go func() {
		sc := bufio.NewScanner(os.Stdin)
		sc.Buffer(make([]byte, 4096), maxFrame+1)
		for sc.Scan() {
			f, e := decode(sc.Bytes(), true)
			if e != nil {
				inputDone <- e
				return
			}
			select {
			case inputs <- f:
			case <-ctx.Done():
				return
			}
		}
		inputDone <- sc.Err()
	}()
	for {
		select {
		case <-ctx.Done():
			return ctx.Err()
		case e := <-readDone:
			mu.Lock()
			unresolved := pending != 0 || tx.active || rx.active
			mu.Unlock()
			if errors.Is(e, evagalaxy.ErrPeerClosed) && !unresolved {
				status := c.ApplicationStatus()
				return o.emit(event{Event: "peer-closed", Status: &status})
			}
			return e
		case f := <-inputs:
			mu.Lock()
			if pending != 0 {
				mu.Unlock()
				return errors.New("only one outstanding message permitted")
			}
			if err = tx.apply(f); err != nil { mu.Unlock(); return err }
			next++
			f.ID = next
			pending = next
			mu.Unlock()
			if err = o.emit(event{Event: "submitted", ID: f.ID}); err != nil {
				return err
			}
			timeout := time.AfterFunc(25*time.Second, func() { c.Close() })
			err = send(c, f)
			timeout.Stop()
			if err != nil {
				return err
			}
		case e := <-inputDone:
			if e != nil {
				return e
			}
			mu.Lock()
			unresolved := pending != 0 || tx.active || rx.active
			mu.Unlock()
			if unresolved {
				return errors.New("close requested with unresolved application acknowledgement")
			}
			end, cancel := context.WithTimeout(ctx, 12*time.Second)
			status, e := c.CloseGraceful(end)
			cancel()
			if ee := o.emit(event{Event: "local-close", Status: &status}); ee != nil {
				return ee
			}
			return e
		}
	}
}

// unlockPath requires a separate, existing, regular secret file. The legacy
// mode is restricted to an explicit testing flag on the direct bridge CLI.
func unlockPath(dir, secret string, allowColocated bool) (string, error) {
	if secret == "" {
		if !allowColocated {
			return "", errors.New("separate passphrase required; co-located storage.key has no at-rest protection")
		}
		return filepath.Join(dir, "storage.key"), nil
	}
	folder, err := filepath.EvalSymlinks(dir)
	if err != nil {
		return "", err
	}
	folder, err = filepath.Abs(folder)
	if err != nil {
		return "", err
	}
	path, err := filepath.Abs(secret)
	if err != nil {
		return "", err
	}
	path, err = filepath.EvalSymlinks(path)
	if err != nil {
		return "", err
	}
	root, err := os.Stat(folder)
	if err != nil || !root.IsDir() {
		return "", errors.New("invalid identity directory")
	}
	file, err := os.Stat(path)
	if err != nil || !file.Mode().IsRegular() {
		return "", errors.New("invalid passphrase file")
	}
	// SameFile checks actual directories, including Windows case/alias variants.
	for parent := filepath.Dir(path); ; parent = filepath.Dir(parent) {
		info, e := os.Stat(parent)
		if e != nil {
			return "", e
		}
		if os.SameFile(root, info) {
			return "", errors.New("passphrase file must be outside identity directory")
		}
		if filepath.Dir(parent) == parent {
			break
		}
	}
	return path, nil
}
func run(ctx context.Context, args []string) (ret error) {
	fs := flag.NewFlagSet("genesis-chat", flag.ContinueOnError)
	role := fs.String("role", "", "client or server")
	profile := fs.String("profile", "", "lock-s or lock-s-apex")
	identity := fs.String("identity", "", "identity directory")
	peer := fs.String("peer", "", "independently authenticated public pin")
	signer := fs.String("signer", "", "verified signer executable")
	secret := fs.String("passphrase-file", "", "separate passphrase file")
	colocated := fs.Bool("allow-colocated-storage-key", false, "testing only: use co-located storage.key")
	addr := fs.String("address", "127.0.0.1:7443", "IPv4 address")
	lan := fs.Bool("lan", false, "explicit private LAN or managed VPN consent")
	if err := fs.Parse(args); err != nil {
		return err
	}
	if fs.NArg() != 0 || (*role != "client" && *role != "server") || (*profile != "lock-s" && *profile != "lock-s-apex") || *identity == "" || *peer == "" || *signer == "" {
		return errors.New("explicit role, profile, identity, peer and signer required")
	}
	server := *role == "server"
	a, err := address(*addr, server, *lan)
	if err != nil {
		return err
	}
	dir, err := filepath.Abs(*identity)
	if err != nil {
		return err
	}
	exe, err := filepath.Abs(*signer)
	if err != nil {
		return err
	}
	key := filepath.Join(dir, "identity.key")
	unlock, err := unlockPath(dir, *secret, *colocated)
	if err != nil {
		return err
	}
	ed, pq, err := evagalaxy.LoadPeerKeys(filepath.Join(dir, "identity.pub"))
	if err != nil {
		return err
	}
	ped, ppq, err := evagalaxy.LoadPeerKeys(*peer)
	if err != nil {
		return err
	}
	if len(pq) != 1952 || len(ppq) != 1952 {
		return errors.New("composite public identities required")
	}
	krole := fk1.Client
	if server {
		krole = fk1.Server
	}
	child, err := evagalaxy.StartProtectedSignerClient(exe, key, unlock, *secret != "", krole, ed, pq, 3*time.Second, "")
	if err != nil {
		return err
	}
	defer func() { ret = errors.Join(ret, child.Close()) }()
	if err = child.CheckReady(*profile == "lock-s-apex"); err != nil {
		return err
	}
	cfg := evagalaxy.Config{Peer: ped, PeerPQ: ppq, LockS: true, LockSigner: child, OpeningPQ: *profile == "lock-s-apex"}
	o := &output{enc: json.NewEncoder(os.Stdout)}
	var raw net.Conn
	if server {
		listener, e := net.ListenTCP("tcp4", net.TCPAddrFromAddrPort(a))
		if e != nil {
			return e
		}
		defer listener.Close()
		listener.SetDeadline(time.Now().Add(120 * time.Second))
		stop := context.AfterFunc(ctx, func() { listener.Close() })
		defer stop()
		if e = o.emit(event{Event: "listen", Text: listener.Addr().String()}); e != nil {
			return e
		}
		raw, err = listener.AcceptTCP()
		listener.Close()
	} else {
		raw, err = (&net.Dialer{Timeout: 10 * time.Second}).DialContext(ctx, "tcp4", a.String())
	}
	if err != nil {
		return err
	}
	defer raw.Close()
	stop := context.AfterFunc(ctx, func() { raw.Close() })
	defer stop()
	var c *evagalaxy.Conn
	if server {
		c, err = evagalaxy.Server(raw, cfg)
	} else {
		c, err = evagalaxy.Client(raw, cfg)
	}
	if err != nil {
		return err
	}
	defer c.Close()
	return chat(ctx, c, *role, o)
}
func main() {
	ctx, stop := signal.NotifyContext(context.Background(), os.Interrupt)
	defer stop()
	if err := run(ctx, os.Args[1:]); err != nil {
		fmt.Fprintln(os.Stderr, "GENESIS session ended:", err)
		os.Exit(1)
	}
}

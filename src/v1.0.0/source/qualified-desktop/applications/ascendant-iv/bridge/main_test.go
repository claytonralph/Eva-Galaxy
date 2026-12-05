// SPDX-License-Identifier: Apache-2.0
package main

import (
	"os"
	"path/filepath"
	"strings"
	"testing"
)

func TestFramePolicy(t *testing.T) {
	for _, f := range []frame{{V: 2, Kind: "text", Text: "café"}, {V: 2, Kind: "file", Name: "test.bin", Data: []byte{1, 2}}} {
		if e := validate(f, true); e != nil {
			t.Fatal(e)
		}
	}
	for _, f := range []frame{{V: 2, Kind: "file", Name: "../x", Data: []byte{1}}, {V: 2, Kind: "file", Name: "CON.txt", Data: []byte{1}}, {V: 2, Kind: "file", Name: "x", Data: make([]byte, maxFile+1)}, {V: 2, Kind: "text", Text: "a\u202eb"}, {V: 2, Kind: "text", Text: strings.Repeat("a", maxText+1)}, {V: 2, Kind: "ack", ID: 1}} {
		if validate(f, true) == nil {
			t.Fatalf("invalid frame accepted: %s", f.Kind)
		}
	}
	if _, e := decode([]byte(`{"v":2,"kind":"text","text":"ok","extra":1}`), true); e == nil {
		t.Fatal("unknown field accepted")
	}
}
func TestDecodeRejectsDuplicateJSONKeys(t *testing.T) {
	for _, raw := range []string{
		`{"v":2,"kind":"text","text":"first","text":"second"}`,
		`{"v":2,"kind":"text","text":"first","\u0074ext":"second"}`,
	} {
		if _, err := decode([]byte(raw), true); err == nil {
			t.Fatalf("duplicate JSON key accepted: %s", raw)
		}
	}
	if _, err := decode([]byte(`{"v":2,"kind":"text","text":"synthetic café"}`), true); err != nil {
		t.Fatalf("valid UTF-8 frame rejected: %v", err)
	}
}

func TestAddressPolicy(t *testing.T) {
	if _, e := address("127.0.0.1:0", true, false); e != nil {
		t.Fatal(e)
	}
	if _, e := address("192.168.1.1:7443", false, true); e != nil {
		t.Fatal(e)
	}
	for _, a := range []string{"0.0.0.0:1", "8.8.8.8:1", "localhost:1", "[::1]:1"} {
		if _, e := address(a, true, true); e == nil {
			t.Fatal("unexpected address accepted", a)
		}
	}
}

func TestSeparateUnlock(t *testing.T) {
	dir := t.TempDir()
	if _, err := unlockPath(dir, "", false); err == nil {
		t.Fatal("missing secret accepted")
	}
	inside := filepath.Join(dir, "inside.pass")
	if err := os.WriteFile(inside, []byte("synthetic fixture"), 0600); err != nil {
		t.Fatal(err)
	}
	if _, err := unlockPath(dir, inside, false); err == nil {
		t.Fatal("inside secret accepted")
	}
	if _, err := unlockPath(dir, inside, true); err == nil {
		t.Fatal("testing flag bypassed separate path")
	}
	outside := filepath.Join(t.TempDir(), "separate.pass")
	if err := os.WriteFile(outside, []byte("synthetic fixture"), 0600); err != nil {
		t.Fatal(err)
	}
	if _, err := unlockPath(dir, outside, false); err != nil {
		t.Fatal(err)
	}
	if path, err := unlockPath(dir, "", true); err != nil || path != filepath.Join(dir, "storage.key") {
		t.Fatal("explicit testing compatibility refused")
	}
}

func TestManagedOverlayAddressPolicy(t *testing.T) {
    for _, s := range []string{"100.64.0.1:7443","100.127.255.254:7443"} {
        for _, server := range []bool{true,false} {
            if _, err := address(s, server, true); err != nil { t.Fatal(err) }
            if _, err := address(s, server, false); err == nil { t.Fatal("overlay accepted without consent") }
        }
    }
    for _, s := range []string{"100.63.255.254:7443","100.128.0.1:7443","0.0.0.0:7443","224.0.0.1:7443","192.0.2.1:7443","100.64.0.1:0"} {
        if _, err := address(s, false, true); err == nil { t.Fatal("disallowed endpoint",s) }
    }
}

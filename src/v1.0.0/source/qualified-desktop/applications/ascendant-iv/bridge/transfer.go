// SPDX-License-Identifier: Apache-2.0
package main

import (
    "encoding/hex"
    "crypto/sha256"
    "errors"
    "hash"
    "regexp"
)

const chunkSize = 64 * 1024
const maxTransfer = 8 * 1024 * 1024
var digestPattern = regexp.MustCompile("^[0-9a-f]{64}$")

func validateTransfer(f frame) error {
    if f.Text != "" { return errors.New("unexpected transfer text") }
    switch f.Kind {
    case "file-start":
        if !safeName(f.Name) || f.Size <= maxFile || f.Size > maxTransfer || f.Offset != 0 || len(f.Data) != 0 || !digestPattern.MatchString(f.Digest) { return errors.New("invalid transfer start") }
    case "file-chunk":
        if f.Name != "" || f.Size != 0 || f.Digest != "" || f.Offset < 0 || f.Offset >= maxTransfer || len(f.Data) == 0 || len(f.Data) > chunkSize { return errors.New("invalid transfer chunk") }
    case "file-end":
        if f.Name != "" || f.Size != 0 || f.Digest != "" || f.Offset != 0 || len(f.Data) != 0 { return errors.New("invalid transfer end") }
    default:
        return errors.New("unknown transfer frame")
    }
    return nil
}

// Only byte count and incremental hash are retained by the bridge.
// No destination path or automatic file creation is involved.
type transferState struct {
    active bool
    total, count int
    digest string
    hasher hash.Hash
}

func (s *transferState) apply(f frame) error {
    switch f.Kind {
    case "file-start":
        if s.active { return errors.New("transfer already active") }
        if err := validateTransfer(f); err != nil { return err }
        *s = transferState{active:true,total:f.Size,digest:f.Digest,hasher:sha256.New()}
    case "file-chunk":
        if err := validateTransfer(f); err != nil { return err }
        if !s.active || f.Offset != s.count { return errors.New("unexpected chunk offset") }
        remaining := s.total - s.count
        expected := chunkSize
        if remaining < expected { expected = remaining }
        if expected <= 0 || len(f.Data) != expected { return errors.New("incorrect chunk length") }
        s.hasher.Write(f.Data)
        s.count += len(f.Data)
    case "file-end":
        if err := validateTransfer(f); err != nil { return err }
        if !s.active || s.count != s.total || hex.EncodeToString(s.hasher.Sum(nil)) != s.digest { return errors.New("incomplete or mismatched transfer") }
        *s = transferState{}
    case "text", "file":
        if s.active { return errors.New("finish transfer before another record") }
    default:
        return errors.New("unexpected transfer state input")
    }
    return nil
}

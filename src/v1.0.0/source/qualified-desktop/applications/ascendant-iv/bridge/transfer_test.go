// SPDX-License-Identifier: Apache-2.0
package main
import (
    "bytes"
    "crypto/sha256"
    "fmt"
    "testing"
)
func TestTransferBoundaries(t *testing.T) {
    for _, n := range []int{maxFile+1, 1024*1024+17, maxTransfer} {
        data := bytes.Repeat([]byte{42}, n)
        start := frame{V:2,Kind:"file-start",Name:"sample.bin",Size:n,Digest:fmt.Sprintf("%x",sha256.Sum256(data))}
        var s transferState
        if err := s.apply(start); err != nil { t.Fatal(err) }
        for off:=0; off<n; {
            end:=off+chunkSize
            if end>n { end=n }
            if err:=s.apply(frame{V:2,Kind:"file-chunk",Offset:off,Data:data[off:end]}); err!=nil { t.Fatal(err) }
            off=end
        }
        if err:=s.apply(frame{V:2,Kind:"file-end"}); err!=nil || s.active { t.Fatalf("end: %v",err) }
    }
}
func TestTransferStateRejections(t *testing.T) {
    data:=bytes.Repeat([]byte{7},maxFile+1)
    start:=frame{V:2,Kind:"file-start",Name:"sample.bin",Size:len(data),Digest:fmt.Sprintf("%x",sha256.Sum256(data))}
    var s transferState
    if err:=s.apply(start); err!=nil { t.Fatal(err) }
    bad:=[]frame{
        start,
        {V:2,Kind:"file-chunk",Offset:1,Data:data[:chunkSize]},
        {V:2,Kind:"file-chunk",Data:data[:1]},
        {V:2,Kind:"file-end"},
        {V:2,Kind:"text",Text:"not while active"},
    }
    for _, f:=range bad { if s.apply(f)==nil { t.Fatalf("accepted %s",f.Kind) } }
    for off:=0;off<len(data); {
        end:=off+chunkSize
        if end>len(data) {end=len(data)}
        chunk:=append([]byte(nil),data[off:end]...)
        chunk[0]^=1
        if e:=s.apply(frame{V:2,Kind:"file-chunk",Offset:off,Data:chunk}); e!=nil {t.Fatal(e)}
        off=end
    }
    if s.apply(frame{V:2,Kind:"file-end"})==nil {t.Fatal("wrong digest accepted")}
    for _, n:=range []int{0,maxFile,maxTransfer+1} {
        f:=start;f.Size=n
        if validate(f,true)==nil {t.Fatal("bad transfer size")}
    }
    if validate(frame{V:1,Kind:"text",Text:"old protocol"},false)==nil {t.Fatal("old version accepted")}
}

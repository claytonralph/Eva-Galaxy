# SPDX-License-Identifier: Apache-2.0
import io
from pathlib import Path
import stat
import tempfile
import unittest
import zipfile
import warnings
from release_verify import *
from native_source_rebuild import desktop_sources, git_blob, native_environment

class ReleaseChecks(unittest.TestCase):
    def test_safe_path(self): self.assertEqual(safe_name('a/b.txt',True),'a/b.txt')
    def test_traversal(self):
        for p in ('../a','a/../b','/a','a\\b','C:a','a//b','a/./b','a\x01b'):
            with self.subTest(p=p),self.assertRaises(ValueError):safe_name(p)
    def test_windows_reserved(self):
        for p in ('a/CON.txt','NUL','AUX.txt','COM1.dll','lpt²','x.','a ','a<b','a|b'):
            with self.subTest(p=p),self.assertRaises(ValueError):safe_name(p,True)
    def test_duplicate_manifest(self):
        with self.assertRaises(ValueError):manifest((('a'*64+'  a\n')*2).encode())
    def test_windows_case_duplicate(self):
        with self.assertRaises(ValueError):manifest(('a'*64+'  File\n'+'b'*64+'  file\n').encode(),True)
    def test_manifest_bad_hash(self):
        with self.assertRaises(ValueError):manifest(b'invalid  a\n')
    def test_manifest_empty(self):
        with self.assertRaises(ValueError):manifest(b'')
    def test_manifest_valid(self):self.assertEqual(manifest(('a'*64+'  a\n').encode()),{'a':'a'*64})
    def archive(self,rows,files,extra=None):
        tmp=tempfile.TemporaryDirectory();self.addCleanup(tmp.cleanup);p=Path(tmp.name)/'test.zip'
        with zipfile.ZipFile(p,'w') as z:
            for k,v in files.items():z.writestr(k,v)
            z.writestr('SHA256SUMS.txt',''.join(h+'  '+n+'\n' for n,h in rows.items()))
            if extra:extra(z)
        return p
    def test_valid_archive(self):
        p=self.archive({'a':sha(b'hello')},{'a':b'hello'});self.assertEqual(verify_archive(p,digest(p),1,'SHA256SUMS.txt'),{'a':sha(b'hello')})
    def test_wrong_archive_pin(self):
        p=self.archive({'a':sha(b'x')},{'a':b'x'});self.assertRaises(ValueError,verify_archive,p,'0'*64,1,'SHA256SUMS.txt')
    def test_wrong_count(self):
        p=self.archive({'a':sha(b'x')},{'a':b'x'});self.assertRaises(ValueError,verify_archive,p,digest(p),2,'SHA256SUMS.txt')
    def test_wrong_content(self):
        p=self.archive({'a':sha(b'x')},{'a':b'y'});self.assertRaises(ValueError,verify_archive,p,digest(p),1,'SHA256SUMS.txt')
    def test_extra_file(self):
        p=self.archive({'a':sha(b'x')},{'a':b'x','extra':b'y'});self.assertRaises(ValueError,verify_archive,p,digest(p),1,'SHA256SUMS.txt')
    def test_missing_file(self):
        p=self.archive({'a':sha(b'x')},{});self.assertRaises(ValueError,verify_archive,p,digest(p),1,'SHA256SUMS.txt')
    def test_duplicate_zip(self):
        with warnings.catch_warnings():
            warnings.simplefilter('ignore');p=self.archive({'a':sha(b'x')},{'a':b'x'},lambda z:z.writestr('a',b'x'))
        self.assertRaises(ValueError,verify_archive,p,digest(p),1,'SHA256SUMS.txt')
    def test_symlink(self):
        def extra(z):
            info=zipfile.ZipInfo('link');info.create_system=3;info.external_attr=(stat.S_IFLNK|0o777)<<16;z.writestr(info,'a')
        p=self.archive({'a':sha(b'x')},{'a':b'x'},extra);self.assertRaises(ValueError,verify_archive,p,digest(p),1,'SHA256SUMS.txt')
    def test_manifest_pin(self):
        p=self.archive({'a':sha(b'x')},{'a':b'x'});self.assertRaises(ValueError,verify_archive,p,digest(p),1,'SHA256SUMS.txt',manifest_pin='0'*64)
    def test_git_blob(self):self.assertEqual(git_blob(b''),'e69de29bb2d1d6434b8b29ae775ad8c2e48c5391')
    def test_source_incomplete(self):
        p=self.archive({},{});self.assertRaises(ValueError,desktop_sources,p)
    def test_build_offline(self):
        e=native_environment();self.assertEqual((e['GOTOOLCHAIN'],e['GOPROXY'],e['GOSUMDB'],e['CGO_ENABLED']),('local','off','off','0'))

if __name__=='__main__':unittest.main()

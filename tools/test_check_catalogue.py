"""Offline regression tests for the existing public catalogue validator."""
import contextlib
import io
from pathlib import Path
import tempfile
import unittest
from check_catalogue import check

CAT = 'docs/PUBLIC-REPOSITORIES-2026-12-20.md'
ROW = '| [Example](https://github.com/HenricHuntsman/Example) | synthetic project | — |'
FORK_ROW = '| [Example](https://github.com/HenricHuntsman/Example) | synthetic project | [upstream](https://github.com/example/parent) |'
URL = 'https://github.com/HenricHuntsman/Example'

class CatalogueTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root=Path(self.tmp.name)/'repo'
        self.root.mkdir()
        (self.root/'docs').mkdir()
        self.profile=self.root/'README.md'
        self.catalogue=self.root/CAT
        self.profile.write_text(f'[Catalogue]({CAT})\n',encoding='utf-8')
        self.write_catalogue(ROW)
    def write_catalogue(self,rows,count=1):
        self.catalogue.write_text(f'# Public catalogue\n{count} selected repositories\n\n| Repository | Description | Upstream |\n| --- | --- | --- |\n{rows}\n',encoding='utf-8')
    def run_check(self,public=None):
        with contextlib.redirect_stdout(io.StringIO()) as out:
            check(self.root,public)
        return out.getvalue()
    def test_valid_independent(self):
        self.assertIn('1 unique projects',self.run_check({URL:False}))
    def test_valid_fork(self):
        self.write_catalogue(FORK_ROW)
        self.assertIn('1 unique projects',self.run_check({URL:True}))
    def test_link_only(self):
        self.assertIn('1 local file links checked',self.run_check())
    def test_missing_local_link(self):
        self.profile.write_text(self.profile.read_text()+'[missing](missing.md)\n')
        with self.assertRaisesRegex(ValueError,'missing or invalid file link'): self.run_check()
    def test_escaping_local_link(self):
        (self.root.parent/'outside.md').write_text('synthetic outside')
        self.profile.write_text(self.profile.read_text()+'[outside](../outside.md)\n')
        with self.assertRaisesRegex(ValueError,'missing or invalid file link'): self.run_check()
    def test_symlink_escape(self):
        (self.root.parent/'outside.md').write_text('synthetic outside')
        (self.root/'alias.md').symlink_to('../outside.md')
        self.profile.write_text(self.profile.read_text()+'[outside](alias.md)\n')
        with self.assertRaisesRegex(ValueError,'missing or invalid file link'): self.run_check()
    def test_duplicate_case_insensitive(self):
        self.write_catalogue(ROW+'\n'+ROW.replace('/Example)','/example)'),2)
        with self.assertRaisesRegex(ValueError,'repeats a project'): self.run_check()
    def test_wrong_count(self):
        self.write_catalogue(ROW,2)
        with self.assertRaisesRegex(ValueError,'count does not match'): self.run_check()
    def test_missing_public_repo(self):
        with self.assertRaisesRegex(ValueError,'absent from the public'): self.run_check({})
    def test_fork_mismatch(self):
        with self.assertRaisesRegex(ValueError,'inconsistent fork attribution'): self.run_check({URL:True})
        self.write_catalogue(FORK_ROW)
        with self.assertRaisesRegex(ValueError,'inconsistent fork attribution'): self.run_check({URL:False})
    def test_invalid_upstream(self):
        self.write_catalogue(ROW.replace('—','not an upstream'))
        with self.assertRaisesRegex(ValueError,'upstream link or an em dash'): self.run_check()
    def test_missing_description(self):
        self.write_catalogue(ROW.replace('synthetic project',''))
        with self.assertRaisesRegex(ValueError,'needs a project, description'): self.run_check()
    def test_missing_dated_catalogue(self):
        self.profile.write_text('# No catalogue')
        with self.assertRaisesRegex(ValueError,'must link a dated public catalogue'): self.run_check()
    def test_latest_dated_catalogue(self):
        newer=self.root/'docs/PUBLIC-REPOSITORIES-2026-12-26.md'
        newer.write_text(self.catalogue.read_text().replace('1 selected','2 selected'))
        self.profile.write_text(self.profile.read_text()+'[Newest](docs/PUBLIC-REPOSITORIES-2026-12-26.md)\n')
        with self.assertRaisesRegex(ValueError,'count does not match'):self.run_check()

if __name__=='__main__':
    unittest.main()

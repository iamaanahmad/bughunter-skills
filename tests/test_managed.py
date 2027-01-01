from pathlib import Path
import contextlib
import io
import json
import tempfile
import unittest
from bughunter import managed
from bughunter.cli import main

class TestManaged(unittest.TestCase):
    def setUp(self):self.tmp=tempfile.TemporaryDirectory();self.root=Path(self.tmp.name)/'dest'
    def tearDown(self):self.tmp.cleanup()
    def cli(self,*args):
        with contextlib.redirect_stdout(io.StringIO()),contextlib.redirect_stderr(io.StringIO()):return main(list(args))
    def test_default_review_only_and_project_scope(self):
        self.assertEqual(self.cli('install','--agent','agents','--target',str(self.root)),0)
        dest=self.root/'.agents/skills';self.assertEqual(len(list(dest.glob('*/SKILL.md'))),6)
        self.assertTrue((dest/'authorized-review-plan/SKILL.md').is_file());self.assertTrue((dest/'BUGHUNTER-NOTICE.txt').exists())
        self.assertEqual(self.cli('doctor','--agent','agents','--target',str(self.root)),0)
    def test_dry_run_does_not_create(self):
        self.assertEqual(self.cli('install','--agent','claude','--dest',str(self.root),'--dry-run'),0);self.assertFalse(self.root.exists())
    def test_collision_preserves_user_files(self):
        f=self.root/'authorized-review-plan/SKILL.md';f.parent.mkdir(parents=True);f.write_text('custom');extra=f.parent/'notes.txt';extra.write_text('keep')
        self.assertEqual(self.cli('install','--agent','claude','--dest',str(self.root)),2);self.assertEqual(f.read_text(),'custom');self.assertEqual(extra.read_text(),'keep');self.assertFalse((self.root/managed.MANIFEST).exists())
    def test_uninstall_preserves_changes_and_unrelated(self):
        self.assertEqual(self.cli('install','--agent','agents','--dest',str(self.root)),0);f=self.root/'authorized-review-plan/SKILL.md';f.write_text('custom');extra=f.parent/'notes.txt';extra.write_text('keep')
        self.assertEqual(self.cli('doctor','--agent','agents','--dest',str(self.root)),1)
        self.assertEqual(self.cli('uninstall','--agent','agents','--dest',str(self.root)),0);self.assertEqual(f.read_text(),'custom');self.assertEqual(extra.read_text(),'keep');self.assertFalse((self.root/'triage-validation/SKILL.md').exists())
    def test_idempotent_reinstall(self):
        for _ in range(2):self.assertEqual(self.cli('install','--agent','agents','--dest',str(self.root)),0)
    def test_managed_update_only(self):
        files={'demo/file':b'old'};prev,actions=managed.plan(self.root,files);managed.apply(self.root,files,prev,actions)
        files={'demo/file':b'new'};prev,actions=managed.plan(self.root,files);self.assertEqual(actions,[('update','demo/file')]);managed.apply(self.root,files,prev,actions);self.assertEqual((self.root/'demo/file').read_bytes(),b'new')
    def test_all_destination_override_rejected(self):
        self.assertEqual(self.cli('install','--agent','all','--dest',str(self.root)),2);self.assertFalse(self.root.exists())
    def test_symlinks_rejected(self):
        target=Path(self.tmp.name)/'outside';target.mkdir();self.root.mkdir()
        try:(self.root/'demo').symlink_to(target,target_is_directory=True)
        except (OSError,NotImplementedError):self.skipTest('Symlinks unavailable')
        with self.assertRaises(ValueError):managed.plan(self.root,{'demo/file':b'content'})
        self.assertFalse((target/'file').exists())
    def test_manifest_path_escape_rejected(self):
        self.root.mkdir();(self.root/managed.MANIFEST).write_text(json.dumps({'schema':1,'files':{'../unsafe':'0'*64}}))
        with self.assertRaises(ValueError):managed.load_manifest(self.root)
    def test_invalid_source_fails(self):
        self.assertEqual(self.cli('install','--agent','agents','--dest',str(self.root),'--skills-dir',str(self.root)),2)
    def test_explicit_skill_selection(self):
        self.assertEqual(self.cli('install','--agent','generic','--dest',str(self.root),'--skill','authorized-review-plan'),0)
        self.assertEqual(len(list(self.root.glob('skills/*/SKILL.md'))),1)

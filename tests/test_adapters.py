from pathlib import Path
import tempfile
import unittest
import yaml
from bughunter import adapters
from bughunter.skillset import discover_skills

SKILLS=Path(__file__).resolve().parents[1]/'skills'

class TestAdapters(unittest.TestCase):
    def test_all_rendered_yaml_valid_and_metadata_namespaced(self):
        skills=discover_skills(str(SKILLS))
        for s in skills:
            raw=adapters.render_skill_md(s)
            fm=yaml.safe_load(raw.split('---\n',2)[1]);self.assertEqual(fm['name'],s.name);self.assertIsInstance(fm['description'],str)
            self.assertLessEqual(len(fm['description']),1024);self.assertIn('Authorized security review only',raw)
            self.assertLessEqual(set(fm),{'name','description','license','metadata'})

    def test_native_copy_preserves_assets_in_staging(self):
        # A harmless synthetic resource, not an invocation of bundled scripts.
        from bughunter.skillset import load_skill
        with tempfile.TemporaryDirectory() as t:
            root=Path(t);source=root/'demo';source.mkdir();(source/'SKILL.md').write_text('---\nname: demo\ndescription: Read-only fixture\n---\n# Demo\n');(source/'references').mkdir();(source/'references'/'notes.md').write_text('test notes')
            s=load_skill(str(source/'SKILL.md'))
            for i,fn in enumerate([adapters.install_agents_skills,adapters.install_kiro,adapters.install_windsurf,adapters.install_antigravity,adapters.install_hermes]):
                d=root/f'dest-{i}';self.assertEqual(fn([s],str(d)),1);self.assertEqual((d/'demo/references/notes.md').read_text(),'test notes')

    def test_generic_catalog(self):
        with tempfile.TemporaryDirectory() as t:
            skills=discover_skills(str(SKILLS));adapters.install_generic(skills[:1],t);self.assertTrue((Path(t)/'INDEX.md').exists())

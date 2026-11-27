import os
import shutil
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from bughunter import adapters
from bughunter.skillset import discover_skills

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS_DIR = os.path.join(REPO, "skills")


class TestAdapters(unittest.TestCase):
    def setUp(self):
        self.skills = discover_skills(SKILLS_DIR)
        self.tmp = tempfile.mkdtemp(prefix="bughunter-test-")

    def tearDown(self):
        shutil.rmtree(self.tmp, ignore_errors=True)

    def test_claude_code_copies_verbatim(self):
        dest = os.path.join(self.tmp, "claude")
        n = adapters.install_claude_code(self.skills, SKILLS_DIR, dest)
        self.assertEqual(n, len(self.skills))
        sample = self.skills[0]
        out_path = os.path.join(dest, sample.dir_name, "SKILL.md")
        self.assertTrue(os.path.isfile(out_path))

    def test_agents_skills_truncates_for_codex(self):
        dest = os.path.join(self.tmp, "agents")
        adapters.install_agents_skills(self.skills, dest, truncate_for_codex=True)
        for skill in self.skills:
            out_path = os.path.join(dest, skill.dir_name, "SKILL.md")
            with open(out_path, encoding="utf-8") as fh:
                content = fh.read()
            for line in content.split("\n"):
                if line.startswith("description:"):
                    desc_val = line[len("description:"):].strip()
                    self.assertLessEqual(len(desc_val), 1026)  # + quotes

    def test_kiro_writes_auto_inclusion_and_catalog(self):
        dest = os.path.join(self.tmp, "kiro-steering")
        n = adapters.install_kiro(self.skills, dest)
        adapters.write_kiro_index(self.skills, dest)
        self.assertEqual(n, len(self.skills))
        self.assertTrue(os.path.isfile(os.path.join(dest, "bughunter-catalog.md")))
        sample = self.skills[0]
        with open(os.path.join(dest, f"{sample.dir_name}.md"), encoding="utf-8") as fh:
            content = fh.read()
        self.assertIn("inclusion: auto", content)

    def test_windsurf_rules_respect_char_budget(self):
        dest = os.path.join(self.tmp, "windsurf-rules")
        adapters.install_windsurf(self.skills, dest)
        for fname in os.listdir(dest):
            with open(os.path.join(dest, fname), encoding="utf-8") as fh:
                content = fh.read()
            self.assertLessEqual(len(content), adapters.WINDSURF_RULE_CHAR_LIMIT + 400)

    def test_generic_pack_writes_index(self):
        dest = os.path.join(self.tmp, "generic")
        n = adapters.install_generic(self.skills, dest)
        self.assertEqual(n, len(self.skills))
        self.assertTrue(os.path.isfile(os.path.join(dest, "INDEX.md")))


if __name__ == "__main__":
    unittest.main()

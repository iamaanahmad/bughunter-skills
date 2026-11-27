import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from bughunter.skillset import discover_skills

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS_DIR = os.path.join(REPO, "skills")


class TestSkillset(unittest.TestCase):
    def test_discovers_all_skills(self):
        skills = discover_skills(SKILLS_DIR)
        self.assertGreaterEqual(len(skills), 80)

    def test_every_skill_has_name_and_description(self):
        for skill in discover_skills(SKILLS_DIR):
            self.assertTrue(skill.name, f"missing name: {skill.path}")
            self.assertTrue(skill.description, f"missing description: {skill.path}")

    def test_name_matches_directory(self):
        for skill in discover_skills(SKILLS_DIR):
            self.assertEqual(skill.name, skill.dir_name, skill.path)

    def test_description_under_codex_limit_or_known_exception(self):
        grandfathered = {"bug-bounty", "bb-local-toolkit", "osint-methodology"}
        for skill in discover_skills(SKILLS_DIR):
            if skill.name in grandfathered:
                continue
            self.assertLessEqual(len(skill.description), 1024, skill.name)


if __name__ == "__main__":
    unittest.main()

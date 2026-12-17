import unittest
from meteorology_agent_skill import skill_module

class TestSkillModule(unittest.TestCase):
    def test_get_skill_module(self):
        skill_module_instance = skill_module.get_skill_module()
        self.assertIsInstance(skill_module_instance, skill_module.SkillModule)

    def test_skill(self):
        skill_module_instance = skill_module.get_skill_module()
        skill_description = skill_module_instance.skill()
        self.assertIn("name", skill_description)
        self.assertEqual(skill_description["name"], "Meteorology Agent Skill")
        self.assertIn("description", skill_description)
        self.assertEqual(skill_description["description"], "A skill for weather station observations")
        self.assertIn("capabilities", skill_description)
        self.assertEqual(len(skill_description["capabilities"]), 2)

if __name__ == "__main__":
    unittest.main()

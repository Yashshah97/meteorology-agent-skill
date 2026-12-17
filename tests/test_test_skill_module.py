"""Smoke tests for test_skill_module."""
import unittest

from meteorology_agent_skill import test_skill_module


class TestModule(unittest.TestCase):
    def test_module_loads(self):
        self.assertTrue(hasattr(test_skill_module, '__doc__'))

    def test_public_api_exists(self):
        public = [n for n in dir(test_skill_module) if not n.startswith('_')]
        self.assertTrue(public)


if __name__ == "__main__":
    unittest.main()

"""Smoke tests for test_agent."""
import unittest

from meteorology_agent_skill import test_agent


class TestModule(unittest.TestCase):
    def test_module_loads(self):
        self.assertTrue(hasattr(test_agent, '__doc__'))

    def test_public_api_exists(self):
        public = [n for n in dir(test_agent) if not n.startswith('_')]
        self.assertTrue(public)


if __name__ == "__main__":
    unittest.main()

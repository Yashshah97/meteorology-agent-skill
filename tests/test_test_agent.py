import unittest
from meteorology_agent_skill import test_agent

class TestTestAgentModule(unittest.TestCase):
    def test_module_imports(self):
        from .agent import MeteorologyAI_Agent_Skill as Agent

    def test_test_agent_runs(self):
        test_agent()

if __name__ == "__main__":
    unittest.main(argv=[__file__])

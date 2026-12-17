"""
Integration tests for the LLM AI agent implementation.

This module contains integration tests for the MeteorologyAI-Agent skill,
ensuring correct behavior when interacting with an LLM AI agent.
"""

import unittest
from io import StringIO
import sys

class TestMeteorologyAgentSkill(unittest.TestCase):
    def test_agent(self):
        # Set up a mock agent output stream
        output = StringIO()

        # Create and run the meteorology agent skill
        from .agent import MeteorologyAI_Agent_Skill as Agent
        agent = Agent()
        agent.run(output)

        # Check that the agent has written some output to the stream
        self.assertGreater(len(output.getvalue()), 0)

if __name__ == "__main__":
    unittest.main(argv=[sys.argv[0]])

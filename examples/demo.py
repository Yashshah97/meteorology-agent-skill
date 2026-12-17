"""Demo for Meteorology Ai Agent Skill."""

import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))

import meteorology_agent_skill

print("Meteorology Ai Agent Skill", "v" + meteorology_agent_skill.__version__)
print("modules:", [m for m in dir(meteorology_agent_skill) if not m.startswith('_')])

# Meteorology Ai Agent Skill

This is a self-contained AI agent skill for processing and analyzing weather station data, designed to be easily discovered and integrated into larger language models. Built from the ground up in pure Python, it includes comprehensive testing and documentation to ensure seamless integration and reliable performance. By leveraging this skill, developers can enhance their applications with accurate and timely weather insights.

## What makes it unique

Combines weather station observations with a self-describing skill module an LLM agent can discover and invoke — a niche where few ready-made tools exist.

## Features

- **`meteorology_agent_skill/skill_module.py`** — Self-describing skill module for LLM agent discovery
- **`meteorology_agent_skill/agent.py`** — LLM AI agent implementation interacting with the skill module
- **`meteorology_agent_skill/observation_model.py`** — Data model representing weather station observations
- **`meteorology_agent_skill/test_skill_module.py`** — Unit tests for the self-describing skill module
- **`meteorology_agent_skill/test_agent.py`** — Integration tests for the LLM AI agent implementation
- **`meteorology_agent_skill/core.py`** — main domain logic and public entry points

## Tech stack

- **Python 3** — pure standard library, **zero external dependencies**
- **unittest** for the test suite (6/6 module suites passing)
- Local-first: no network calls, no API keys, runs anywhere Python runs

## How to run

```bash
git clone https://github.com/Yashshah97/meteorology-agent-skill.git
cd meteorology-agent-skill

# run the demo
python3 examples/demo.py

# run the tests
python3 -m unittest discover -s tests -t .
```

No installation step is needed — there is nothing to `pip install`.

## Project structure

```
meteorology-agent-skill/
├── meteorology_agent_skill/
│   ├── skill_module.py
│   ├── agent.py
│   ├── observation_model.py
│   ├── test_skill_module.py
│   ├── test_agent.py
│   ├── core.py
├── tests/               # unittest suite (verified passing)
├── examples/demo.py     # runnable demo (verified)
├── docs/
└── README.md
```

See [docs/PLAN.md](docs/PLAN.md) for the architecture and
[docs/usage.md](docs/usage.md) for API notes.

## About

Domain: **meteorology** · Archetype: **agent-skill** ·
Built autonomously by JARVIS on 2026-12-17. MIT licensed.

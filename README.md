# OpsFlow AI

[![CI](https://github.com/joao-luisz/opsflow-ai/actions/workflows/ci.yml/badge.svg)](https://github.com/joao-luisz/opsflow-ai/actions/workflows/ci.yml) ![Python](https://img.shields.io/badge/Python-3.11+-3776AB?logo=python&logoColor=white) ![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)

```mermaid
flowchart LR
    A[Mapear AS-IS] --> B[Medir tempo, erro e custo]
    B --> C[Priorizar por ROI]
    C --> D[Automatizar com IA]
    D --> E[Provar antes e depois]
```

**Process intelligence and automation ROI toolkit** by João Luis Feitosa Leite — AI Process Automation Specialist.

Map a process (AS-IS), measure cycle time, manual work, expected errors and monthly cost, rank automation opportunities by money saved, and estimate payback. Built from real operations work: social-assistance digitization (~1,000 families, 38 neighborhoods) and exam-operations automation (cycle from ~1 week to ~2 days).

## Quick start
```bash
pip install -e .
opsflow examples/order-to-cash.json
pytest -q
```

## What it proves
- Process mapping (AS-IS / TO-BE), BPMN thinking, KPI design
- Automation prioritization by ROI, not hype
- Python, data modeling, tests, CLI design
- LGPD-aware: works on aggregated process data, no personal data required

## Roadmap
- [ ] BPMN 2.0 export
- [ ] Web dashboard (process map + KPI cards)
- [ ] AI agent that interviews operators and drafts the AS-IS map
- [ ] Connectors: WhatsApp, Sheets, ERP webhooks

## License
MIT

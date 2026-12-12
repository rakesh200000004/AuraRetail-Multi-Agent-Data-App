# AuraRetail: Margin-Aware Disruption Guard & Cross-Layer Drift Sentinel

[![License](https://img.shields.io/badge/License-Apache_2.0-blue.svg)](LICENSE)
[![SkillVille Season 17](https://img.shields.io/badge/Code_Vipassana-SkillVille_Season_17-1A73E8.svg)](https://codevipassana.dev)
[![Agent Skill](https://img.shields.io/badge/Agent_Skill-auraretail--drift--finops--guard-1E8E3E.svg)](.agents/skills/auraretail-drift-finops-guard/SKILL.md)

> **An operator-safety and governance extension for the AuraRetail five-project, multi-engine data and AI stack.**
>
> It adds margin-aware checkout-rescue evaluation, fallback-hub disruption checks, cross-layer architecture-drift validation, and a reusable read-only explainability skill—without performing checkout mutations.

**Repository:** [rakesh200000004/AuraRetail-Multi-Agent-Data-App](https://github.com/rakesh200000004/AuraRetail-Multi-Agent-Data-App)  
**Agent Skill:** [auraretail-drift-finops-guard/SKILL.md](.agents/skills/auraretail-drift-finops-guard/SKILL.md) · [Scoring methodology](.agents/skills/auraretail-drift-finops-guard/references/scoring_methodology.md)  
**Published Medium article:** [Building Safer Agentic Retail Systems: AuraRetail’s Margin-Aware Disruption Guard](https://medium.com/@rakeshcsegc/building-safer-agentic-retail-systems-auraretails-margin-aware-disruption-guard-b4fa35d7fc1e)  
**Technical article source:** [docs/TECHNICAL_BLOG.md](docs/TECHNICAL_BLOG.md)

![AuraRetail Extension Architecture](docs/images/extension_architecture.svg)

*Architecture diagram for the five-project AuraRetail stack and this additive extension. A PNG version is available at [docs/images/extension_architecture.png](docs/images/extension_architecture.png).*

---

## Contents

- [Why this extension exists](#1-why-this-extension-exists)
- [What it adds](#2-what-this-extension-adds)
- [Architecture and technology](#3-architecture-and-technology)
- [Repository map](#4-repository-map)
- [Run locally](#5-run-locally)
- [Decision logic](#6-decision-logic-at-a-glance)
- [Evidence and reproducibility](#7-evidence-and-reproducibility)
- [Safety boundaries and limitations](#8-safety-boundaries-and-limitations)
- [License and attribution](#9-license-and-attribution)

## 1. Why this extension exists

AuraRetail's five-project engineering journey connects retail analytics and machine learning, semantic governance, an Apache Iceberg lakehouse, AlloyDB operational data, and a Google ADK + MCP Toolbox multi-agent application.

That integrated architecture introduces two important operational risks:

1. **Margin-blind checkout rescue.** A large cart is not necessarily a profitable cart to reroute. Expedited warehouse-switch and air-freight costs can exceed the expected margin benefit.
2. **Fallback-hub disruption.** A proposed reroute can move a cart away from a disrupted hub and into another hub that is also affected by weather or customs congestion.
3. **Cross-layer contract drift.** Individually valid components can become incompatible when configuration or data contracts drift—for example, a private AlloyDB endpoint paired with a public MCP connection setting, or an Iceberg delta query that omits null-safe handling.

The extension is designed as an additional decision-support and verification layer. It does not replace the upstream projects or silently execute operational actions.

## 2. What this extension adds

| Component | Repository path | Responsibility |
|---|---|---|
| Margin and disruption decision engine | `src/margin_disruption_engine.py` | Calculates gross margin, reroute execution cost, net rescue benefit, margin-adjusted EVaR, and fallback-hub disruption score. |
| Cross-layer Drift Sentinel | `src/cross_layer_drift_sentinel.py` | Checks integration contracts and configuration invariants across the five upstream project workspaces. |
| Explainability agent | `agent_extension/explainability_agent.py` | Provides a read-only explanation surface for decision results. |
| MCP extension template | `mcp_extension/tools_extension.template.yaml` | Defines three extension tools marked read-only. |
| Reusable Agent Skill | `.agents/skills/auraretail-drift-finops-guard/SKILL.md` | Packages the workflow and safety guardrails for compatible coding agents. |
| Scoring reference | `.agents/skills/auraretail-drift-finops-guard/references/scoring_methodology.md` | Documents the scoring formulas and decision methodology. |

### Key design goals

- **Margin-aware:** evaluate estimated net benefit rather than gross cart value alone.
- **Disruption-aware:** assess the proposed fallback hub as well as the origin hub.
- **Drift-aware:** validate important contracts across analytics, governance, lakehouse, operational, and agent layers.
- **Read-only by default:** the extension's explainability and MCP surfaces do not perform checkout writes.
- **Reproducible offline:** the included synthetic data and local evaluation workflow do not require cloud credentials.

## 3. Architecture and technology

![AuraRetail Extension Architecture](docs/images/extension_architecture.png)

See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) for the full architectural explanation and Mermaid flow.

| Layer | Technology / upstream project | Role |
|---|---|---|
| Analytics and ML | BigQuery · Project 1 | Retail source tables, feature views, and analytical context. |
| Semantic governance | Dataplex / Knowledge Catalog · Project 2 | Context sets, data profiles, data quality scans, and policy grounding. |
| Zero-copy lakehouse | BigLake Apache Iceberg and Spark · Project 3 | Schema evolution, Iceberg tables, and time-travel analysis. |
| Operational lakehouse | AlloyDB for PostgreSQL 18 · Project 4 | Operational data access, synchronization, and checkout guard surfaces. |
| Multi-agent application | Google ADK, MCP Toolbox, Streamlit, Cloud Run · Project 5 | Agent orchestration and governed access to data tools. |
| This extension | Python decision engine, drift checks, explainability agent, MCP template | Margin/disruption evaluation and cross-layer safety checks. |

For a detailed end-to-end integration account, see [docs/TECHNICAL_BLOG.md](docs/TECHNICAL_BLOG.md).

## 4. Repository map

```text
.
├── .agents/skills/auraretail-drift-finops-guard/
│   ├── SKILL.md
│   └── references/scoring_methodology.md
├── agent_extension/
│   └── explainability_agent.py
├── data/
│   ├── README_DATASETS.md
│   ├── sku_margin_cost_catalog.csv
│   ├── carrier_weather_disruption_feed.csv
│   └── generate_extension_datasets.py
├── docs/
│   ├── ARCHITECTURE.md
│   ├── TECHNICAL_BLOG.md
│   └── images/
├── evidence/
│   ├── extension_decision_report.json
│   ├── extension_decision_report.csv
│   ├── cross_layer_drift_audit.json
│   └── test_execution_summary.json
├── examples/
│   ├── sample_cart_decision_input.json
│   └── sample_cart_decision_output.json
├── mcp_extension/
│   └── tools_extension.template.yaml
├── scripts/
│   ├── generate_architecture_svg.py
│   └── run_extension_demo.py
├── sql/
│   └── 01_bq_margin_disruption_enrichment.sql
├── src/
│   ├── margin_disruption_engine.py
│   └── cross_layer_drift_sentinel.py
├── tests/
├── .gitignore
├── CHANGELOG.md
├── LICENSE
├── PUBLICATION_READINESS.md
├── README.md
└── requirements.txt
```

The repository contains the extension package and its evidence. The sibling Project 1–5 workspaces are not vendored into this repository.

## 5. Run locally

### Prerequisites

- Python 3.11 or later.
- Git.
- No Google Cloud credentials are needed for the offline dataset generation and local demo.
- The full workspace drift checks require the sibling Project 1–5 directories in the expected workspace layout.

### Clone and install

```bash
git clone https://github.com/rakesh200000004/AuraRetail-Multi-Agent-Data-App.git
cd AuraRetail-Multi-Agent-Data-App

python -m venv .venv
```

Activate the environment:

```bash
# macOS / Linux
source .venv/bin/activate

# Windows PowerShell
.venv\\Scripts\\Activate.ps1
```

Install dependencies:

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

### Generate the synthetic feeds

```bash
python data/generate_extension_datasets.py --output-dir data --seed 2026
```

### Run the full extension demonstration

```bash
python scripts/run_extension_demo.py
```

> **Workspace prerequisite:** This full integration runner requires the sibling Project 1–5 directories and expected source files in the parent workspace layout. They are not included in this repository, so the command cannot complete from a standalone clone. It also regenerates tracked decision reports, drift evidence, and the sample output under `evidence/` and `examples/`; review `git status --short` before and after running it.

### Run automated tests

```bash
python -m unittest discover -s tests -v
```

### Regenerate the architecture SVG

```bash
python scripts/generate_architecture_svg.py
```

> **Reproduction note:** The supplied evidence records an earlier full-workspace run of 11/11 tests and the 40-cart integration results. Those results are historical evidence, not a claim that the full upstream workspace suite was rerun from this standalone repository. During the release-package review, 7 archive-only tests passed independently. Full integration checks require sibling Project 1–5 files that are not included here.

## 6. Decision logic at a glance

The extension evaluates candidate checkout decisions using a documented precedence:

1. `ALREADY_RESCUED`
2. `PROCEED_NORMAL`
3. `BLOCK_FALLBACK_DISRUPTED` when fallback disruption is at least `0.60`
4. `ESCALATE_LOW_MARGIN` for non-VIP carts or net rescue benefit below `$25.00`
5. `APPROVE_REROUTE` as a proposal only—not as an executed database action

The supplied 40-cart evidence reports:

| Decision | Carts |
|---|---:|
| `APPROVE_REROUTE` | 10 |
| `BLOCK_FALLBACK_DISRUPTED` | 16 |
| `ESCALATE_LOW_MARGIN` | 6 |
| `PROCEED_NORMAL` | 8 |
| **Total** | **40** |

The recorded approved proposals show gross margin of **$6,664.58**, reroute fees of **$770.40**, and net rescue benefit of **+$5,894.18**. The supplied evidence also reports **$18,305.15** margin-adjusted EVaR. These are results from the included evidence, not a guarantee of future operating outcomes.

## 7. Evidence and reproducibility

The `evidence/` directory contains sanitized reports and historical verification records:

- [Decision report JSON](evidence/extension_decision_report.json) and [CSV](evidence/extension_decision_report.csv)
- [Cross-layer drift audit](evidence/cross_layer_drift_audit.json)
- [Test execution summary](evidence/test_execution_summary.json)
- Phase evidence records for Projects 2–5 and final verification
- [Sample decision input](examples/sample_cart_decision_input.json) and [sample output](examples/sample_cart_decision_output.json)

The recorded Drift Sentinel report shows **6/6 checks passing** for the supplied audit evidence. The full-workspace 11/11 test result is also historical evidence; the standalone archive review independently passed 7/7 tests. See the individual evidence files and the technical article for scope and qualifications.

## 8. Safety boundaries and limitations

- The decision engine produces evaluations and proposals; it does **not** execute checkout reroutes or mutate operational cart records.
- The extension MCP tools are configured as read-only.
- The optional BigQuery enrichment view in `sql/01_bq_margin_disruption_enrichment.sql` and live attachment of the MCP extension server remain future work and are not represented as deployed.
- The margin inputs and hub-disruption feeds are deterministic synthetic datasets. They are not live carrier or warehouse telemetry.
- The full Cross-Layer Drift Sentinel workspace validation depends on the separate upstream Project 1–5 directories.
- Cloud deployment and local offline reproduction are distinct scopes. Running the local demo does not deploy or modify cloud resources.

**Security:** Do not commit credentials, service-account keys, private configuration, or local `.env` files. The repository's `.gitignore` excludes common local secret and build-artifact paths.

## 9. License and attribution

This extension is licensed under the [Apache License 2.0](LICENSE). It builds on the five AuraRetail SkillVille Season 17 projects—Project 1 Data Science Agent, Project 2 Knowledge Catalog Semantics, Project 3 Borderless Lakehouse, Project 4 AlloyDB Lakehouse Sync, and Project 5 ADK + MCP App—authored by Abirami Sukumaran.

This project is an independent extension and is not affiliated with or endorsed by Google Cloud.

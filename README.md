# AuraRetail Margin-Aware Disruption Guard & Cross-Layer Drift Sentinel

An original SkillVille Season 17 extension for the five-project AuraRetail data and AI stack. It adds margin-aware checkout-rescue evaluation, fallback-hub disruption gating, cross-layer configuration checks, and a reusable Agent Skill.

## What this extension adds

- **Margin-aware decisions:** estimates gross margin, reroute cost, and net rescue benefit before recommending a rescue.
- **Fallback disruption gate:** blocks a proposed reroute when the fallback hub's composite disruption score is at least 0.60.
- **Cross-layer Drift Sentinel:** statically checks key contracts across Projects 1–5, including Knowledge Catalog links, Iceberg time-travel arithmetic, private networking parity, Cloud Run authentication, and MCP write-tool isolation.
- **Read-only explainability:** includes an Agent Skill and MCP Toolbox extension template designed not to perform operational cart writes.

## Decision policy

The deterministic decision order is:

1. `ALREADY_RESCUED` when the cart is no longer `CHECKOUT_OPEN`.
2. `PROCEED_NORMAL` when the carrier is compliant and the assigned hub disruption score is below 0.45.
3. `BLOCK_FALLBACK_DISRUPTED` when the fallback hub score is at least 0.60.
4. `ESCALATE_LOW_MARGIN` for non-Tier-1 carts or net rescue benefit below $25.
5. `APPROVE_REROUTE` otherwise. This is a recommendation only, not an instruction to mutate a database.

The score is calculated as:

`0.55 × weather_severity + 0.45 × customs_congestion`

Net rescue benefit is gross margin minus hub-switch and carrier-upgrade costs.

## Agent Skill

- [AuraRetail Drift-FinOps Guard Skill](.agents/skills/auraretail-drift-finops-guard/SKILL.md)
- [Scoring methodology](.agents/skills/auraretail-drift-finops-guard/references/scoring_methodology.md)
- [Architecture overview](docs/ARCHITECTURE.md)

## Safety and reproducibility

The extension is intended for offline evaluation with synthetic data. The skill's safety rules prohibit automatic invocation of operational reroute procedures. Do not commit real `.env` files, credentials, private account details, or customer data.

The full reviewed release bundle is available separately as **auraretail-skillville-release-candidate.zip** in this conversation. This GitHub repository is being populated with the public-facing documentation and skill entry point; it should not be interpreted as a fresh deployment or a complete upload of every file in that archive.

## Verification status

The reviewed archive had 7 archive-only tests pass. The supplied evidence records an earlier 11/11 full-workspace test run and 40-cart evaluation; those historical results require the sibling Project 1–5 workspace files to reproduce. The full integration suite was not freshly rerun from the extension archive alone.

## License and attribution

Apache License 2.0. This is an original extension built on the SkillVille Season 17 AuraRetail labs (Projects 1–5). See [LICENSE](LICENSE).

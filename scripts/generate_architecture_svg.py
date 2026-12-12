#!/usr/bin/env python3
"""Generates Google-themed architecture SVG for SkillVille-Original-Extension."""

from __future__ import annotations

from pathlib import Path

SVG_CONTENT = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1120 640" width="1120" height="640" font-family="Segoe UI, Arial, sans-serif">
  <defs>
    <linearGradient id="bgGrad" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#F8FAFC"/>
      <stop offset="100%" stop-color="#EEF2F7"/>
    </linearGradient>
    <filter id="shadow" x="-4%" y="-4%" width="108%" height="112%">
      <feDropShadow dx="0" dy="3" stdDeviation="4" flood-color="#0F172A" flood-opacity="0.10"/>
    </filter>
    <marker id="arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#475569"/>
    </marker>
    <marker id="arrowGreen" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 1 L 10 5 L 0 9 z" fill="#1E8E3E"/>
    </marker>
  </defs>

  <rect width="1120" height="640" fill="url(#bgGrad)" rx="14"/>

  <!-- Header -->
  <text x="560" y="42" text-anchor="middle" font-size="22" font-weight="700" fill="#1E293B">AuraRetail Margin-Aware Disruption Guard &amp; Cross-Layer Drift Sentinel</text>
  <text x="560" y="66" text-anchor="middle" font-size="13" fill="#475569">SkillVille Season 17 Original Extension on Projects 1-5 (Project ID: gdp-event-nbamwt)</text>

  <!-- Official 5 Projects Foundation Strip -->
  <rect x="40" y="92" width="1040" height="145" rx="12" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.5" filter="url(#shadow)"/>
  <text x="60" y="116" font-size="13" font-weight="700" fill="#1A73E8">FOUNDATION LAYER — OFFICIAL SKILLVILLE FIVE-PROJECT SERIES</text>

  <!-- P1 -->
  <rect x="58" y="132" width="185" height="86" rx="8" fill="#E8F0FE" stroke="#1A73E8" stroke-width="1.5"/>
  <text x="150" y="156" text-anchor="middle" font-size="13" font-weight="700" fill="#174EA6">P1: BigQuery + DSA</text>
  <text x="150" y="176" text-anchor="middle" font-size="11" fill="#334155">v_customer_churn_features</text>
  <text x="150" y="193" text-anchor="middle" font-size="11" fill="#334155">v_daily_region_revenue</text>
  <text x="150" y="209" text-anchor="middle" font-size="10" font-weight="600" fill="#1E8E3E">LIVE (5,000 / 1,415 rows)</text>

  <!-- P2 -->
  <rect x="262" y="132" width="185" height="86" rx="8" fill="#FEF7E0" stroke="#F9AB00" stroke-width="1.5"/>
  <text x="354" y="156" text-anchor="middle" font-size="13" font-weight="700" fill="#B06000">P2: Knowledge Catalog</text>
  <text x="354" y="176" text-anchor="middle" font-size="11" fill="#334155">auraretail-churn-context</text>
  <text x="354" y="193" text-anchor="middle" font-size="11" fill="#334155">13 Entries + 3 DataScans</text>
  <text x="354" y="209" text-anchor="middle" font-size="10" font-weight="600" fill="#1E8E3E">LIVE (+4 updates staged)</text>

  <!-- P3 -->
  <rect x="466" y="132" width="185" height="86" rx="8" fill="#E6F4EA" stroke="#1E8E3E" stroke-width="1.5"/>
  <text x="558" y="156" text-anchor="middle" font-size="13" font-weight="700" fill="#137333">P3: BigLake Iceberg</text>
  <text x="558" y="176" text-anchor="middle" font-size="11" fill="#334155">auraretail_lakehouse</text>
  <text x="558" y="193" text-anchor="middle" font-size="11" fill="#334155">v_vip_fulfillment_risk</text>
  <text x="558" y="209" text-anchor="middle" font-size="10" font-weight="600" fill="#B06000">CATALOG LIVE / SPARK GATED</text>

  <!-- P4 -->
  <rect x="670" y="132" width="185" height="86" rx="8" fill="#FCE8E6" stroke="#D93025" stroke-width="1.5"/>
  <text x="762" y="156" text-anchor="middle" font-size="13" font-weight="700" fill="#A50E0E">P4: AlloyDB PG 18</text>
  <text x="762" y="176" text-anchor="middle" font-size="11" fill="#334155">v_live_vip_checkout_guard</text>
  <text x="762" y="193" text-anchor="middle" font-size="11" fill="#334155">Private PSA + Sync + EUC</text>
  <text x="762" y="209" text-anchor="middle" font-size="10" font-weight="600" fill="#B06000">PSA LIVE / CLUSTER GATED</text>

  <!-- P5 -->
  <rect x="874" y="132" width="188" height="86" rx="8" fill="#F3E8FD" stroke="#8430CE" stroke-width="1.5"/>
  <text x="968" y="156" text-anchor="middle" font-size="13" font-weight="700" fill="#681DA8">P5: ADK + MCP Run</text>
  <text x="968" y="176" text-anchor="middle" font-size="11" fill="#334155">Direct VPC Egress + IAM Auth</text>
  <text x="968" y="193" text-anchor="middle" font-size="11" fill="#334155">alloydb_trigger_vip_reroute</text>
  <text x="968" y="209" text-anchor="middle" font-size="10" font-weight="600" fill="#B06000">VALIDATED / DEPLOY GATED</text>

  <!-- Arrows down into Original Extension -->
  <line x1="150" y1="218" x2="150" y2="278" stroke="#475569" stroke-width="2" marker-end="url(#arrow)"/>
  <line x1="354" y1="218" x2="354" y2="278" stroke="#475569" stroke-width="2" marker-end="url(#arrow)"/>
  <line x1="558" y1="218" x2="558" y2="278" stroke="#475569" stroke-width="2" marker-end="url(#arrow)"/>
  <line x1="762" y1="218" x2="762" y2="278" stroke="#475569" stroke-width="2" marker-end="url(#arrow)"/>
  <line x1="968" y1="218" x2="968" y2="278" stroke="#475569" stroke-width="2" marker-end="url(#arrow)"/>

  <!-- Original Extension Container -->
  <rect x="40" y="282" width="1040" height="320" rx="14" fill="#FFFFFF" stroke="#1E8E3E" stroke-width="2" filter="url(#shadow)"/>
  <text x="60" y="308" font-size="14" font-weight="700" fill="#137333">ORIGINAL EXTENSION LAYER — SkillVille-Original-Extension (`auraretail-drift-finops-guard`)</text>

  <!-- Box A: New Datasets -->
  <rect x="60" y="328" width="295" height="142" rx="10" fill="#F0FDF4" stroke="#1E8E3E" stroke-width="1.5"/>
  <text x="207" y="352" text-anchor="middle" font-size="13" font-weight="700" fill="#137333">1. Two New CC0-1.0 Datasets</text>
  <text x="76" y="376" font-size="11.5" font-weight="600" fill="#1E293B">• sku_margin_cost_catalog.csv (24 rows)</text>
  <text x="86" y="394" font-size="10.5" fill="#475569">Gross margin %, hub switch + air fee</text>
  <text x="76" y="418" font-size="11.5" font-weight="600" fill="#1E293B">• carrier_weather_disruption_feed.csv (24 rows)</text>
  <text x="86" y="436" font-size="10.5" fill="#475569">Weather, customs congestion, delay hrs</text>
  <text x="86" y="456" font-size="10" font-weight="600" fill="#1E8E3E">Zero PII / Deterministic seed=2026</text>

  <!-- Box B: Margin & Disruption Engine -->
  <rect x="395" y="328" width="330" height="142" rx="10" fill="#EFF6FF" stroke="#1A73E8" stroke-width="1.5"/>
  <text x="560" y="352" text-anchor="middle" font-size="13" font-weight="700" fill="#174EA6">2. Margin &amp; Disruption Decision Engine</text>
  <text x="412" y="376" font-size="11" fill="#1E293B">• Net Benefit = Gross Margin - Reroute Cost</text>
  <text x="412" y="396" font-size="11" fill="#1E293B">• Fallback Safety: block if hub score &gt;= 0.60</text>
  <text x="412" y="416" font-size="11" fill="#1E293B">• Margin-Adjusted EVaR Prioritization</text>
  <text x="412" y="438" font-size="10.5" font-weight="700" fill="#174EA6">Outputs: APPROVE_REROUTE |</text>
  <text x="412" y="454" font-size="10.5" font-weight="700" fill="#D93025">BLOCK_FALLBACK_DISRUPTED | ESCALATE_LOW_MARGIN</text>

  <!-- Box C: Cross-Layer Drift Sentinel -->
  <rect x="765" y="328" width="295" height="142" rx="10" fill="#FFFBEB" stroke="#F9AB00" stroke-width="1.5"/>
  <text x="912" y="352" text-anchor="middle" font-size="13" font-weight="700" fill="#B06000">3. Cross-Layer Drift Sentinel</text>
  <text x="782" y="376" font-size="11" fill="#1E293B">• Checks P1-P5 project ID &amp; SQL safety</text>
  <text x="782" y="396" font-size="11" fill="#1E293B">• Validates P2 OKF v0.3 entries &amp; links</text>
  <text x="782" y="416" font-size="11" fill="#1E293B">• Audits P4 Private PSA == P5 ipType=private</text>
  <text x="782" y="436" font-size="11" fill="#1E293B">• Enforces --no-allow-unauthenticated</text>
  <text x="782" y="456" font-size="10" font-weight="600" fill="#1E8E3E">&amp; single isolated write tool</text>

  <!-- Flow Arrows -->
  <line x1="355" y1="399" x2="391" y2="399" stroke="#1E8E3E" stroke-width="2.2" marker-end="url(#arrowGreen)"/>
  <line x1="725" y1="399" x2="761" y2="399" stroke="#475569" stroke-width="2" marker-end="url(#arrow)"/>

  <!-- Bottom Integration Strip -->
  <rect x="60" y="492" width="1000" height="90" rx="10" fill="#F8FAFC" stroke="#64748B" stroke-width="1.2"/>
  <text x="80" y="516" font-size="12.5" font-weight="700" fill="#0F172A">4. Read-Only Explainability Copilot &amp; Cloud/Local Artifacts</text>
  <text x="80" y="538" font-size="11" fill="#334155">• BigQuery View: auraretail_ds.v_vip_margin_disruption_evar    • MCP Extension: finops_disruption_guard_toolset (3 readOnlyHint=true tools)</text>
  <text x="80" y="558" font-size="11" fill="#334155">• ADK Agent: FinOpsDisruptionExplainabilityAgent (0 write tools)  • Automated Evidence: JSON/CSV decision matrices + unittest suite</text>
</svg>
"""


def main() -> None:
    out = Path(__file__).resolve().parent.parent / "docs" / "images" / "extension_architecture.svg"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(SVG_CONTENT, encoding="utf-8")
    print(f"[OK] Generated architecture SVG -> {out}")


if __name__ == "__main__":
    main()


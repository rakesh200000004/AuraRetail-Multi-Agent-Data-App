#!/usr/bin/env python3
"""Comprehensive automated test suite for SkillVille-Original-Extension."""

from __future__ import annotations

import csv
import shutil
import sys
import tempfile
import unittest
from pathlib import Path
import yaml

EXT_ROOT = Path(__file__).resolve().parent.parent
WORKSPACE_ROOT = EXT_ROOT.parent
if str(EXT_ROOT) not in sys.path:
    sys.path.insert(0, str(EXT_ROOT))

from agent_extension.explainability_agent import run_offline_explainability_brief  # noqa: E402
from src.cross_layer_drift_sentinel import (  # noqa: E402
    check_p4_p5_private_network_and_auth_parity,
    run_all_drift_checks,
)
from src.margin_disruption_engine import (  # noqa: E402
    evaluate_cart,
    evaluate_from_project4_data,
    load_latest_disruptions,
    load_margin_catalog,
    summarize_decisions,
)


class ExtensionDatasetTests(unittest.TestCase):
    def test_datasets_exist_with_expected_schema_and_bounds(self) -> None:
        margin_path = EXT_ROOT / "data" / "sku_margin_cost_catalog.csv"
        disruption_path = EXT_ROOT / "data" / "carrier_weather_disruption_feed.csv"
        self.assertTrue(margin_path.is_file())
        self.assertTrue(disruption_path.is_file())

        with margin_path.open(encoding="utf-8") as f:
            m_rows = list(csv.DictReader(f))
        with disruption_path.open(encoding="utf-8") as f:
            d_rows = list(csv.DictReader(f))

        self.assertEqual(len(m_rows), 24)
        self.assertEqual(len(d_rows), 24)
        for row in m_rows:
            pct = float(row["gross_margin_pct"])
            self.assertGreaterEqual(pct, 0.18)
            self.assertLessEqual(pct, 0.75)
        for row in d_rows:
            score = float(row["composite_disruption_score"])
            self.assertGreaterEqual(score, 0.05)
            self.assertLessEqual(score, 0.98)


class MarginDisruptionEngineTests(unittest.TestCase):
    def setUp(self) -> None:
        self.catalog = load_margin_catalog(EXT_ROOT / "data" / "sku_margin_cost_catalog.csv")
        self.disruptions = load_latest_disruptions(EXT_ROOT / "data" / "carrier_weather_disruption_feed.csv")

    def test_vip_europe_electronics_high_value_approves_reroute(self) -> None:
        cart = {
            "cart_id": "CART-TEST-001",
            "customer_id": "CUST-000001",
            "region": "Europe",
            "assigned_warehouse_id": "WH-EU-FRA",
            "fallback_warehouse_id": "WH-EU-AMS",
            "assigned_carrier_id": "CAR-EUROFAST",
            "fallback_carrier_id": "CAR-SKYLINE",
            "product_category": "Electronics",
            "cart_total_usd": "2400.00",
            "cart_status": "CHECKOUT_OPEN",
        }
        res = evaluate_cart(cart, customer_tier_cd=1, carrier_penalty_tier="TIER_1_BREACH_WATCH",
                            margin_catalog=self.catalog, disruptions=self.disruptions)
        self.assertEqual(res.decision, "APPROVE_REROUTE")
        self.assertGreater(res.net_rescue_benefit_usd, 25.0)
        self.assertLess(res.fallback_disruption_score, 0.60)

    def test_apac_fallback_tyo_disruption_blocks_blind_reroute(self) -> None:
        cart = {
            "cart_id": "CART-TEST-002",
            "customer_id": "CUST-000003",
            "region": "APAC",
            "assigned_warehouse_id": "WH-APAC-SIN",
            "fallback_warehouse_id": "WH-APAC-TYO",
            "assigned_carrier_id": "CAR-APACX",
            "fallback_carrier_id": "CAR-SKYLINE",
            "product_category": "Electronics",
            "cart_total_usd": "3100.00",
            "cart_status": "CHECKOUT_OPEN",
        }
        res = evaluate_cart(cart, customer_tier_cd=1, carrier_penalty_tier="TIER_1_BREACH_WATCH",
                            margin_catalog=self.catalog, disruptions=self.disruptions)
        self.assertEqual(res.decision, "BLOCK_FALLBACK_DISRUPTED")
        self.assertGreaterEqual(res.fallback_disruption_score, 0.60)

    def test_low_margin_vip_cart_escalates_instead_of_losing_money(self) -> None:
        cart = {
            "cart_id": "CART-TEST-003",
            "customer_id": "CUST-000005",
            "region": "Europe",
            "assigned_warehouse_id": "WH-EU-FRA",
            "fallback_warehouse_id": "WH-EU-AMS",
            "assigned_carrier_id": "CAR-EUROFAST",
            "fallback_carrier_id": "CAR-SKYLINE",
            "product_category": "Electronics",
            "cart_total_usd": "120.00",
            "cart_status": "CHECKOUT_OPEN",
        }
        res = evaluate_cart(cart, customer_tier_cd=1, carrier_penalty_tier="TIER_1_BREACH_WATCH",
                            margin_catalog=self.catalog, disruptions=self.disruptions)
        self.assertEqual(res.decision, "ESCALATE_LOW_MARGIN")
        self.assertLess(res.net_rescue_benefit_usd, 25.0)

    def test_already_rescued_cart_never_retriggers(self) -> None:
        cart = {
            "cart_id": "CART-TEST-004",
            "customer_id": "CUST-000001",
            "region": "Europe",
            "assigned_warehouse_id": "WH-EU-FRA",
            "fallback_warehouse_id": "WH-EU-AMS",
            "assigned_carrier_id": "CAR-EUROFAST",
            "fallback_carrier_id": "CAR-SKYLINE",
            "product_category": "Electronics",
            "cart_total_usd": "2400.00",
            "cart_status": "RESCUED_PRIORITY_REROUTED",
        }
        res = evaluate_cart(cart, customer_tier_cd=1, carrier_penalty_tier="TIER_1_BREACH_WATCH",
                            margin_catalog=self.catalog, disruptions=self.disruptions)
        self.assertEqual(res.decision, "ALREADY_RESCUED")

    def test_project4_integration_evaluates_all_40_carts(self) -> None:
        evals = evaluate_from_project4_data(WORKSPACE_ROOT, EXT_ROOT)
        summary = summarize_decisions(evals)
        self.assertEqual(summary["total_carts_evaluated"], 40)
        self.assertGreater(summary["decision_counts"].get("APPROVE_REROUTE", 0), 0)
        self.assertGreater(summary["decision_counts"].get("BLOCK_FALLBACK_DISRUPTED", 0), 0)
        self.assertGreater(summary["approved_net_rescue_benefit_usd"], 0.0)


class CrossLayerDriftAndArtifactsTests(unittest.TestCase):
    def test_all_drift_checks_pass_on_workspace(self) -> None:
        results = run_all_drift_checks(WORKSPACE_ROOT)
        self.assertEqual(len(results), 6)
        failures = [r for r in results if r.status != "PASS"]
        self.assertEqual(failures, [], f"Unexpected drift failures: {failures}")

    def test_drift_sentinel_catches_insecure_public_cloud_run_regression(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            fake_ws = Path(tmpdir)
            for rel in (
                "Project04-AlloyDB-Lakehouse/infra/02_create_alloydb_cluster.sh",
                "Project05-MultiAgent/infra/03_deploy_cloud_run.sh",
                "Project05-MultiAgent/toolbox/tools.template.yaml",
                "Project05-MultiAgent/toolbox/render_tools_yaml.py",
            ):
                src = WORKSPACE_ROOT / rel
                dst = fake_ws / rel
                dst.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(src, dst)

            # Inject regression: allow unauthenticated Cloud Run without flag
            p5_sh = fake_ws / "Project05-MultiAgent" / "infra" / "03_deploy_cloud_run.sh"
            p5_sh.write_text(p5_sh.read_text(encoding="utf-8").replace("--no-allow-unauthenticated", "--allow-unauthenticated"), encoding="utf-8")

            res = check_p4_p5_private_network_and_auth_parity(fake_ws)
            self.assertEqual(res.status, "FAIL")
            self.assertIn("--no-allow-unauthenticated", res.detail)

    def test_mcp_extension_yaml_strictly_readonly(self) -> None:
        tpl = EXT_ROOT / "mcp_extension" / "tools_extension.template.yaml"
        docs = [d for d in yaml.safe_load_all(tpl.read_text(encoding="utf-8")) if d is not None]
        tools = [d for d in docs if d.get("kind") == "tool"]
        toolsets = [d for d in docs if d.get("kind") == "toolset"]
        self.assertEqual(len(tools), 3)
        self.assertEqual(len(toolsets), 1)
        for tool in tools:
            self.assertTrue(
                tool.get("annotations", {}).get("readOnlyHint", False),
                f"{tool['name']} must be explicitly marked read-only",
            )

    def test_sql_and_skill_and_svg_exist(self) -> None:
        sql_txt = (EXT_ROOT / "sql" / "01_bq_margin_disruption_enrichment.sql").read_text(encoding="utf-8")
        self.assertIn("v_vip_margin_disruption_evar", sql_txt)
        self.assertIn("v_vip_fulfillment_risk", sql_txt)

        skill_md = (EXT_ROOT / ".agents" / "skills" / "auraretail-drift-finops-guard" / "SKILL.md").read_text(encoding="utf-8")
        self.assertIn("name: auraretail-drift-finops-guard", skill_md)

        svg = EXT_ROOT / "docs" / "images" / "extension_architecture.svg"
        self.assertTrue(svg.is_file() and "<svg" in svg.read_text(encoding="utf-8"))

    def test_offline_explainability_brief_zero_write_tools(self) -> None:
        brief = run_offline_explainability_brief(WORKSPACE_ROOT, EXT_ROOT)
        self.assertEqual(brief["write_tools_attached"], 0)
        self.assertEqual(brief["summary"]["total_carts_evaluated"], 40)


if __name__ == "__main__":
    unittest.main(verbosity=2)


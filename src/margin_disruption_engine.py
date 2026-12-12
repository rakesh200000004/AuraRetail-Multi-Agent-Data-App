"""Margin-Aware Disruption Decision Engine (SkillVille Season 17 Extension).

Combines AuraRetail customer/cart/carrier data (Projects 1, 3, and 4) with the
extension's unit-margin cost catalog and external hub disruption feed to
produce explainable, FinOps-aware rescue decisions BEFORE any AlloyDB write
tool (`alloydb_trigger_vip_reroute`) is invoked.
"""

from __future__ import annotations

import csv
import subprocess
import sys
import tempfile
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Iterable


@dataclass(frozen=True)
class MarginRule:
    region: str
    product_category: str
    gross_margin_pct: float
    hub_switch_cost_usd: float
    carrier_upgrade_cost_usd: float
    breakeven_order_usd: float
    policy_ref: str


@dataclass(frozen=True)
class DisruptionSignal:
    observed_at_utc: str
    warehouse_id: str
    region: str
    primary_carrier_id: str
    weather_severity_index: float
    customs_congestion_index: float
    composite_disruption_score: float
    expected_extra_delay_hours: float
    incident_summary: str
    advisory_level: str


@dataclass(frozen=True)
class CartEvaluation:
    cart_id: str
    customer_id: str
    cust_tier_cd: int
    region: str
    product_category: str
    cart_total_usd: float
    cart_status: str
    assigned_warehouse_id: str
    fallback_warehouse_id: str
    assigned_carrier_id: str
    fallback_carrier_id: str
    gross_margin_usd: float
    reroute_execution_cost_usd: float
    net_rescue_benefit_usd: float
    assigned_disruption_score: float
    fallback_disruption_score: float
    carrier_penalty_tier: str
    margin_adjusted_evar_usd: float
    decision: str
    explanation: str

    def to_dict(self) -> dict:
        return asdict(self)


def load_margin_catalog(csv_path: Path) -> dict[tuple[str, str], MarginRule]:
    """Load SKU category margin and reroute cost catalog keyed by (region, category)."""
    catalog: dict[tuple[str, str], MarginRule] = {}
    with csv_path.open("r", encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            rule = MarginRule(
                region=row["region"],
                product_category=row["product_category"],
                gross_margin_pct=float(row["gross_margin_pct"]),
                hub_switch_cost_usd=float(row["hub_switch_cost_usd"]),
                carrier_upgrade_cost_usd=float(row["carrier_upgrade_cost_usd"]),
                breakeven_order_usd=float(row["breakeven_order_usd"]),
                policy_ref=row["policy_ref"],
            )
            catalog[(rule.region, rule.product_category)] = rule
    return catalog


def load_latest_disruptions(csv_path: Path, window_utc: str | None = None) -> dict[str, DisruptionSignal]:
    """Load hub disruption signals for the target UTC timestamp (defaults to latest)."""
    rows: list[DisruptionSignal] = []
    with csv_path.open("r", encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            rows.append(
                DisruptionSignal(
                    observed_at_utc=row["observed_at_utc"],
                    warehouse_id=row["warehouse_id"],
                    region=row["region"],
                    primary_carrier_id=row["primary_carrier_id"],
                    weather_severity_index=float(row["weather_severity_index"]),
                    customs_congestion_index=float(row["customs_congestion_index"]),
                    composite_disruption_score=float(row["composite_disruption_score"]),
                    expected_extra_delay_hours=float(row["expected_extra_delay_hours"]),
                    incident_summary=row["incident_summary"],
                    advisory_level=row["advisory_level"],
                )
            )
    if not rows:
        return {}
    target_ts = window_utc or max(r.observed_at_utc for r in rows)
    return {r.warehouse_id: r for r in rows if r.observed_at_utc == target_ts}


def _tier_churn_weight(cust_tier_cd: int) -> float:
    # Higher retention urgency weight for Enterprise VIP accounts (cust_tier_cd = 1)
    return {1: 0.45, 2: 0.25}.get(cust_tier_cd, 0.12)


def evaluate_cart(
    cart: dict,
    customer_tier_cd: int,
    carrier_penalty_tier: str,
    margin_catalog: dict[tuple[str, str], MarginRule],
    disruptions: dict[str, DisruptionSignal],
    *,
    min_net_rescue_margin_usd: float = 25.0,
    max_fallback_disruption_score: float = 0.60,
    disruption_trigger_score: float = 0.45,
) -> CartEvaluation:
    """Compute explainable FinOps- and disruption-aware guard decision for one cart."""
    region = cart["region"]
    category = cart["product_category"]
    cart_total = float(cart["cart_total_usd"])
    cart_status = cart.get("cart_status", "CHECKOUT_OPEN")
    assigned_wh = cart["assigned_warehouse_id"]
    fallback_wh = cart["fallback_warehouse_id"]
    assigned_carrier = cart["assigned_carrier_id"]
    fallback_carrier = cart["fallback_carrier_id"]

    margin_rule = margin_catalog[(region, category)]
    assigned_sig = disruptions.get(assigned_wh)
    fallback_sig = disruptions.get(fallback_wh)

    assigned_score = assigned_sig.composite_disruption_score if assigned_sig else 0.0
    fallback_score = fallback_sig.composite_disruption_score if fallback_sig else 0.0

    gross_margin = round(cart_total * margin_rule.gross_margin_pct, 2)
    reroute_cost = round(margin_rule.hub_switch_cost_usd + margin_rule.carrier_upgrade_cost_usd, 2)
    net_benefit = round(gross_margin - reroute_cost, 2)

    carrier_breach = carrier_penalty_tier == "TIER_1_BREACH_WATCH"
    lane_at_risk = carrier_breach or assigned_score >= disruption_trigger_score
    evar_usd = round(
        gross_margin * max(assigned_score, 0.70 if carrier_breach else 0.15) * (1.0 + _tier_churn_weight(customer_tier_cd)),
        2,
    ) if lane_at_risk else 0.0

    if cart_status != "CHECKOUT_OPEN":
        decision = "ALREADY_RESCUED"
        explanation = f"Cart already in status '{cart_status}'; no write action permissible."
    elif not lane_at_risk:
        decision = "PROCEED_NORMAL"
        explanation = (
            f"Carrier {assigned_carrier} ({carrier_penalty_tier}) and hub {assigned_wh} "
            f"(score={assigned_score:.2f}) are within nominal SLA bounds."
        )
    elif fallback_score >= max_fallback_disruption_score:
        inc = fallback_sig.incident_summary if fallback_sig else "Fallback congestion threshold exceeded"
        decision = "BLOCK_FALLBACK_DISRUPTED"
        explanation = (
            f"HOLD REROUTE: Fallback hub {fallback_wh} is critically disrupted "
            f"(score={fallback_score:.3f} >= {max_fallback_disruption_score:.2f}: {inc}). "
            f"Manual ops triage required instead of blind reroute."
        )
    elif customer_tier_cd != 1 or net_benefit < min_net_rescue_margin_usd:
        decision = "ESCALATE_LOW_MARGIN"
        explanation = (
            f"FINOPS HOLD: Tier={customer_tier_cd}, Gross Margin=${gross_margin:.2f}, "
            f"Reroute Cost=${reroute_cost:.2f}, Net Benefit=${net_benefit:.2f} "
            f"(< ${min_net_rescue_margin_usd:.2f} threshold or non-VIP tier)."
        )
    else:
        decision = "APPROVE_REROUTE"
        explanation = (
            f"SAFE FOR VIP RESCUE APPROVAL: Enterprise VIP protected margin=${gross_margin:.2f}, "
            f"net benefit=+${net_benefit:.2f} via healthy fallback {fallback_wh} "
            f"(score={fallback_score:.3f}) and {fallback_carrier}."
        )

    return CartEvaluation(
        cart_id=cart["cart_id"],
        customer_id=cart["customer_id"],
        cust_tier_cd=customer_tier_cd,
        region=region,
        product_category=category,
        cart_total_usd=round(cart_total, 2),
        cart_status=cart_status,
        assigned_warehouse_id=assigned_wh,
        fallback_warehouse_id=fallback_wh,
        assigned_carrier_id=assigned_carrier,
        fallback_carrier_id=fallback_carrier,
        gross_margin_usd=gross_margin,
        reroute_execution_cost_usd=reroute_cost,
        net_rescue_benefit_usd=net_benefit,
        assigned_disruption_score=assigned_score,
        fallback_disruption_score=fallback_score,
        carrier_penalty_tier=carrier_penalty_tier,
        margin_adjusted_evar_usd=evar_usd,
        decision=decision,
        explanation=explanation,
    )


def evaluate_from_project4_data(
    workspace_root: Path,
    extension_root: Path,
    *,
    min_net_rescue_margin_usd: float = 25.0,
    max_fallback_disruption_score: float = 0.60,
) -> list[CartEvaluation]:
    """Generate/read deterministic Project 4 storefront data in a temp dir and evaluate all carts."""
    p4_gen = workspace_root / "Project04-AlloyDB-Lakehouse" / "data" / "generate_storefront_ops_data.py"
    margin_cat = load_margin_catalog(extension_root / "data" / "sku_margin_cost_catalog.csv")
    disruptions = load_latest_disruptions(extension_root / "data" / "carrier_weather_disruption_feed.csv")

    with tempfile.TemporaryDirectory() as tmpdir:
        tmp = Path(tmpdir)
        subprocess.run(
            [sys.executable, str(p4_gen), "--output-dir", str(tmp), "--history-rows", "100", "--seed", "42"],
            check=True,
            capture_output=True,
            text=True,
        )
        cust_tiers = {
            row["customer_id"]: int(row["cust_tier_cd"])
            for row in _read_csv(tmp / "storefront_customers.csv")
        }
        carrier_tiers = {
            (row["carrier_id"], row["region"]): row["penalty_tier"]
            for row in _read_csv(tmp / "carrier_sla_metrics_euc.csv")
        }
        results: list[CartEvaluation] = []
        for cart in _read_csv(tmp / "live_checkout_carts.csv"):
            tier = cust_tiers.get(cart["customer_id"], 3)
            penalty = carrier_tiers.get((cart["assigned_carrier_id"], cart["region"]), "COMPLIANT")
            results.append(
                evaluate_cart(
                    cart,
                    customer_tier_cd=tier,
                    carrier_penalty_tier=penalty,
                    margin_catalog=margin_cat,
                    disruptions=disruptions,
                    min_net_rescue_margin_usd=min_net_rescue_margin_usd,
                    max_fallback_disruption_score=max_fallback_disruption_score,
                )
            )
    return results


def summarize_decisions(evaluations: Iterable[CartEvaluation]) -> dict:
    """Produce summary totals across evaluated carts."""
    eval_list = list(evaluations)
    counts: dict[str, int] = {}
    for item in eval_list:
        counts[item.decision] = counts.get(item.decision, 0) + 1
    approved = [e for e in eval_list if e.decision == "APPROVE_REROUTE"]
    blocked = [e for e in eval_list if e.decision == "BLOCK_FALLBACK_DISRUPTED"]
    return {
        "total_carts_evaluated": len(eval_list),
        "decision_counts": counts,
        "approved_gross_margin_protected_usd": round(sum(e.gross_margin_usd for e in approved), 2),
        "approved_reroute_cost_usd": round(sum(e.reroute_execution_cost_usd for e in approved), 2),
        "approved_net_rescue_benefit_usd": round(sum(e.net_rescue_benefit_usd for e in approved), 2),
        "blocked_disrupted_fallback_carts": [e.cart_id for e in blocked],
        "total_margin_adjusted_evar_usd": round(sum(e.margin_adjusted_evar_usd for e in eval_list), 2),
    }


def _read_csv(path: Path) -> list[dict[str, str]]:
    with path.open("r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


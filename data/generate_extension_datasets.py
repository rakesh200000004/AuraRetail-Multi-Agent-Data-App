#!/usr/bin/env python3
"""Deterministic synthetic generator for SkillVille Original Extension datasets.

Produces two non-PII, CC0-1.0 datasets that extend AuraRetail Projects 1-5 with
unit-margin economics and external hub/carrier disruption telemetry:
  1. data/sku_margin_cost_catalog.csv       (24 rows: 4 regions x 6 categories)
  2. data/carrier_weather_disruption_feed.csv (24 rows: 8 hubs across 3 time windows)

No external network calls or third-party packages required (Python stdlib only).
"""

from __future__ import annotations

import argparse
import csv
import random
from pathlib import Path

REGIONS = ["North America", "Europe", "APAC", "LATAM"]
CATEGORIES = ["Electronics", "Apparel", "Home_Living", "Beauty", "Footwear", "Accessories"]

# Matches exact Project 4 warehouse hubs & fallback pairs cleanly
HUB_CATALOG = [
    ("WH-NA-ORD", "North America", "CAR-METROHAUL", "Winter Lake-Effect Squall"),
    ("WH-NA-LAX", "North America", "CAR-METROHAUL", "Port Drayage Backlog"),
    ("WH-EU-FRA", "Europe", "CAR-EUROFAST", "Frankfurt Cargo Tarmac Fog"),
    ("WH-EU-AMS", "Europe", "CAR-SKYLINE", "Nominal Clear Operations"),
    ("WH-APAC-SIN", "APAC", "CAR-APACX", "Strait Monsoon & Customs Queue"),
    ("WH-APAC-TYO", "APAC", "CAR-SKYLINE", "Typhoon Outer Feeder Advisory"),
    ("WH-LATAM-GRU", "LATAM", "CAR-SKYLINE", "Sao Paulo Terminal Peak Congestion"),
    ("WH-LATAM-MEX", "LATAM", "CAR-SKYLINE", "Nominal Clear Operations"),
]

MARGIN_BANDS = {
    "Electronics": (0.24, 58.0, 22.0),
    "Apparel": (0.54, 24.0, 11.0),
    "Home_Living": (0.42, 46.0, 19.0),
    "Beauty": (0.66, 16.0, 9.0),
    "Footwear": (0.48, 28.0, 12.0),
    "Accessories": (0.62, 18.0, 8.0),
}

REGION_COST_MULTIPLIER = {
    "North America": 1.00,
    "Europe": 1.18,
    "APAC": 1.24,
    "LATAM": 1.32,
}


def generate_extension_datasets(output_dir: Path, seed: int = 2026) -> tuple[int, int]:
    """Generate margin catalog and external disruption feed CSVs deterministically."""
    rng = random.Random(seed)
    output_dir.mkdir(parents=True, exist_ok=True)

    margin_rows: list[list] = []
    for region in REGIONS:
        mult = REGION_COST_MULTIPLIER[region]
        for category in CATEGORIES:
            base_margin, hub_fee, carrier_fee = MARGIN_BANDS[category]
            gross_margin_pct = round(max(0.18, min(0.75, base_margin + rng.uniform(-0.03, 0.03))), 3)
            hub_switch_cost = round(hub_fee * mult, 2)
            carrier_upgrade_cost = round(carrier_fee * mult, 2)
            # Threshold at which an order breaks even on reroute execution cost
            breakeven_usd = round((hub_switch_cost + carrier_upgrade_cost) / gross_margin_pct, 2)
            margin_rows.append([
                region,
                category,
                gross_margin_pct,
                hub_switch_cost,
                carrier_upgrade_cost,
                breakeven_usd,
                "FIN-POL-2026-04",
            ])

    margin_path = output_dir / "sku_margin_cost_catalog.csv"
    with margin_path.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow([
            "region",
            "product_category",
            "gross_margin_pct",
            "hub_switch_cost_usd",
            "carrier_upgrade_cost_usd",
            "breakeven_order_usd",
            "policy_ref",
        ])
        w.writerows(margin_rows)

    disruption_rows: list[list] = []
    windows = [
        ("2026-11-15T12:00:00Z", -0.05),
        ("2026-11-15T13:30:00Z", 0.00),
        ("2026-11-15T14:30:00Z", 0.05),
    ]
    # Deliberate realistic operational pattern for 14:30Z:
    # WH-EU-AMS (Europe fallback) is healthy; WH-APAC-TYO has elevated outer typhoon advisory
    # (testing fallback congestion gating!), WH-EU-FRA and WH-APAC-SIN are severely disrupted.
    base_scores = {
        "WH-NA-ORD": (0.28, 0.22, 1.5),
        "WH-NA-LAX": (0.44, 0.52, 4.2),
        "WH-EU-FRA": (0.76, 0.68, 7.8),
        "WH-EU-AMS": (0.12, 0.14, 0.4),
        "WH-APAC-SIN": (0.79, 0.72, 8.5),
        "WH-APAC-TYO": (0.64, 0.58, 6.4),
        "WH-LATAM-GRU": (0.56, 0.61, 5.1),
        "WH-LATAM-MEX": (0.18, 0.20, 0.8),
    }

    for ts, delta in windows:
        for hub_id, region, primary_carrier, incident in HUB_CATALOG:
            w_sev, c_cong, d_hrs = base_scores[hub_id]
            weather = round(max(0.05, min(0.98, w_sev + delta)), 2)
            customs = round(max(0.05, min(0.98, c_cong + delta)), 2)
            exp_delay = round(max(0.2, d_hrs + (delta * 10.0)), 1)
            composite = round((0.55 * weather) + (0.45 * customs), 3)
            advisory = (
                "CRITICAL_DISRUPTION" if composite >= 0.60
                else ("MODERATE_WATCH" if composite >= 0.35 else "NORMAL")
            )
            disruption_rows.append([
                ts,
                hub_id,
                region,
                primary_carrier,
                weather,
                customs,
                composite,
                exp_delay,
                incident if composite >= 0.35 else "Clear Sky & Normal Flow",
                advisory,
            ])

    disruption_path = output_dir / "carrier_weather_disruption_feed.csv"
    with disruption_path.open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow([
            "observed_at_utc",
            "warehouse_id",
            "region",
            "primary_carrier_id",
            "weather_severity_index",
            "customs_congestion_index",
            "composite_disruption_score",
            "expected_extra_delay_hours",
            "incident_summary",
            "advisory_level",
        ])
        w.writerows(disruption_rows)

    return len(margin_rows), len(disruption_rows)


def main() -> None:
    parser = argparse.ArgumentParser(description="Generate SkillVille Original Extension datasets.")
    parser.add_argument("--output-dir", default=str(Path(__file__).resolve().parent))
    parser.add_argument("--seed", type=int, default=2026)
    args = parser.parse_args()
    m_cnt, d_cnt = generate_extension_datasets(Path(args.output_dir), seed=args.seed)
    print(f"[OK] Generated sku_margin_cost_catalog.csv ({m_cnt} rows) and carrier_weather_disruption_feed.csv ({d_cnt} rows)")


if __name__ == "__main__":
    main()


"""Cross-Layer Schema, Security, and Governance Drift Sentinel.

Inspects Projects 1-5 in the local SkillVille workspace (without mutating
cloud state) to detect cross-project configuration drift before deployment:
  - Project ID uniformity (rejecting legacy `gdp-event-dnx7af`)
  - Project 2 OKF v0.3 workspace bundle integrity & link resolution
  - Project 3 Iceberg SQL null-safe FULL OUTER JOIN arithmetic (`COALESCE`)
  - Project 4 & Project 5 Private IP & authenticated Cloud Run parity
  - MCP Toolbox write-tool isolation (`alloydb_trigger_vip_reroute`)
  - `--condition=None` enforcement across all IAM bindings
"""

from __future__ import annotations

import os
import subprocess
import sys
import tempfile
from dataclasses import asdict, dataclass
from pathlib import Path
import yaml


@dataclass(frozen=True)
class DriftCheckResult:
    check_id: str
    layer: str
    status: str  # PASS | FAIL
    detail: str

    def to_dict(self) -> dict:
        return asdict(self)


def check_no_legacy_project_id(workspace_root: Path) -> DriftCheckResult:
    """Verify legacy `gdp-event-dnx7af` does not appear in any project source files."""
    hits: list[str] = []
    for proj in sorted(workspace_root.glob("Project0*")):
        for path in proj.rglob("*"):
            if (
                not path.is_file()
                or ".git" in path.parts
                or "__pycache__" in path.parts
                or ".venv" in path.parts
                or path.suffix.lower() in {".jpg", ".jpeg", ".png", ".pdf"}
                or path.name == ".env"
            ):
                continue
            if "gdp-event-dnx7af" in path.read_text(encoding="utf-8", errors="ignore"):
                hits.append(str(path.relative_to(workspace_root)))
    if hits:
        return DriftCheckResult("LEGACY_PROJECT_ABSENT", "Cross-Project", "FAIL", f"Found legacy ID in: {hits}")
    return DriftCheckResult("LEGACY_PROJECT_ABSENT", "Cross-Project", "PASS", "Zero references to gdp-event-dnx7af across P1-P5.")


def check_p2_okf_bundle(workspace_root: Path) -> DriftCheckResult:
    """Validate Project 2 OKF v0.3 workspace bundle frontmatter and link targets."""
    bundle = workspace_root / "Project02-Knowledge-Catalog" / "kcmd-workspace" / "bundle"
    if not bundle.is_dir():
        return DriftCheckResult("P2_OKF_BUNDLE", "Project 2 Knowledge Catalog", "FAIL", "kcmd-workspace/bundle directory missing.")

    errors: list[str] = []
    ids: set[str] = set()
    files = sorted(bundle.rglob("*.md"))
    for f in files:
        rel_id = f.relative_to(bundle).with_suffix("").as_posix()
        ids.add(rel_id)
        raw = f.read_text(encoding="utf-8")
        sep = "\r\n---\r\n" if "\r\n---\r\n" in raw else "\n---\n"
        if not raw.startswith("---") or sep not in raw:
            errors.append(f"{rel_id}: invalid frontmatter delimiters")
            continue
        fm = yaml.safe_load(raw.split(sep, 1)[0].lstrip("-").strip())
        if not isinstance(fm, dict) or not fm.get("title"):
            errors.append(f"{rel_id}: missing frontmatter title")

    links_doc = yaml.safe_load((bundle / "_links.yaml").read_text(encoding="utf-8")) or {}
    links = links_doc.get("links", [])
    for link in links:
        for ep in link.get("entries", []):
            if isinstance(ep, str) and ep not in ids:
                errors.append(f"link {link.get('id')} missing entry {ep}")
            elif isinstance(ep, dict) and ep.get("type") == "SOURCE" and ep.get("name") not in ids:
                errors.append(f"link {link.get('id')} missing SOURCE {ep.get('name')}")

    if errors:
        return DriftCheckResult("P2_OKF_BUNDLE", "Project 2 Knowledge Catalog", "FAIL", "; ".join(errors[:5]))
    return DriftCheckResult(
        "P2_OKF_BUNDLE",
        "Project 2 Knowledge Catalog",
        "PASS",
        f"{len(files)} entries and {len(links)} links validated with 0 structural errors.",
    )


def check_p3_time_travel_safety(workspace_root: Path) -> DriftCheckResult:
    """Verify Project 3 time-travel delta SQL uses COALESCE across FULL OUTER JOIN."""
    sql_path = workspace_root / "Project03-Borderless-Lakehouse" / "sql" / "02_bq_time_travel_audit.sql"
    txt = sql_path.read_text(encoding="utf-8")
    if (
        "COALESCE(a.vip_sla_breached_orders, 0)" in txt
        and "COALESCE(b.vip_sla_breached_orders, 0)" in txt
        and "COALESCE(a.vip_revenue_at_risk_usd, 0)" in txt
        and "COALESCE(b.vip_revenue_at_risk_usd, 0)" in txt
    ):
        return DriftCheckResult("P3_TIMETRAVEL_COALESCE", "Project 3 Lakehouse", "PASS", "FULL OUTER JOIN deltas guarded by COALESCE(..., 0).")
    return DriftCheckResult("P3_TIMETRAVEL_COALESCE", "Project 3 Lakehouse", "FAIL", "Missing COALESCE guard in 02_bq_time_travel_audit.sql.")


def check_p4_p5_private_network_and_auth_parity(workspace_root: Path) -> DriftCheckResult:
    """Ensure Project 4 Private PSA default aligns with Project 5 ipType, VPC Egress, and IAM auth."""
    p4_create = (workspace_root / "Project04-AlloyDB-Lakehouse" / "infra" / "02_create_alloydb_cluster.sh").read_text(encoding="utf-8")
    p5_deploy = (workspace_root / "Project05-MultiAgent" / "infra" / "03_deploy_cloud_run.sh").read_text(encoding="utf-8")
    p5_tpl = (workspace_root / "Project05-MultiAgent" / "toolbox" / "tools.template.yaml").read_text(encoding="utf-8")
    p5_renderer = workspace_root / "Project05-MultiAgent" / "toolbox" / "render_tools_yaml.py"

    issues: list[str] = []
    if 'ALLOYDB_PUBLIC_IP="${ALLOYDB_PUBLIC_IP:-false}"' not in p4_create:
        issues.append("P4 02_create_alloydb_cluster.sh does not default ALLOYDB_PUBLIC_IP to false")
    if "{{ALLOYDB_IP_TYPE}}" not in p5_tpl:
        issues.append("P5 tools.template.yaml is not parameterized with {{ALLOYDB_IP_TYPE}}")
    if "--vpc-egress=private-ranges-only" not in p5_deploy:
        issues.append("P5 03_deploy_cloud_run.sh missing Direct VPC Egress (--vpc-egress=private-ranges-only)")
    if "--no-allow-unauthenticated" not in p5_deploy:
        issues.append("P5 03_deploy_cloud_run.sh missing --no-allow-unauthenticated default")
    if "roles/dataplex.contentUser" not in p5_deploy:
        issues.append("P5 03_deploy_cloud_run.sh missing roles/dataplex.contentUser binding")

    with tempfile.TemporaryDirectory() as tmpdir:
        out = Path(tmpdir) / "tools.yaml"
        env = dict(os.environ)
        env["PROJECT_ID"] = "gdp-event-nbamwt"
        env.pop("ALLOYDB_IP_TYPE", None)
        env.pop("ALLOYDB_PUBLIC_IP", None)
        subprocess.run(
            [sys.executable, str(p5_renderer), "--template", str(workspace_root / "Project05-MultiAgent" / "toolbox" / "tools.template.yaml"), "--output", str(out)],
            check=True,
            env=env,
            capture_output=True,
            text=True,
        )
        rendered = out.read_text(encoding="utf-8")
        if 'ipType: "private"' not in rendered and "ipType: private" not in rendered:
            issues.append("P5 renderer did not default ipType to private")

    if issues:
        return DriftCheckResult("P4_P5_NETWORK_AUTH_PARITY", "Projects 4 & 5", "FAIL", "; ".join(issues))
    return DriftCheckResult(
        "P4_P5_NETWORK_AUTH_PARITY",
        "Projects 4 & 5",
        "PASS",
        "Private PSA (P4) matches ipType=private + Direct VPC Egress + --no-allow-unauthenticated + contentUser (P5).",
    )


def check_p5_write_tool_isolation(workspace_root: Path) -> DriftCheckResult:
    """Confirm only one MCP write tool exists (`alloydb_trigger_vip_reroute`) and read tools set readOnlyHint."""
    tpl = workspace_root / "Project05-MultiAgent" / "toolbox" / "tools.template.yaml"
    docs = [d for d in yaml.safe_load_all(tpl.read_text(encoding="utf-8")) if d is not None]
    tools = [d for d in docs if d.get("kind") == "tool"]
    write_tools = [t["name"] for t in tools if t.get("source") == "alloydb-action-source"]
    unannotated_reads = [
        t["name"]
        for t in tools
        if t.get("source") == "alloydb-readonly-source"
        and not (t.get("annotations") or {}).get("readOnlyHint")
    ]
    if write_tools != ["alloydb_trigger_vip_reroute"] or unannotated_reads:
        return DriftCheckResult(
            "P5_WRITE_ISOLATION",
            "Project 5 MCP Toolbox",
            "FAIL",
            f"write_tools={write_tools}, unannotated_reads={unannotated_reads}",
        )
    return DriftCheckResult(
        "P5_WRITE_ISOLATION",
        "Project 5 MCP Toolbox",
        "PASS",
        f"Verified {len(tools)} MCP tools; only 'alloydb_trigger_vip_reroute' binds alloydb-action-source.",
    )


def check_iam_conditions(workspace_root: Path) -> DriftCheckResult:
    """Verify every add-iam-policy-binding command across P1-P5 specifies --condition=None."""
    violations: list[str] = []
    total_scripts = 0
    for proj in sorted(workspace_root.glob("Project0*")):
        for sh in sorted(proj.rglob("*.sh")):
            if ".git" in sh.parts:
                continue
            total_scripts += 1
            txt = sh.read_text(encoding="utf-8")
            if "add-iam-policy-binding" in txt and "--condition=None" not in txt:
                violations.append(str(sh.relative_to(workspace_root)))
    if violations:
        return DriftCheckResult("IAM_CONDITION_NONE", "Cross-Project IAM", "FAIL", f"Missing --condition=None in: {violations}")
    return DriftCheckResult("IAM_CONDITION_NONE", "Cross-Project IAM", "PASS", f"All {total_scripts} shell scripts comply with --condition=None.")


def run_all_drift_checks(workspace_root: Path) -> list[DriftCheckResult]:
    """Execute all cross-layer drift checks against workspace_root."""
    return [
        check_no_legacy_project_id(workspace_root),
        check_p2_okf_bundle(workspace_root),
        check_p3_time_travel_safety(workspace_root),
        check_p4_p5_private_network_and_auth_parity(workspace_root),
        check_p5_write_tool_isolation(workspace_root),
        check_iam_conditions(workspace_root),
    ]

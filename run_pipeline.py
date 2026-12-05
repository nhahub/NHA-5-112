"""
run_pipeline.py - runs the whole ENSO pipeline, in order, in one command.

    1 collect   python data/collect_data.py
    2 load      python dbt/ENSO-Data-Modeling/ENSO-DBT/load_staging_Incremental.py   (staging, incremental)
    3 seed      dbt seed
    4 build     dbt build                      (bronze -> silver -> gold, with tests)
    5 compile   dbt compile --select business_questions
    6 split     python split_queries.py        (one .sql file per business question)

Run it from the repository root, inside the activated virtual environment:

    python run_pipeline.py                      # everything, on the "local" dbt target
    python run_pipeline.py --dry-run            # only prints what it would run
    python run_pipeline.py --skip collect       # e.g. when the data files are already fresh
    python run_pipeline.py --from build         # start at a step (collect load seed build compile split)
    python run_pipeline.py --only split         # run one step
    python run_pipeline.py --full-refresh       # dbt build --full-refresh (rebuild the incremental bronze models)
    python run_pipeline.py --target dev         # the shared server: refused unless you add --allow-shared

Before the 'load' step the same terminal must have the database variables set
(DBT_SQLSERVER_HOST_001, DBT_SQLSERVER_USER_001, DBT_SQLSERVER_PASSWORD_001, and DBT_LOCAL_PASSWORD for the local target).
The pipeline stops at the first step that fails.
"""
from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DBT_PROJECT = ROOT / "dbt" / "ENSO-Data-Modeling" / "ENSO-DBT" / "ENSO"
LOADER = DBT_PROJECT.parent / "load_staging_Incremental.py"
COLLECT = ROOT / "data" / "collect_data.py"
STEPS = ["collect", "load", "seed", "build", "compile", "split"]


def dbt_cmd() -> list[str]:
    exe = shutil.which("dbt")
    return [exe] if exe else [sys.executable, "-m", "dbt.cli.main"]


def plan(args) -> list[tuple[str, list[str], Path]]:
    tgt = ["--target", args.target]
    build = ["build", *tgt] + (["--full-refresh"] if args.full_refresh else [])
    return [
        ("collect", [sys.executable, str(COLLECT)] + (["--force"] if args.force else []), ROOT),
        ("load", [sys.executable, str(LOADER)], LOADER.parent),
        ("seed", dbt_cmd() + ["seed", *tgt], DBT_PROJECT),
        ("build", dbt_cmd() + build, DBT_PROJECT),
        ("compile", dbt_cmd() + ["compile", "--select", "business_questions", *tgt], DBT_PROJECT),
        ("split", [sys.executable, "split_queries.py"], DBT_PROJECT),
    ]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--target", default="local", help="dbt target from profiles.yml (default: local)")
    ap.add_argument("--allow-shared", action="store_true", help="allow --target dev (the shared server)")
    ap.add_argument("--skip", nargs="+", choices=STEPS, default=[], help="steps to skip")
    ap.add_argument("--from", dest="start", choices=STEPS, help="start at this step")
    ap.add_argument("--only", choices=STEPS, help="run only this step")
    ap.add_argument("--force", action="store_true", help="collect_data.py --force (ignore its freshness checks)")
    ap.add_argument("--full-refresh", action="store_true", help="dbt build --full-refresh")
    ap.add_argument("--dry-run", action="store_true", help="print the commands without running them")
    args = ap.parse_args()

    if args.target == "dev" and not args.allow_shared:
        print("Refusing to run on target 'dev' (the shared server). Use the 'local' target, or add --allow-shared.")
        return 2

    chosen = [s for s in STEPS if s not in args.skip]
    if args.start:
        chosen = [s for s in chosen if STEPS.index(s) >= STEPS.index(args.start)]
    if args.only:
        chosen = [args.only]

    print(f"Pipeline on target '{args.target}': {' -> '.join(chosen)}")
    results, t_all = [], time.time()
    for name, cmd, cwd in plan(args):
        if name not in chosen:
            continue
        print(f"\n{'=' * 70}\n[{name}]  {' '.join(cmd)}\n  (in {cwd})\n{'=' * 70}", flush=True)
        if args.dry_run:
            results.append((name, "dry-run", 0.0))
            continue
        t0 = time.time()
        rc = subprocess.call(cmd, cwd=cwd)
        results.append((name, "OK" if rc == 0 else f"FAILED (exit {rc})", time.time() - t0))
        if rc != 0:
            break

    print("\nSummary")
    for name, status, secs in results:
        print(f"  {name:8s} {status:18s} {secs:7.1f}s")
    failed = any(s.startswith("FAILED") for _, s, _ in results)
    if failed:
        print("\nStopped at the first failure. Fix it, then continue with:  python run_pipeline.py --from "
              + results[-1][0])
    else:
        print(f"\nDone in {time.time() - t_all:.0f}s. Queries: {DBT_PROJECT / 'target' / 'compiled' / 'ENSO' / 'analyses' / 'queries'}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())

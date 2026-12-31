#!/usr/bin/env python3
"""Reconstruct a history-stripped base workspace for a WebDevHorizon task from upstream GitHub."""
import argparse
import json
import shutil
import subprocess
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(description="Clone upstream repository at the task base commit and strip Git history.")
    parser.add_argument("--task-dir", type=Path, required=True, help="Path to benchmark/tasks/webdevhorizon-NNN")
    parser.add_argument("--output-dir", type=Path, required=True, help="Target clean workspace directory")
    parser.add_argument("--commit", type=str, default=None, help="Optional explicit base commit SHA override")
    parser.add_argument("--force", action="store_true", help="Overwrite an existing non-empty output directory")
    args = parser.parse_args()

    manifest = json.loads((args.task_dir / "task_manifest.json").read_text())
    url = manifest["upstream_url"] + ".git"
    commit = args.commit or manifest["base_commit"]

    if args.output_dir.exists() and any(args.output_dir.iterdir()):
        if not args.force:
            parser.error(f"Output directory {args.output_dir} already exists and is non-empty; pass --force to overwrite.")
        shutil.rmtree(args.output_dir)
    args.output_dir.mkdir(parents=True, exist_ok=True)

    subprocess.run(["git", "init", "-q"], cwd=args.output_dir, check=True)
    subprocess.run(["git", "remote", "add", "origin", url], cwd=args.output_dir, check=True)
    subprocess.run(["git", "fetch", "--depth", "1", "origin", commit], cwd=args.output_dir, check=True)
    subprocess.run(["git", "checkout", "-q", "--detach", "FETCH_HEAD"], cwd=args.output_dir, check=True)
    shutil.rmtree(args.output_dir / ".git")
    subprocess.run(["git", "init", "-q"], cwd=args.output_dir, check=True)
    subprocess.run(["git", "add", "-A"], cwd=args.output_dir, check=True)
    subprocess.run(
        ["git", "-c", "user.name=benchmark", "-c", "user.email=benchmark@localhost", "commit", "-qm", "base"],
        cwd=args.output_dir,
        check=True,
    )
    print(f"Prepared history-stripped workspace for {manifest['task_id']} at {commit[:12]} -> {args.output_dir}")


if __name__ == "__main__":
    main()

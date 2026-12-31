#!/usr/bin/env python3
"""Print main 9-model leaderboard, Hard-59 summary, and 40-task native-harness comparison."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
data = json.loads((ROOT / "results/evaluation_summary.json").read_text())

print(f"=== {data['benchmark_version']} ===")
print(f"{'Model':20s} {'Effort':7s} {'Resolved':10s} {'Rate (%)':9s} {'Avg Steps':10s} {'In (M)':8s} {'Out (M)':8s} {'Avg Cost':10s}")
print("-" * 88)
for r in data["main_results_table3"]:
    cost_s = f"${r['avg_cost']:.2f}" if r["currency"] == "USD" else f"CNY {r['avg_cost']:.2f}"
    print(f"{r['model']:20s} {r['reasoning_effort']:7s} {r['resolved']:2d}/114     {r['resolved_pct']:6.2f}%   {r['avg_agent_steps']:8.2f}   {r['avg_input_tokens_M']:6.3f}   {r['avg_output_tokens_M']:6.3f}   {cost_s:10s}")

print("\n=== Native-Harness Comparison (Stratified 40-Task Subset) ===")
for c in data["native_harness_40task_table4"]["comparisons"]:
    print(f"{c['model']:14s} | mini-swe-agent: {c['mini_swe_agent_pct']:5.2f}% ({c['mini_swe_agent_resolved']}) | {c['native_harness']:20s}: {c['native_pct']:5.2f}% ({c['native_resolved']})")

<h1 align="center">WebDevHorizon</h1>

<p align="center"><strong>Evaluating Coding Agents on Complete Web Feature Delivery</strong></p>

<p align="center"><strong>ICLR 2027</strong></p>

<p align="center">Lishui Fan<sup>1,2,5</sup>, Zhiyuan Zhai<sup>3,5</sup>, Jingyao Li<sup>5</sup>, Michelle Shu<sup>4,5</sup>, Bingjin Chen<sup>5</sup>, Zheng-Fan Wu<sup>5&dagger;</sup>, Zhongxin Liu<sup>1,2&dagger;</sup><br>
<sup>1</sup>College of Computer Science and Technology, Zhejiang University &middot; <sup>2</sup>The State Key Laboratory of Blockchain and Data Security, Zhejiang University<br>
<sup>3</sup>Fudan University &middot; <sup>4</sup>Cornell University &middot; <sup>5</sup>Baidu Inc.<br>
<sub>&dagger;Corresponding authors.</sub></p>

<p align="center"><a href="#benchmark-overview">Benchmark</a> · <a href="#dataset-statistics">Statistics</a> · <a href="#results">Results</a> · <a href="#repository-structure">Structure</a> · <a href="#evaluation-quickstart">Evaluation Quickstart</a> · <a href="#citation">Citation</a></p>

Delivering a user-facing feature in an established Web codebase requires coordinated changes across frontend interfaces, backend handlers, and often database schemas, verified across runtime layers through iterative feedback. **WebDevHorizon** is a benchmark of **114 shipped full-stack Web features** reconstructed from **52 releases** across **24 public Web repositories**. Each task pairs a stakeholder-perspective product request and a history-stripped codebase snapshot with deterministic, human-verified acceptance checks spanning component logic, live HTTP/API contracts, persistent state, and real-browser workflows.

![WebDevHorizon reconstructs shipped product features from release history, authors natural-language requests without leaking implementation paths, and evaluates candidate patches with hidden multi-surface target and regression checks.](figures/webdevhorizon-overview.png)

## Benchmark Overview

- **Shipped product feature as task unit.** Feature boundaries are reconstructed from release notes and linked merged pull requests rather than isolated single-layer issues. Every reference implementation modifies both frontend and backend code, and 11 tasks additionally require database schema or migration changes.
- **Natural product request as task interface.** Agents receive a stakeholder-perspective natural-language request (median 448 words) and a base repository snapshot stripped of Git history in a network-isolated container (`7,200s` agent budget, `1,800s` verifier budget).
- **Multi-surface deterministic verification.** Across 114 tasks, WebDevHorizon executes **1,168 fail-to-pass (F2P) target checks** and **377 pass-to-pass (P2P) regression checks** without LLM judges: 34 tasks run 222 Playwright checks in a real browser, 53 further tasks run frontend component checks, and 27 tasks verify API responses, server-rendered HTML, or persistent database state.

![Distribution of all 114 WebDevHorizon tasks by application domain, primary query intent, and tested behavior categories.](figures/benchmark-characteristics.png)

## Dataset Statistics

| Attribute | Median | 25th–75th Percentile | Range / Total |
| --- | ---: | ---: | ---: |
| Request length (words) | 448 | 358.25–546 | 60–832 |
| Codebase lines (non-test) | 428,704 | — | 24 repositories |
| Codebase files (non-test) | 2,201.5 | — | 52 releases |
| Reference patch files (non-test) | 10.5 | 8–17.75 | 2–67 |
| Reference patch lines (non-test) | 336.5 | 162–763.75 | 16–2,951 |
| Reference functions edited | 23 | — | Tree-sitter callables |
| Behavioral claims | 2 | 1–3 | 1–8 (254 total) |
| Target checks (F2P) | 9 | 8–11.75 | 1–26 (1,168 total) |
| Regression checks (P2P) | 3 | 2–3 | 1–33 (377 total) |

## Results

Performance of nine frontier coding models evaluated on all 114 tasks under `mini-swe-agent` at each model's highest supported reasoning effort (`7,200s` agent budget, `1,800s` verifier budget). A task is resolved only when every declared F2P target check and P2P regression check passes.

| Model (Reasoning Effort) | Resolved (%) | Tasks | Avg. Agent Steps | Avg. Tokens In / Out (M) | Avg. Cost | Hard-59 (%) |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| **Opus 5.5 (max)** | **54.39** | 62/114 | 72.58 | 3.707 / 0.042 | $6.18 | **23.7** |
| **GPT-6.1-Sol (max)** | **54.39** | 62/114 | 61.37 | 7.871 / 0.046 | $1.86 | **23.7** |
| GPT-5.6-Sol (max) | 48.25 | 55/114 | 87.45 | 15.982 / 0.110 | $18.62 | 16.9 |
| Kimi-K3 (max) | 47.37 | 54/114 | 178.80 | 20.821 / 0.083 | $8.04 | 15.3 |
| DeepSeek-V4-Pro (max) | 46.49 | 53/114 | 184.00 | 32.679 / 0.089 | $0.28 | 13.6 |
| DeepSeek-V4-Flash (max) | 42.11 | 48/114 | 195.01 | 29.854 / 0.141 | $0.18 | 8.5 |
| GLM-5.2 (max) | 31.58 | 36/114 | 176.09 | 15.408 / 0.064 | CNY 33.62 | 5.1 |
| Hy3 (high) | 21.05 | 24/114 | 125.18 | 8.771 / 0.070 | $0.61 | 1.7 |
| Qwen3.7-Max (xhigh) | 13.16 | 15/114 | 114.33 | 7.329 / 0.029 | CNY 21.42 | 3.4 |

On the stratified 40-task evaluation subset, both top models achieve higher resolution under `mini-swe-agent` than under their native harnesses (`Opus 5.5`: **52.50%** vs. **35.00%** on `Claude Code`; `GPT-6.1-Sol`: **50.00%** vs. **42.50%** on `Codex`).

## Repository Structure

- `benchmark/tasks.jsonl` and `benchmark/tasks/webdevhorizon-NNN/`: All 114 task specifications (`instruction.md`, `expected.json`, `task_manifest.json`, and license-audited test patches; for the 35 tasks from license-restricted upstream repositories, only standalone supplemental test diffs are redistributed without modified upstream test files).
- `benchmark/hard_59.json`, `benchmark/stratified_40.json`, and `benchmark/subset_20.json`: Task identifiers for the 59-task diagnostic Hard subset, the 40-task stratified subset, and the 20-task controlled `Avg@3` subset.
- `evaluation/`:
  - `reconstruct_workspace.py`: Reconstructs a clean, history-stripped base workspace at `base_commit` from the upstream repository.
  - `evaluate_task.py`: Applies a candidate patch and hidden test patch, runs or grades named F2P/P2P check outcomes against `expected.json`, and outputs binary task resolution.
  - `summarize_results.py`: Prints the main 9-model leaderboard and native-harness comparison from `results/evaluation_summary.json`.
- `results/evaluation_summary.json`: Aggregated 9-model evaluation metrics, 40-task native-harness comparison, repeated `Avg@3` stability outcomes, local-test validation breakdown, failure taxonomy counts, and check-source ablations.
- `licenses/THIRD_PARTY_NOTICES.md`: Upstream repository licenses and redistribution policy across all 24 source projects.

## Evaluation Quickstart

Inspect the published evaluation summary:

```sh
python3 evaluation/summarize_results.py
```

Reconstruct a clean history-stripped workspace for any task at its exact pre-feature `base_commit`:

```sh
python3 evaluation/reconstruct_workspace.py \
  --task-dir benchmark/tasks/webdevhorizon-001 \
  --output-dir /tmp/wdh-001-workspace
```

Apply an agent's candidate patch and grade check outcomes against `expected.json`:

```sh
python3 evaluation/evaluate_task.py \
  --task-dir benchmark/tasks/webdevhorizon-001 \
  --workspace /tmp/wdh-001-workspace \
  --agent-patch /path/to/candidate.diff \
  --check-results-json /path/to/parsed_checks.json
```

## License

Our natural-language task specifications, check declarations, and evaluation scripts are released under the [MIT License](LICENSE). Upstream repositories remain governed by their respective licenses documented in [licenses/THIRD_PARTY_NOTICES.md](licenses/THIRD_PARTY_NOTICES.md).

## Citation

```bibtex
@inproceedings{fan2027webdevhorizon,
  title     = {{WebDevHorizon}: Evaluating Coding Agents on Complete Web Feature Delivery},
  author    = {Fan, Lishui and Zhai, Zhiyuan and Li, Jingyao and Shu, Michelle and Chen, Bingjin and Wu, Zheng-Fan and Liu, Zhongxin},
  booktitle = {International Conference on Learning Representations (ICLR)},
  year      = {2027}
}
```

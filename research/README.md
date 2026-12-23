# VerifierLab

A personal research project studying evidence-driven AI engineering for privacy-preserving offline language tools.

## Existing evidence

The public KalonixReal repository contains an existing grammar-engine release v9.7.5, reported external evaluation results, source code, trained taggers, and a model card. This repository does not claim those measurements were independently reproduced. It also does not claim employment, university affiliation, professional qualifications, company registration, or OpenAI endorsement.

- Existing repository: https://github.com/KalonixReal/grammar-engine
- Published release: https://github.com/KalonixReal/grammar-engine/releases/tag/v9.7.5-bundle
- Model card: https://github.com/KalonixReal/grammar-engine/blob/main/grammar-engine-v9.7.2/model/MODEL_CARD.md
- Other public engineering portfolio: https://github.com/KalonixReal/nzoi-enhanced

The repository reports v9.7.4 CoNLL-2014 F0.5 of 0.0637 and FCE test F0.5 of 0.1298, despite high internal scores. The internal FRESH examples were later used to guide changes; do not present them as untouched validation. Five measured neural-tagger variations reportedly failed to improve the rule cascade. These are concrete engineering weaknesses to investigate, not claimed frontier-model results.

## Proposed experiment

Can an advanced engineering agent close the external generalization gap without increasing unwanted corrections, exceeding a 100 MB single-file offline artifact, or sacrificing warm CPU latency? Compare strong public baselines, freeze datasets, measure real browser behavior, track all changes, and report individual failures. Use permitted datasets and components only; do not publish user writing or redistribute restricted datasets.

Initial proposed measurable milestones: CoNLL-2014 F0.5 >= 0.30, <5% clean-sentence false alerts, <100 MB complete HTML, median warm latency <200 ms on named hardware. These are targets, not results. A stronger stretch target is established only after reproducing the baseline. Use official scorers for external benchmarks; the tiny included development evaluator is not a replacement.

## Quick demo

The notebook is published from docs/index.html. The static site has no external scripts, fonts or data collection. Run:
```
python research/eval/check.py --identity
python research/eval/check.py --self-test
```
The development fixture is deliberately small; it only validates evaluator plumbing. No model is tested or rated by this command.

## Status

Public research proposal and initial evaluation fixture. No frontier-model experiments have been conducted, and external benchmark results have not yet been independently reproduced. Visit https://kalonixreal.github.io/grammar-engine/ for the research overview.

# Grammar Engine

An offline English grammar and spelling correction system developed under **VerifierLab**, a personal research initiative.

[Research notebook](https://kalonixreal.github.io/grammar-engine/) · [Latest release (v9.7.5)](https://github.com/KalonixReal/grammar-engine/releases/tag/v9.7.5-bundle) · [Research protocol](research/protocol.md)

[Hugging Face model artifacts (v9.7.2)](https://huggingface.co/Kalion1Kalion/grammar-engine-v9.7.2)

## Project overview

The engine combines a deterministic, precision-first rule cascade with an experimental neural edit tagger. It runs in a single-file HTML editor without a server. The shipped tagger is dormant by threshold; prior tagger experiments did not improve the rule cascade. The research question is whether engineering agents can improve external generalization without making already-correct writing worse or exceeding offline deployment constraints.

## Reported results

| Benchmark (v9.7.4) | Metric | Reported result |
| --- | --- | ---: |
| CoNLL-2014 | F0.5 | 0.0637 |
| FCE test | F0.5 | 0.1298 |
| JFLEG | GLEU | 0.4229 |
| Internal FRESH development set | F0.5 | 0.965 |

These are the original project records, not independently reproduced results. The scoring protocols and data splits differ. Internal examples informed development and are not an untouched holdout.

## Repository guide

| Location | Purpose |
| --- | --- |
| [Releases](https://github.com/KalonixReal/grammar-engine/releases) | Versioned bundles, including v9.7.5 and earlier builds. |
| [grammar-engine-v9.7.2/](grammar-engine-v9.7.2/) | Versioned source, model card, training and evaluation artifacts. |
| [gec-train/](gec-train/) | Existing grammar correction training code. |
| [research/](research/) | Proposed evaluation protocol and initial evaluator fixture. |
| [docs/](docs/) | Research notebook and original evaluation/delivery records. |
| [Older source versions](grammar-engine-v9.5.0/) | Historical versioned builds preserved in place for reproducibility. |

The previous repository's release history, versioned folders, and original delivery notes remain available. Legacy assets are retained at their original paths to avoid breaking external references.

## Next experiment

Reproduce public benchmark scores, freeze independent clean and error test sets, compare permitted designs and report tradeoffs. Initial targets are CoNLL-2014 F0.5 ≥ 0.30, clean false alerts below 5%, complete offline HTML under 100 MB and median warm latency below 200 ms. These are proposed goals, not achieved results.

Run the evaluator fixture from the repository root:

    python research/eval/check.py --identity
    python research/eval/check.py --self-test

The fixture checks evaluator behavior only; it is not a neural-model evaluation.

See the [existing model card](grammar-engine-v9.7.2/model/MODEL_CARD.md) for original model and licensing information, and [original evaluation records](docs/original-evaluation-records.md) for the historical detail.
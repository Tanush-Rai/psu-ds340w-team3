# DSBench saved-result verification

This folder contains an independent check of the summary metrics produced by the original DSBench evaluation script using the **authors' saved data-modeling results**.

It is separate from our [synthetic cleaning and verification experiment](../experiments/README.md).

## Background

**Parent paper:** Jing et al., *DSBench: How Far Are Data Science Agents from Becoming Data Science Experts?*, ICLR 2025.  
[Paper](https://arxiv.org/abs/2409.07703) · [Official implementation](https://github.com/LiqiangJing/DSBench)

The repository retains the authors' `show_result.py`, task metadata, and saved outputs. Our `verify_official_demo.py` launches the original summary script and checks its four reported values against the documented results.

## Run the verification

From the repository root:

```bash
python -m pip install -r requirements.txt
python team3_work/verify_official_demo.py
```

A successful run prints the metrics, confirms that all four match, and writes `team3_work/verification_output.json`.

## Saved-result metrics

| Metric | Value |
| --- | ---: |
| Task completion rate | 0.16216216216216217 |
| Recorded total cost | 2.7426375 |
| Recorded total time (seconds) | 8325.69773888588 |
| Normalized performance | 0.06518438585408579 |

The result-checking script is intended to make the calculation repeatable and to flag unexpected differences. It **does not** rerun the underlying models, train an agent, or reproduce the complete data-analysis benchmark.

## Files

- [`verify_official_demo.py`](verify_official_demo.py) — executes and verifies the original evaluation summary.
- [`../show_result.py`](../show_result.py) — the authors' saved-result summary code.
- [`../data.json`](../data.json) — modeling-task metadata.
- [`../save_performance/`](../save_performance/) and [`../output_model/`](../output_model/) — saved performance and model-output data.
- [`../.github/workflows/verify-dsbench.yml`](../.github/workflows/verify-dsbench.yml) — automated verification workflow.

## Input safety

The retained upstream `show_result.py` uses Python `eval()` while reading its saved-result files. Only run this verification with the trusted data bundled from the original DSBench repository; do not point it at unknown or externally supplied files. The upstream source is preserved rather than modified as part of the evaluation reproduction.

## Scope

This repository has two distinct evaluation tracks: recomputing the original DSBench **saved data-modeling summary**, and testing our own cleaning/checking techniques on **synthetic data**. Results from one track are not directly comparable to the other. Future work could connect the modular cleaning pipeline to actual DSBench data-analysis tasks and evaluate it using the original benchmark's scoring procedure.

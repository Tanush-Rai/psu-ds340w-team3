# Data Cleaning and Result Verification for Tabular Analysis

A research project exploring how basic data cleaning, independent result checks, and one-step repair affect the reliability of tabular calculations.

**Team:** Tanush Rai, Jackson Shinsky, Miftaj Chowdhury  
**Course:** DS 340W, Penn State University

## Overview

Data-analysis code can run without errors and still produce the wrong answer. Inconsistent category labels, formatted numeric fields, and incorrect filtering can all affect results. We tested a modular workflow that separates data preparation, analysis, verification, and repair to see which steps help under controlled conditions.

The work was motivated by [DSBench](https://arxiv.org/abs/2409.07703), a benchmark of data science agents. **Our experiments are not DSBench agent evaluations:** they use a deterministic Python analyst and synthetic tabular data with intentionally introduced formatting issues. The original DSBench saved-result evaluation is retained separately for reference.

## Approach

The pipeline has four main components:

1. **Cleaning:** Optionally trim surrounding whitespace from category labels and remove currency symbols and thousands separators from numeric values.
2. **Analysis:** Filter rows by region and calculate totals, means, or counts.
3. **Independent checking:** Recalculate using separate parsing and `Decimal` arithmetic. Disagreements are flagged rather than silently accepted.
4. **Repair:** If enabled, clean the input and retry once. Accept the repaired answer only when it agrees with the independent check.

We evaluated eight combinations: baseline, whitespace cleaning, numeric cleaning, both cleaning rules, checking only, cleaning plus checking, checking with repair, and all three steps.

## Dataset and evaluation

The generated dataset includes **20 tasks**, each with 12 rows (240 source rows total). Five tasks are marked as development data and 15 as the test subset. Tasks cover region-level totals, averages, and counts. Each of the eight configurations was evaluated on every task, producing **160 task–configuration runs**.

### Results

The table shows accepted correct answers. The evaluation also tracks unflagged incorrect answers, flagged results, and cleaning edits.

| Configuration | Development (5) | Test (15) | Overall (20) |
| --- | ---: | ---: | ---: |
| Baseline | 0 | 1 | 1 |
| Whitespace cleaning | 2 | 7 | 9 |
| Numeric cleaning | 0 | 3 | 3 |
| Both cleaning rules | 5 | 15 | 20 |
| Independent checking only | 0 | 1 | 1 |
| Cleaning + checking | 5 | 15 | 20 |
| Checking + repair | 5 | 15 | 20 |
| Cleaning + checking + repair | 5 | 15 | 20 |

The baseline returned a correct accepted answer on **1/20 tasks (5%)**, compared with **20/20 (100%)** using both cleaning rules. Independent checking alone did not fix answers, but it flagged 19 of the 20 outputs, preventing incorrect answers from going unflagged in this particular test.

These outcomes reflect the dataset's deliberately introduced formatting issues, which the cleaning and checking functions were designed to handle. They should **not** be interpreted as an improvement to DSBench's published accuracy or as evidence of better LLM reasoning.

For complete metrics, see [full_evaluation.csv](results/full_evaluation.csv) and [all per-task predictions](results/full_task_predictions.csv).

## Getting started

**Requirements:** Python 3.11 or newer. The synthetic-data experiment uses Python's standard library only.

Clone the repository and run the evaluation from its root:

```bash
git clone https://github.com/Tanush-Rai/psu-ds340w-team3.git
cd psu-ds340w-team3
python experiments/run_pilot.py
python experiments/final_evaluation.py
```

Run the unit tests:

```bash
cd experiments
python -m unittest discover -v
```

The scripts write results to `results/`. The test suite checks the task split, consistency between the cleaned analysis and independent calculation, checker independence from the reference answer, and the repair behavior. GitHub Actions also runs the checks on relevant repository updates.

## Repository structure

| Path | Contents |
| --- | --- |
| [`experiments/run_pilot.py`](experiments/run_pilot.py) | Task generator, cleaning rules, analyst, checker, repair logic, and pilot evaluation |
| [`experiments/final_evaluation.py`](experiments/final_evaluation.py) | Full evaluation and dataset/results exports |
| [`experiments/test_pilot.py`](experiments/test_pilot.py) | Unit tests |
| [`results/synthetic_rows_240.csv`](results/synthetic_rows_240.csv) | Generated dataset, task metadata, and reference answers |
| [`results/full_evaluation.csv`](results/full_evaluation.csv) | Development, test, and overall comparison |
| [`results/full_task_predictions.csv`](results/full_task_predictions.csv) | Predictions, flags, and correctness for all 160 runs |
| [`team3_work/`](team3_work/) | Verification of the authors' saved DSBench modeling-result summary |
| [`show_result.py`](show_result.py) | Original DSBench evaluation-summary script |

## Connection to DSBench

The repository also includes an unchanged version of DSBench's `show_result.py` and the authors' saved data-modeling outputs. The verification script in [`team3_work/verify_official_demo.py`](team3_work/verify_official_demo.py) reproduces summary metrics from **those saved outputs**; it does not execute a new LLM experiment. Details are in [`team3_work/README.md`](team3_work/README.md).

**Parent paper:** Jing et al., *DSBench: How Far Are Data Science Agents from Becoming Data Science Experts?*, ICLR 2025. [Paper](https://arxiv.org/abs/2409.07703) · [Original repository](https://github.com/LiqiangJing/DSBench)

## Limitations and next steps

- The current data is synthetic, with a limited set of known formatting problems.
- The analyst follows fixed Python rules rather than generating and executing code with an LLM.
- The independent checker handles the same error types introduced by the generator.
- A further evaluation would need real DSBench data-analysis tasks, a fixed agent configuration, comparable metrics, and a separate analysis of false corrections, cost, and failure cases.

The present work establishes a reproducible comparison of several data-cleaning and verification designs under controlled conditions, not a production-ready data-quality system.

## Attribution

The retained DSBench evaluation script and saved outputs originate from the [DSBench research repository](https://github.com/LiqiangJing/DSBench). The synthetic analysis pipeline and associated evaluation files are the Team 3 course-project extension.

---
name: experiment
description: Plan and execute university experiment assignments end-to-end. Use when Codex needs to turn a coursework task into datasets, preprocessing, algorithm code, controlled comparisons, metrics, visualizations, and report-ready artifacts. Especially useful for clustering, image segmentation, noisy-data analysis, ablations, multi-k selection, and experiment reports that require both code and documentation.
---

# Experiment

Read [references/experiment-workflow.md](references/experiment-workflow.md) first.

Read [references/assignment-patterns.md](references/assignment-patterns.md) when the task matches a known coursework pattern.

Read [references/final-deliverables-checklist.md](references/final-deliverables-checklist.md) before declaring the experiment complete.

## Companion Skills

Use these skills together with this one when relevant:

- Use `$decode` before editing or generating encoding-sensitive scripts, reports, or files with Chinese paths.
- Use `$codestyle` when rewriting algorithm files that should match the user's compact C, C++, or lab-style coding habits.
- Use `$report` when the assignment also requires a Chinese experiment report.
- Use `$doc` when the final output is a real `.docx` file and layout matters.

## Core Workflow

1. Read the assignment and extract the hard constraints.
2. Classify the task type before writing code.
3. Inspect the existing workspace for code, data, figures, and prior reports.
4. Keep old baselines intact when the assignment asks for comparison or ablation.
5. Build one controlled experiment plan around data, preprocessing, random seed, algorithm, metrics, and outputs.
6. Implement or adapt the algorithm only after the data path and evaluation path are clear.
7. Save quantitative results and visual artifacts together.
8. Write conclusions from actual outputs only.

## What To Extract From The Assignment

Always identify these items first:

- target algorithm or baseline algorithm
- dataset or image source
- sample count, class count, or noise setting
- whether `k` is fixed or unknown
- whether true labels exist
- required metrics
- required visualizations
- whether a report or Word document is required

If one of these items is missing, infer only when the risk is low. Otherwise surface the gap clearly.

## Control Rules

- Keep the same data split, preprocessing, `k`, and random seed across compared algorithms unless the assignment explicitly says otherwise.
- When doing noise or ablation experiments, change only the intended factor.
- If the task requires comparison, collect both quantitative metrics and visual evidence.
- Do not replace a baseline implementation in place unless the user explicitly asks for that.
- Save important intermediate artifacts such as sampled data, noisy data, metric tables, confusion matrices, and figure outputs.

## Evaluation Rules

- If true labels exist, include supervised metrics such as accuracy, mapped confusion matrix, ARI, NMI, or FMI when appropriate.
- If true labels do not exist, rely on unsupervised metrics such as SSE, silhouette, CH, DB, and visual separation.
- If the task is image segmentation, include overlap-style metrics such as Accuracy, IoU, and Dice when a ground truth mask exists.
- If `k` is unknown, compare several `k` values and judge them with both metrics and plots rather than one number alone.

## Visualization Rules

- Prefer at least one static result figure plus one process figure when the assignment emphasizes iteration or convergence.
- For clustering data, common outputs are 2D PCA views, 3D PCA views, convergence curves, and confusion matrix plots.
- For image experiments, common outputs are original image, noisy image, ground truth, method outputs, and comparison panels.
- Use the same color logic and labeling across compared methods.

## Reporting Rules

- Keep all claims tied to real outputs, tables, or images.
- Do not fabricate results, screenshots, or metric values.
- Do not fill the report with process narration that does not help explain the final experiment.
- Explain why the observed result happened, not only what the code does.
- Keep wording direct and coursework-oriented.

## Completion Standard

An experiment task is not complete until these are ready:

- working code
- saved outputs
- metrics or tables required by the assignment
- visualizations required by the assignment
- concise result analysis
- report-ready material when requested
# Experiment Workflow

## Stage 1: Read The Task

Parse the assignment into concrete deliverables:

1. algorithm requirement
2. data or image requirement
3. comparison requirement
4. metric requirement
5. figure requirement
6. report requirement

Convert vague wording into an explicit checklist before coding.

## Stage 2: Map Existing Assets

Inspect the workspace for:

- existing algorithm files
- baseline implementations
- sampled or cleaned datasets
- generated figures
- prior reports
- output folders

Prefer reusing verified assets over rebuilding everything from scratch.

## Stage 3: Choose The Experiment Shape

Common shapes:

- fixed-`k` clustering with labeled data
- unknown-`k` clustering with multi-`k` comparison
- noisy-data comparison between two algorithms
- synthetic image segmentation
- real image segmentation with ground truth

Pick the shape first because it determines metrics and figures.

## Stage 4: Build A Controlled Pipeline

A good experiment pipeline usually contains:

1. data loading
2. sampling or filtering
3. preprocessing or standardization
4. optional noise generation
5. algorithm execution
6. metric calculation
7. visualization output
8. result table export

Keep the pipeline reproducible:

- set a random seed
- save sampled data when useful
- save noisy data when useful
- keep naming consistent across outputs

## Stage 5: Implement And Compare

When a baseline is required:

- run the baseline and target algorithm on the same data setting
- store each method's outputs separately
- compare them using the same metric set
- explain differences with evidence from both metrics and figures

When the target algorithm is iterative:

- keep iteration history if the assignment values process visualization
- save convergence information such as center shift, cost, SSE, or changed labels

## Stage 6: Organize Results

Recommended result bundle:

- one table for experiment setting
- one table for key metrics
- one or more core figures
- optional confusion matrix or representative-sample table
- short written analysis for each figure or table

## Stage 7: Report Handoff

Before writing the report, prepare:

- final code paths
- final image paths
- final metric values
- final mapping or confusion tables when labels exist
- final interpretation of the main result

The report should be a synthesis of saved artifacts, not a reconstruction from memory.
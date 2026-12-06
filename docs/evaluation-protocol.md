# Evaluation protocol (draft)

Define the question before measuring. Separate deterministic software acceptance from empirical evaluation of an AI-assisted method.

## Software acceptance

Use identical synthetic inputs and an explicit behavioral contract for baseline and improved implementations. Run a shared contract suite. Report failed as well as passed scenarios and preserve expected versus actual outcomes. Intended behavior changes must be identified separately from behavior-preserving refactoring.

## Method comparison (future)

For a controlled comparison, hold starting snapshot, task, acceptance criteria, allowed tools and resources constant where practical. Record model/configuration, context, attempts, human decisions and relevant costs. Compare quality and completion first, then resource use. Use repeated representative trials before generalizing; report confounders and uncertainty.

## Evidence record

Record the evaluated snapshot, environment, command, input fixture, expected output, observed output, result, reviewer and limitations. Source size and file counts are descriptive, not substitutes for correctness or runtime measurements. Any timing comparison requires a separate reproducible benchmark.

No AI-method comparison results are reported. The lab’s software contract results are recorded separately.

# Coffee Exploration Final Project Test Plan

## Application and objectives

The existing Python and Pandas report loads coffee export, import, and production CSVs. Tests check whether the report correctly summarizes fields, years, and data quality, and whether an unusual input produces a clear result.

## Scope

Test the command-line report in `coffee_exploration.py`, including CSV loading, row and column counts, year detection, averages, missing values, and duplicate rows. The notebook and the accuracy of the historical source data are outside this test scope.

## Environment and approach

- Python 3.12.16, Pandas 2.2.3, and Matplotlib 3.10.8 for the recorded runs.
- Read one source file manually and log line-referenced findings. Run Ruff for automated static analysis.
- Use equivalence partitioning and boundary value analysis against small, synthetic CSVs. Run the CLI in a temporary directory so the repository datasets are preserved.
- Use pytest and branch coverage to exercise statements, decisions, and applicable loops in the report.
- Record reproducible defects with expected and actual outcomes, severity, priority, a correction, and a retest.
- Record three focused AI prompts with context, use, and human verification.

## Risks

- Real data makes it hard to calculate expected results by hand. Keep fixtures small.
- Pandas output formatting can change across versions. Record the versions and match relevant output rather than entire tables.
- A passing report can still display misleading output. Assert user-facing values in addition to the process exit code.
- Changes by both contributors can affect the baseline. Record the tested revision and rerun the tests after merging.

## Entry and exit criteria

Start feature testing when the dependencies are installed, the application runs on the supplied datasets, and the group agrees on expected fixture results. Finish when the manual and automated static checks, six documented black-box cases, four or more white-box tests, statement and branch results, and two defect reports are present. Critical or high-severity issues need resolution before sign-off. Record any remaining lower-severity issues and coverage gaps in the final assessment.

## Deliverables

Test plan, static review and tool output, black-box designs and results, white-box tests and coverage, defect reports and retests, three AI-use records, presentation slides, and a partner contribution summary with commit and PR links.

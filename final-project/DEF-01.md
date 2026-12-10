# DEF-01 — Missing-value percentages show NaN for a header-only CSV

| Field | Details |
| --- | --- |
| Related test and review | BB-04 and the missing-value calculation in the manual review |
| Environment | Linux, Python 3.12.16, Pandas 2.2.3 |
| Severity | Medium. The report completes but gives unclear data quality output. |
| Priority | Medium. Handle this before the final demonstration. |
| Status | Fixed and retested. BB-04 passed and the complete suite passed 6/6. |

## Reproduce

1. Save the baseline script and run the baseline command in [Black-Box Test Design and Results](black-box.md).
2. Read the failure output for BB-04, which runs the report with only a `Country,1990` header in each CSV.

**Expected** — The report shows zero data rows and explains that there are no rows available for the percentage calculation.

**Actual** — The report exits successfully but prints `NaN` for both columns under Missing Value Percentage.

## Correction and retest

The corrected script prints `No rows available.` when the dataset has zero rows. It uses the existing percentage formula for datasets with rows. The [baseline output](black-box-baseline.txt) shows the original failure and the [retest output](black-box-retest.txt) shows the passing regression check.

# Black-Box Test Design and Results

Run `python final-project/run_black_box.py` from the repository root in the project environment. The runner invokes the existing script and observes its exit status and printed report. For each case it supplies the same small fixture under the three expected dataset filenames in a temporary directory. The runner checks for all three report section labels and the completion message, plus the case-specific values below.

**Equivalence partitions.** Complete numeric data, data with a missing value, and data with a repeated row.

**Boundaries.** Zero and one data rows, and three versus four digits in a candidate year header. BB-06 records the current formatting rule, which accepts four digits without interpreting a historical range.

| ID | Technique | Input | Expected | Baseline actual and status | Retest actual and status |
| --- | --- | --- | --- | --- | --- |
| BB-01 | Equivalence partitioning | Two rows with values 10 and 30 | Average 20.0 | 20.0, pass | 20.0, pass |
| BB-02 | Equivalence partitioning | One value of 10 and one blank value | One missing value and 50.0% missing in the year column | 1 and 50.0%, pass | 1 and 50.0%, pass |
| BB-03 | Equivalence partitioning | Two identical country/value rows | One duplicate | 1, pass | 1, pass |
| BB-04 | Boundary value analysis | Header-only CSV with two fields | 0 rows, 2 columns, and a clear missing-percentage message | 0 rows and 2 columns, but both percentages were `NaN`, fail | 0 rows, 2 columns, and `No rows available.`, pass |
| BB-05 | Boundary value analysis | Exactly one row with a value of 10 | Average 10.0 and no duplicates | 10.0 and 0, pass | 10.0 and 0, pass |
| BB-06 | Boundary value analysis | Headers `999` and `1000` | Display year range `1000 to 1000` | `1000 to 1000`, pass | `1000 to 1000`, pass |

[Baseline output](black-box-baseline.txt) · [Retest output](black-box-retest.txt)

To reproduce the baseline from this branch:

```sh
git show 3a75c8ea6053df4e3d226b7ae83061720cd0ec31:coffee_exploration.py > /tmp/coffee-baseline.py
python final-project/run_black_box.py --script /tmp/coffee-baseline.py
```

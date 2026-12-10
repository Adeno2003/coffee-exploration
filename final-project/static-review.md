# Manual Static Review

File reviewed: `coffee_exploration.py` at baseline `3a75c8ea6053df4e3d226b7ae83061720cd0ec31`. Line numbers refer to that revision.

| Location | Finding | Recommended correction | Status |
| --- | --- | --- | --- |
| Line 3 | The report imports Matplotlib without using it, so starting the report still requires the plotting package. | Verify with Ruff and remove the unused import if there is no dependency on it. | Open for automated static review |
| Lines 12–14 | Relative CSV paths are resolved from the caller's working directory. | Confirm the behavior from another directory. If invocation from another directory is supported, resolve the files relative to the script or a specified input directory. | Candidate partner investigation |
| Lines 76–85 | The year detector accepts any four-digit header, including `1000`. This matches its structural rule. | Confirm whether the project needs a historical year range before narrowing the accepted headers. | Existing behavior recorded in BB-06 |
| Lines 146–148 | A header-only dataset produces a zero denominator in the missing percentage calculation. | Explain that there are no rows instead of displaying an undefined percentage. | Confirmed by BB-04 and fixed in DEF-01 |

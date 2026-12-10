"""Run the existing coffee report with isolated CSV fixtures."""

import argparse
import re
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory


DATASET_NAMES = ("Coffee_export-1.csv", "Coffee_import-1.csv", "Coffee_production-1.csv")
REPORT_SECTIONS = (
    "===== Coffee Export",
    "===== Coffee Import",
    "===== Coffee Production",
)
CASES = (
    ("BB-01", "Country,1990\nA,10\nB,30\n", (
        r"Average Values:\s+1990\s+20\.0\b",
    )),
    ("BB-02", "Country,1990\nA,10\nB,\n", (
        r"Total Missing Values:\s+1\b",
        r"Missing Value Percentage:\s+Country\s+0\.0\s+1990\s+50\.0\b",
    )),
    ("BB-03", "Country,1990\nA,10\nA,10\n", (
        r"Duplicate Rows:\s+1\b",
    )),
    ("BB-04", "Country,1990\n", (
        r"Rows and Columns:\s+\(0, 2\)",
        r"Missing Value Percentage:\s+No rows available\.",
    )),
    ("BB-05", "Country,1990\nA,10\n", (
        r"Average Values:\s+1990\s+10\.0\b",
        r"Duplicate Rows:\s+0\b",
    )),
    ("BB-06", "Country,999,1000\nA,10,20\n", (
        r"Years in column names:\s+1000 to 1000\b",
    )),
)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--script", type=Path,
        default=Path(__file__).resolve().parents[1] / "coffee_exploration.py",
        help="Report script to test, such as a saved baseline revision.",
    )
    args = parser.parse_args()

    failed = 0
    for case_id, csv_text, patterns in CASES:
        with TemporaryDirectory() as directory:
            for name in DATASET_NAMES:
                (Path(directory) / name).write_text(csv_text, encoding="utf-8")
            result = subprocess.run(
                [sys.executable, str(args.script.resolve())],
                cwd=directory, capture_output=True, text=True, check=False,
            )

        missing = [pattern for pattern in patterns if not re.search(pattern, result.stdout)]
        incomplete = (
            "Coffee Exploration Analysis Complete!" not in result.stdout
            or any(section not in result.stdout for section in REPORT_SECTIONS)
        )
        if result.returncode or missing or incomplete:
            failed += 1
            print(f"{case_id} FAIL (report exit {result.returncode})")
            for pattern in missing:
                print(f"  Missing output matching: {pattern}")
            if incomplete:
                print("  Report did not complete all three dataset sections.")
            if result.stderr:
                print(result.stderr.rstrip())
            if case_id == "BB-04":
                percentage_output = result.stdout.partition("Missing Value Percentage:")[2]
                print(percentage_output.split("\n\n", 1)[0].strip())
        else:
            print(f"{case_id} PASS")

    print(f"{len(CASES) - failed}/{len(CASES)} passed")
    return int(failed > 0)


if __name__ == "__main__":
    raise SystemExit(main())

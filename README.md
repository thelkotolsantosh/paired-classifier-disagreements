# Paired classifier disagreements

Compare a candidate classifier against a baseline using the same labeled cases. See which cases improved or regressed even when accuracy stays flat.

## Quick start

Download the source and run these commands from its root with Python 3.9 or later. All dependencies are included with Python.

    python compare.py examples/cases.csv
    python -m unittest discover -s tests -v

## Input and interpretation

Supply UTF-8 CSV with the exact header shown in examples/cases.csv. Each row needs a unique case ID, one slice, one truth label and predictions from both models. Labels match exactly, including case and whitespace. Align predictions to the same case before exporting.

The example produces one fixed email case and one regressed chat case. Both classifiers get two of four cases right. The JSON gives counts overall and by slice, plus the IDs of fixes and regressions. Missing count keys mean zero. Both-wrong includes cases where two incorrect predictions differ. Redirect stdout to retain a report. Invalid inputs return exit code 2.

The reviewer runs offline and keeps case identifiers in memory. Confirm that your evaluation set represents the intended population before using a result to approve deployment. See [FAQ](faq.md).

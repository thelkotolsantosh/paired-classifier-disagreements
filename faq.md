# FAQ

## 1. What is this tool?

A command-line reviewer for two classifiers evaluated on the same labeled cases.

## 2. Why compare individual cases?

Equal aggregate accuracies can conceal fixes offset by new mistakes.

## 3. When should I use it?

Use it before switching from a baseline classifier to a candidate.

## 4. Which changes are flagged?

The report lists cases fixed by the candidate and cases where it regressed.

## 5. Which language runs the reviewer?

Python implements both the parser and the reporting logic.

## 6. What dependencies are required?

CSV, JSON and argument parsing come from the Python standard library.

## 7. Which runtime do I need?

Use Python 3.9 or newer with read access to the evaluation file.

## 8. How do I install it?

Download the repository and open a terminal in its root.

## 9. How do I choose the slices?

Populate the slice column with one evaluation group per case.

## 10. How do I run the example?

Run python compare.py examples/cases.csv from the repository root.

## 11. Where are the components?

compare.py contains the CLI and comparison function. The examples and tests directories contain fixtures and checks.

## 12. How are outcomes classified?

Compare each prediction with the same truth label and tally the four possible correctness combinations.

## 13. What does one input row represent?

One unique case with its slice, gold label and two predicted labels.

## 14. What does the JSON contain?

Overall counts, counts by slice and case IDs for changed correctness.

## 15. How can I compare product categories?

Use each product category as a slice and retain the original case identifiers.

## 16. What happens with malformed input?

The CLI exits with code 2 and sends a diagnostic to standard error.

## 17. Why were two identical-looking labels treated differently?

Comparison is case-sensitive. Inspect capitalization and leading or trailing spaces.

## 18. How do I investigate duplicate IDs?

Check the join used to combine predictions and confirm each case appears once.

## 19. How do I run tests?

Run python -m unittest discover -s tests -v.

## 20. How do I contribute a parser change?

Add a small CSV regression test and describe the input contract change in your pull request.

## 21. Does it detect every prediction change?

Two different incorrect predictions both count as both_wrong and do not appear in the changed list.

## 22. Can I use it in a release pipeline?

Archive versioned inputs and parse the counts using thresholds appropriate to the application.

## 23. What could be added later?

Paired confidence intervals could quantify uncertainty around the accuracy difference.

## 24. Which data should I protect?

Case IDs and slice labels appear in output. Use pseudonyms before sharing reports.

## 25. Where is the input contract documented?

The repository README explains the schema and includes the sample command.

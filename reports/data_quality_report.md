# Data Quality Report

Fill this after running the project.

## Dataset source and provenance
- Dataset name:
- Exact source URL:
- Download date:
- License / usage terms:
- Original row count:

## Automated checks
Copy the values from `data/processed/data_quality_summary.csv`.

| Check | Result |
|---|---|
| Rows read | To be filled |
| Exact duplicates removed | To be filled |
| Rows flagged/rejected | To be filled |
| Valid rows output | To be filled |
| Missing tenure values | To be filled |
| Salary values above 99th percentile (review flag) | To be filled |

## Required review
- Investigate missing tenure instead of guessing values.
- Review high salary values as potential outliers; do not automatically delete legitimate salaries.
- Check departments with only one employee. Their percentage can be 0% or 100%, so interpret cautiously.
- Document every exclusion and transformation.

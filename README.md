# CSV Health Check

> Self-made demo/sample project by Mohammed Abdelsalam. It contains only synthetic sample data — no private data, client data, or secrets.

A dependency-free Python CLI that profiles a CSV before analysis or import: row count, duplicate rows, missing values, unique counts, inferred types, numeric min/max/mean, IQR outliers, and most common values. Output is a readable Markdown report.

## Usage

```bash
python3 health_check.py sample.csv --output health-report.md
python3 -m pytest -q
```

## Acceptance example

For the included sample, the report should show:

- 6 rows
- 1 duplicate row
- `stock` has 1 missing value
- `price` and `stock` are inferred as numbers
- `active` is inferred as boolean
- The unusually high machine price is flagged for review as an outlier when enough numeric values are present

## Notes

Outliers are review flags, not automatic errors. The tool never modifies the input CSV.

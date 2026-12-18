#!/usr/bin/env python3
"""Profile a CSV file and generate a Markdown health report."""
import argparse, csv, statistics
from collections import Counter
from pathlib import Path

def infer_type(values):
    present = [v for v in values if v != ""]
    if not present:
        return "empty"
    def is_number(v):
        try: float(v); return True
        except ValueError: return False
    if all(is_number(v) for v in present): return "number"
    if all(v.lower() in {"true", "false", "yes", "no"} for v in present): return "boolean"
    return "text"

def profile(rows, fields):
    result = {"rows": len(rows), "columns": {}}
    row_keys = [tuple(row.get(f, "") for f in fields) for row in rows]
    result["duplicate_rows"] = len(row_keys) - len(set(row_keys))
    for field in fields:
        values = [(row.get(field) or "").strip() for row in rows]
        kind = infer_type(values)
        info = {"type": kind, "missing": sum(v == "" for v in values),
                "unique": len(set(values)), "top_values": Counter(values).most_common(3)}
        if kind == "number":
            numbers = [float(v) for v in values if v != ""]
            info.update(min=min(numbers), max=max(numbers), mean=round(statistics.mean(numbers), 4))
            if len(numbers) >= 4:
                q1, _, q3 = statistics.quantiles(numbers, n=4, method="inclusive")
                iqr = q3 - q1
                info["outliers"] = [n for n in numbers if n < q1 - 1.5 * iqr or n > q3 + 1.5 * iqr]
            else:
                info["outliers"] = []
        result["columns"][field] = info
    return result

def markdown(report):
    lines = ["# CSV Health Report", "", f"- Rows: {report['rows']}",
             f"- Duplicate rows: {report['duplicate_rows']}", "",
             "| Column | Type | Missing | Unique | Min | Max | Mean | Outliers |",
             "|---|---|---:|---:|---:|---:|---:|---|"]
    for name, info in report["columns"].items():
        lines.append(f"| {name} | {info['type']} | {info['missing']} | {info['unique']} | "
                     f"{info.get('min','')} | {info.get('max','')} | {info.get('mean','')} | "
                     f"{', '.join(map(str, info.get('outliers', [])))} |")
    lines += ["", "## Most common values", ""]
    for name, info in report["columns"].items():
        top = ", ".join(f"{value!r}: {count}" for value, count in info["top_values"])
        lines.append(f"- **{name}**: {top}")
    return "\n".join(lines) + "\n"

def main():
    parser = argparse.ArgumentParser(description="Generate a CSV health report")
    parser.add_argument("input")
    parser.add_argument("--output", default="health-report.md")
    args = parser.parse_args()
    with open(args.input, newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        rows = list(reader); fields = reader.fieldnames or []
    report = profile(rows, fields)
    Path(args.output).write_text(markdown(report), encoding="utf-8")
    print(f"Wrote {args.output}: {report['rows']} rows, {report['duplicate_rows']} duplicate rows")

if __name__ == "__main__":
    main()

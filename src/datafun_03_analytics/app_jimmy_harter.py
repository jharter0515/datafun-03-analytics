"""
app_jimmy_harter.py - Simple CSV ETL pipeline.

Extract: read raw CSV data
Transform: calculate average salary by department
Load: write processed results to data/processed
"""

import csv
from pathlib import Path
from collections import defaultdict


def extract_csv(*, input_path: Path) -> list[dict]:
    """Extract data from a CSV file into memory."""
    rows: list[dict] = []

    with input_path.open(mode="r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            rows.append(row)

    return rows


def transform_average_salary_by_department(
    *, rows: list[dict]
) -> dict[str, float]:
    """Transform data to compute average salary by department."""

    totals: dict[str, int] = defaultdict(int)
    counts: dict[str, int] = defaultdict(int)

    for row in rows:
        department = row["department"]
        salary = int(row["salary"])

        totals[department] += salary
        counts[department] += 1

    averages: dict[str, float] = {}
    for department in totals:
        averages[department] = totals[department] / counts[department]

    return averages


def load_averages_to_csv(
    *, averages: dict[str, float], output_path: Path
) -> None:
    """Load processed data to a CSV file."""

    output_path.parent.mkdir(parents=True, exist_ok=True)

    with output_path.open(mode="w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["department", "average_salary"])
        for department, avg_salary in averages.items():
            writer.writerow([department, round(avg_salary, 2)])


def run_pipeline() -> None:
    """Run the CSV ETL pipeline."""

    # Use current working directory (repo root)
    base_dir = Path.cwd()

    input_path = base_dir / "data" / "raw" / "sample_data.csv"
    output_path = (
        base_dir / "data" / "processed" / "average_salary_by_department.csv"
    )

    rows = extract_csv(input_path=input_path)
  


    averages = transform_average_salary_by_department(rows=rows)
    load_averages_to_csv(averages=averages, output_path=output_path)

    print("Pipeline completed successfully.")
    print(f"Output written to: {output_path}")


if __name__ == "__main__":
    run_pipeline()

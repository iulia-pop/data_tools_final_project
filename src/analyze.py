from pathlib import Path
from datetime import datetime
import pandas as pd

PROCESSED_DIR = Path("data/processed")
REPORTS_DIR = Path("reports")

REPORTS_DIR.mkdir(parents=True, exist_ok=True)



# load the clean dataset
def load_data():
    path = PROCESSED_DIR / "cleaned_data.csv"
    df = pd.read_csv(path, parse_dates=["date"])
    print(f"Loaded cleaned dataset: {df.shape}")
    return df

def generate_summary(df):
    summary = {}

    summary["total_records"] = len(df)
    summary["unique_categories"] = df["category"].nunique()

    # Records per year
    df["year"] = df["date"].dt.year
    summary["records_per_year"] = df["year"].value_counts().sort_index()

    # Records per category
    summary["records_per_category"] = df["category"].value_counts()

    # Value statistics
    summary["value_stats"] = df["value"].describe()

    # Missing values
    summary["missing_values"] = df.isna().sum()

    # average value per year
    summary["avg_value_per_year"] = df.groupby("year")["value"].mean()

    # top categories by number of values
    summary["top_categories"] = df["category"].value_counts().head(3)

    return summary


def save_report(summary):
    report_path = REPORTS_DIR / "summary_report.md"

    with open(report_path, "w") as f:
        f.write("# Data Summary Report\n\n")

        f.write(f"Report generated on: {datetime.now()}\n\n")

        f.write("## Overview\n")
        f.write(f"- Total records: {summary['total_records']}\n")
        f.write(f"- Unique categories: {summary['unique_categories']}\n\n")

        f.write("## Records per Year\n")
        f.write(summary["records_per_year"].to_markdown())
        f.write("\n\n")

        f.write("## Records per Category\n")
        f.write(summary["records_per_category"].to_markdown())
        f.write("\n\n")

        f.write("## Value Statistics\n")
        f.write(summary["value_stats"].to_markdown())
        f.write("\n\n")

        f.write("## Missing Values per Column\n")
        f.write(summary["missing_values"].to_markdown())
        f.write("\n\n")

        f.write("## Average Value per Year\n")
        f.write(summary["avg_value_per_year"].to_markdown())
        f.write("\n\n")

        f.write("## Top 3 Categories\n")
        f.write(summary["top_categories"].to_markdown())
        f.write("\n\n")

    print(f"Report saved to {report_path}")


def main():
    print(" ------------ Analysis pipeline start ----------------")

    df = load_data()
    summary = generate_summary(df)
    save_report(summary)

    print("-------------- Analysis pipeline finished ---------------- ")


if __name__ == "__main__":
    main()
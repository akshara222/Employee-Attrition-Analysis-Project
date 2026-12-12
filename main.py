from pathlib import Path
from src.data_cleaning import clean_employee_data
from src.attrition_analysis import create_analysis_outputs

BASE = Path(__file__).resolve().parent
INPUT = BASE / "data" / "raw" / "employee_attrition.csv"
OUTPUT = BASE / "data" / "processed"

def main():
    if not INPUT.exists():
        raise FileNotFoundError(
            f"Dataset not found: {INPUT}\n"
            "Download the IBM HR attrition CSV and save it as "
            "data/raw/employee_attrition.csv"
        )
    OUTPUT.mkdir(parents=True, exist_ok=True)
    cleaned, quality = clean_employee_data(INPUT)
    cleaned.to_csv(OUTPUT / "employee_attrition_cleaned.csv", index=False)
    quality.to_csv(OUTPUT / "data_quality_summary.csv", index=False)
    kpis = create_analysis_outputs(cleaned, OUTPUT)
    print("Cleaned data saved.")
    print("Data quality summary saved.")
    print("\nHR ATTRITION KPIs")
    print(kpis.to_string(index=False))

if __name__ == "__main__":
    main()

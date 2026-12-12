from pathlib import Path
import pandas as pd

def _group_attrition(df, column):
    result = (df.groupby(column, observed=False)
        .agg(total_employees=("employee_id", "nunique"),
             employees_left=("attrition_flag", "sum"))
        .reset_index())
    result["attrition_rate_pct"] = (
        result["employees_left"] / result["total_employees"].replace(0, pd.NA) * 100
    ).round(2)
    return result

def create_analysis_outputs(df: pd.DataFrame, output_dir: Path):
    total = df["employee_id"].nunique()
    left = int(df.loc[df["attrition"] == "Yes", "employee_id"].nunique())
    active = total - left
    rate = (left / total * 100) if total else 0
    avg_income = df["monthly_income"].mean()

    kpis = pd.DataFrame([
        {"kpi": "Total Employees", "value": total},
        {"kpi": "Employees Who Left", "value": left},
        {"kpi": "Active Employees", "value": active},
        {"kpi": "Attrition Rate (%)", "value": round(rate, 2)},
        {"kpi": "Average Monthly Income", "value": round(float(avg_income), 2)},
    ])
    kpis.to_csv(output_dir / "kpi_summary.csv", index=False)

    for col, filename in [
        ("department", "attrition_by_department.csv"),
        ("tenure_group", "attrition_by_tenure.csv"),
        ("salary_band", "attrition_by_salary_band.csv"),
        ("gender", "attrition_by_gender.csv"),
    ]:
        _group_attrition(df, col).to_csv(output_dir / filename, index=False)
    return kpis

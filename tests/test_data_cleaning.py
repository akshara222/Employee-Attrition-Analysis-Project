import pandas as pd
from src.data_cleaning import clean_employee_data

def test_clean_employee_data_maps_ibm_columns_and_flags_bad_rows(tmp_path):
    source = pd.DataFrame([
        [1, "Sales", "Female", "Yes", 2, 3000],
        [2, "Research & Development", "Male", "No", 5, 7000],
        [3, "Sales", "Female", "Maybe", 1, 2500],
        [4, "HR", "Male", "No", None, 4000],
    ], columns=[
        "EmployeeNumber", "Department", "Gender", "Attrition",
        "YearsAtCompany", "MonthlyIncome"
    ])
    path = tmp_path / "employees.csv"
    source.to_csv(path, index=False)

    clean, quality = clean_employee_data(path)

    assert len(clean) == 2
    assert set(clean["attrition"]) == {"Yes", "No"}
    metrics = dict(zip(quality["metric"], quality["value"]))
    assert metrics["rows_flagged_or_rejected"] == 2

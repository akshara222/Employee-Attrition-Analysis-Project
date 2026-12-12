from pathlib import Path
import pandas as pd

# Supports both the original IBM HR dataset headers and normalized headers.
ALIASES = {
    "employee_id": ["employee_id", "employeenumber", "employee_number"],
    "department": ["department"],
    "gender": ["gender"],
    "attrition": ["attrition"],
    "years_at_company": ["years_at_company", "yearsatcompany", "years at company"],
    "monthly_income": ["monthly_income", "monthlyincome", "monthly income"],
}

REQUIRED = list(ALIASES.keys())

def _normalize_column(name):
    return str(name).strip().lower().replace(" ", "_").replace("-", "_")

def _rename_to_canonical(df):
    normalized = {_normalize_column(c): c for c in df.columns}
    rename = {}
    for canonical, options in ALIASES.items():
        found = next((normalized[o] for o in options if o in normalized), None)
        if found is not None:
            rename[found] = canonical
    return df.rename(columns=rename)

def clean_employee_data(file_path):
    df = pd.read_csv(file_path)
    df = _rename_to_canonical(df)

    missing = [c for c in REQUIRED if c not in df.columns]
    if missing:
        raise ValueError(
            "Dataset is missing required columns: " + ", ".join(missing) +
            ". Check that you are using the IBM HR Attrition dataset."
        )

    rows_read = len(df)
    df = df.drop_duplicates().copy()
    duplicates_removed = rows_read - len(df)

    for col in ["department", "gender", "attrition"]:
        df[col] = df[col].astype("string").str.strip()

    df["employee_id"] = pd.to_numeric(df["employee_id"], errors="coerce")
    df["years_at_company"] = pd.to_numeric(df["years_at_company"], errors="coerce")
    df["monthly_income"] = pd.to_numeric(df["monthly_income"], errors="coerce")

    df["attrition"] = df["attrition"].str.title()
    valid_attrition = df["attrition"].isin(["Yes", "No"])
    missing_required = df[REQUIRED].isna().any(axis=1)
    invalid_tenure = df["years_at_company"].lt(0)
    invalid_income = df["monthly_income"].lt(0)
    invalid_mask = missing_required | ~valid_attrition | invalid_tenure | invalid_income

    rejected = int(invalid_mask.sum())
    clean = df.loc[~invalid_mask].copy()
    clean["attrition_flag"] = clean["attrition"].eq("Yes").astype(int)

    # Salary bands are descriptive groupings; change cut points only with documentation.
    clean["salary_band"] = pd.cut(
        clean["monthly_income"],
        bins=[-0.01, 3000, 6000, 10000, float("inf")],
        labels=["Low", "Lower-Middle", "Upper-Middle", "High"]
    )
    clean["tenure_group"] = pd.cut(
        clean["years_at_company"],
        bins=[-0.01, 2, 5, 10, float("inf")],
        labels=["0-2 years", "3-5 years", "6-10 years", "11+ years"]
    )

    quality = pd.DataFrame([
        {"metric": "rows_read", "value": rows_read},
        {"metric": "exact_duplicates_removed", "value": duplicates_removed},
        {"metric": "rows_flagged_or_rejected", "value": rejected},
        {"metric": "valid_rows_output", "value": len(clean)},
        {"metric": "missing_tenure_before_filter", "value": int(df["years_at_company"].isna().sum())},
        {"metric": "salary_outliers_review", "value": int((df["monthly_income"] > df["monthly_income"].quantile(0.99)).sum()) if df["monthly_income"].notna().any() else 0},
    ])
    return clean, quality

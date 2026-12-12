
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

# Project paths
BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "data" / "processed" / "employee_attrition_cleaned.csv"
CHART_DIR = BASE_DIR / "reports" / "charts"

CHART_DIR.mkdir(parents=True, exist_ok=True)

# Load cleaned dataset
df = pd.read_csv(DATA_PATH)

print("Dataset loaded successfully!")
print("Total Employees:", len(df))

# Check required columns
required_columns = [
    "attrition",
    "department",
    "gender",
    "salary_band",
    "tenure_group",
    "attrition_flag"
]

missing = [col for col in required_columns if col not in df.columns]

if missing:
    raise ValueError(f"Missing columns: {missing}")


# Function to save charts
def save_chart(filename):
    plt.tight_layout()
    plt.savefig(CHART_DIR / filename, dpi=300, bbox_inches="tight")
    plt.close()
    print(f"Saved: {filename}")


# CHART 1: Employee Attrition Distribution
attrition_counts = (
    df["attrition"]
    .value_counts()
    .reindex(["No", "Yes"], fill_value=0)
)

plt.figure(figsize=(8, 5))

plt.bar(
    attrition_counts.index,
    attrition_counts.values,
    color=["#2E86C1", "#E74C3C"]
)

plt.title("Employee Attrition Distribution")
plt.xlabel("Attrition")
plt.ylabel("Number of Employees")

for i, value in enumerate(attrition_counts.values):
    plt.text(i, value, str(value), ha="center", va="bottom")

save_chart("01_attrition_distribution.png")


# Function to calculate attrition rate by category
def calculate_attrition_rate(column):
    result = (
        df.groupby(column, observed=True)["attrition_flag"]
        .agg(["sum", "count"])
        .reset_index()
    )

    result["attrition_rate"] = (
        result["sum"] / result["count"] * 100
    )

    return result


# Function for category charts
def plot_attrition_rate(column, title, filename, order=None):
    result = calculate_attrition_rate(column)

    if order:
        result[column] = pd.Categorical(
            result[column],
            categories=order,
            ordered=True
        )
        result = result.sort_values(column)
    else:
        result = result.sort_values(
            "attrition_rate", ascending=False
        )

    plt.figure(figsize=(10, 6))

    bars = plt.bar(
        result[column].astype(str),
        result["attrition_rate"],
        color="#3498DB"
    )

    plt.title(title)
    plt.xlabel(column.replace("_", " ").title())
    plt.ylabel("Attrition Rate (%)")
    plt.xticks(rotation=20, ha="right")
    plt.ylim(0, max(10, result["attrition_rate"].max() * 1.2))

    for bar, value in zip(bars, result["attrition_rate"]):
        plt.text(
            bar.get_x() + bar.get_width() / 2,
            bar.get_height(),
            f"{value:.1f}%",
            ha="center",
            va="bottom"
        )

    save_chart(filename)


# CHART 2: Attrition by Department
plot_attrition_rate(
    "department",
    "Attrition Rate by Department",
    "02_attrition_by_department.png"
)


# CHART 3: Attrition by Gender
plot_attrition_rate(
    "gender",
    "Attrition Rate by Gender",
    "03_attrition_by_gender.png"
)


# CHART 4: Attrition by Salary Band
plot_attrition_rate(
    "salary_band",
    "Attrition Rate by Salary Band",
    "04_attrition_by_salary.png",
    ["Low", "Lower-Middle", "Upper-Middle", "High"]
)


# CHART 5: Attrition by Tenure
plot_attrition_rate(
    "tenure_group",
    "Attrition Rate by Years at Company",
    "05_attrition_by_tenure.png",
    ["0-2 years", "3-5 years", "6-10 years", "11+ years"]
)


print("\nAll 5 EDA charts generated successfully!")
print("Charts saved in:", CHART_DIR)

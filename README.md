# Employee Attrition Analysis

An HR analytics project using Python, Pandas, Oracle SQL, and Power BI to study employee attrition patterns.

## Project objective
Analyze employee information to calculate attrition rates and explore how attrition varies by department, tenure, salary band, and gender.

## Dataset
Use the IBM HR Analytics Employee Attrition & Performance dataset (commonly distributed as `WA_Fn-UseC_-HR-Employee-Attrition.csv`). Obtain it from a source whose terms permit your intended academic use and record the exact source URL, download date, and license/terms in `reports/data_quality_report.md`.

The Python script accepts the original IBM column names and maps the relevant fields to a consistent internal schema. Required fields:
- `EmployeeNumber` / `employee_id`
- `Department` / `department`
- `Gender` / `gender`
- `Attrition` / `attrition`
- `YearsAtCompany` / `years_at_company`
- `MonthlyIncome` / `monthly_income`

## Folder structure
```text
Employee-Attrition-Analysis/
├── data/
│   ├── raw/
│   └── processed/
├── notebooks/
├── src/
├── sql/
├── dashboard/
├── reports/
├── docs/
├── tests/
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Setup in VS Code
```bash
python -m venv .venv
```
Windows PowerShell:
```powershell
.venv\Scripts\Activate.ps1
```
Install:
```bash
pip install -r requirements.txt
```
Place the downloaded CSV at:
`data/raw/employee_attrition.csv`

Run:
```bash
python main.py
```
Test:
```bash
python -m pytest
```

## Outputs
The pipeline creates:
- `data/processed/employee_attrition_cleaned.csv`
- `data/processed/data_quality_summary.csv`
- `data/processed/kpi_summary.csv`
- `data/processed/attrition_by_department.csv`
- `data/processed/attrition_by_tenure.csv`
- `data/processed/attrition_by_salary_band.csv`
- `data/processed/attrition_by_gender.csv`

## KPI definitions
- Total Employees: count of unique employee IDs.
- Employees Who Left: count of employees whose attrition value is Yes.
- Attrition Rate: employees who left / total employees × 100.
- Active Employees: employees whose attrition value is No.
- Average Monthly Income: arithmetic mean of monthly income.
- Department Attrition Rate: employees who left in a department / employees in that department × 100.
- Tenure Attrition Rate: employees who left in a tenure group / employees in that tenure group × 100.

These are descriptive measures; they do not establish why an employee left.

## SQL and Power BI
Run the SQL scripts in numeric order after importing the cleaned CSV into the staging table. Follow `dashboard/powerbi_dashboard_instructions.md` to build the report.

## Validation
- Manually recalculate overall attrition rate from the Yes/No counts.
- Check department and tenure rates against Python output.
- Review missing tenure and salary outliers.
- Keep single-employee departments visible but interpret their rates cautiously.
- Use Department and Gender slicers in Power BI.
- Support at least three insights with actual charts and values.

## GitHub
```bash
git init
git add .
git commit -m "Initial employee attrition analysis project"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/Employee-Attrition-Analysis.git
git push -u origin main
```
Replace `YOUR-USERNAME`. Do not commit private employee information, credentials, or a dataset if its terms prohibit redistribution.

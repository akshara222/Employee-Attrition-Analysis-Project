# Power BI HR Attrition Dashboard

## Data
Import `data/processed/employee_attrition_cleaned.csv` using Get Data > Text/CSV, or connect to the Oracle views after loading the SQL tables.

## Suggested report layout
### Page 1 — HR Overview
- KPI cards: Total Employees, Employees Who Left, Active Employees, Attrition Rate, Average Monthly Income.
- Bar chart: Attrition rate by department.
- Column chart: Attrition rate by tenure group.
- Donut chart: Employees by attrition status.
- Slicers: Department and Gender (required by project acceptance criteria).

### Page 2 — Salary and Tenure
- Attrition rate by salary band.
- Employee count by tenure group.
- Department and Gender slicers.
- Drill-through to department details (use aggregated, non-identifying data).

## DAX measures
```dax
Total Employees = DISTINCTCOUNT(employee_attrition_cleaned[employee_id])

Employees Who Left =
CALCULATE(
    [Total Employees],
    employee_attrition_cleaned[attrition] = "Yes"
)

Active Employees =
CALCULATE(
    [Total Employees],
    employee_attrition_cleaned[attrition] = "No"
)

Attrition Rate (%) =
DIVIDE([Employees Who Left], [Total Employees], 0) * 100

Average Monthly Income =
AVERAGE(employee_attrition_cleaned[monthly_income])
```
Replace the table name if Power BI imports it differently.

## Validation
Compare overall, department, and tenure attrition rates against Python and Oracle outputs. Ensure Department and Gender slicers filter all relevant visuals. Save the report as `dashboard/employee_attrition_dashboard.pbix`.

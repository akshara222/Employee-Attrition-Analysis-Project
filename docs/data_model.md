# Data Model

## Starter model
The starter implementation uses one employee-level analytical table.

| Column | Meaning |
|---|---|
| employee_id | Unique employee identifier |
| department | Employee department |
| gender | Gender category in source |
| attrition | Yes or No |
| years_at_company | Tenure in years |
| monthly_income | Monthly income |
| salary_band | Derived salary grouping |
| tenure_group | Derived tenure grouping |

## Star-schema option
For a more advanced Power BI model:
- `FACT_EMPLOYEE`: employee key, department key, gender key, attrition flag, tenure, monthly income.
- `DIM_DEPARTMENT`: department key and department name.
- `DIM_GENDER`: gender key and gender label.
- `DIM_TENURE`: tenure group key and label.
- `DIM_SALARY_BAND`: salary band key and label.

The supplied SQL starter uses a single table for easier initial implementation. Extend it to separate dimensions if your instructor specifically expects a star schema.

-- Import data/processed/employee_attrition_cleaned.csv into
-- EMPLOYEE_ATTRITION_STAGING using Oracle SQL Developer > Import Data.
-- Map columns by name and verify numeric/date formats before loading.

MERGE INTO employee_attrition target
USING (
    SELECT employee_id, department, gender, attrition,
           years_at_company, monthly_income, salary_band, tenure_group
    FROM employee_attrition_staging
) source
ON (target.employee_id = source.employee_id)
WHEN MATCHED THEN UPDATE SET
    target.department = source.department,
    target.gender = source.gender,
    target.attrition = source.attrition,
    target.years_at_company = source.years_at_company,
    target.monthly_income = source.monthly_income,
    target.salary_band = source.salary_band,
    target.tenure_group = source.tenure_group
WHEN NOT MATCHED THEN INSERT (
    employee_id, department, gender, attrition,
    years_at_company, monthly_income, salary_band, tenure_group
) VALUES (
    source.employee_id, source.department, source.gender, source.attrition,
    source.years_at_company, source.monthly_income, source.salary_band,
    source.tenure_group
);
COMMIT;

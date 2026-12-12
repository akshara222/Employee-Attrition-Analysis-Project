CREATE OR REPLACE VIEW vw_attrition_department AS
SELECT department, COUNT(*) AS total_employees,
       SUM(CASE WHEN attrition = 'Yes' THEN 1 ELSE 0 END) AS employees_left,
       ROUND(100 * SUM(CASE WHEN attrition = 'Yes' THEN 1 ELSE 0 END)
             / NULLIF(COUNT(*), 0), 2) AS attrition_rate_pct
FROM employee_attrition
GROUP BY department;

CREATE OR REPLACE VIEW vw_attrition_tenure AS
SELECT tenure_group, COUNT(*) AS total_employees,
       SUM(CASE WHEN attrition = 'Yes' THEN 1 ELSE 0 END) AS employees_left,
       ROUND(100 * SUM(CASE WHEN attrition = 'Yes' THEN 1 ELSE 0 END)
             / NULLIF(COUNT(*), 0), 2) AS attrition_rate_pct
FROM employee_attrition
GROUP BY tenure_group;

CREATE OR REPLACE VIEW vw_attrition_salary AS
SELECT salary_band, COUNT(*) AS total_employees,
       SUM(CASE WHEN attrition = 'Yes' THEN 1 ELSE 0 END) AS employees_left,
       ROUND(100 * SUM(CASE WHEN attrition = 'Yes' THEN 1 ELSE 0 END)
             / NULLIF(COUNT(*), 0), 2) AS attrition_rate_pct
FROM employee_attrition
GROUP BY salary_band;

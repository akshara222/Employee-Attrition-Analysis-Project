-- Overall HR KPIs
SELECT COUNT(*) AS total_employees,
       SUM(CASE WHEN attrition = 'Yes' THEN 1 ELSE 0 END) AS employees_left,
       SUM(CASE WHEN attrition = 'No' THEN 1 ELSE 0 END) AS active_employees,
       ROUND(100 * SUM(CASE WHEN attrition = 'Yes' THEN 1 ELSE 0 END)
             / NULLIF(COUNT(*), 0), 2) AS attrition_rate_pct
FROM employee_attrition;

-- Attrition by department
SELECT department, COUNT(*) AS total_employees,
       SUM(CASE WHEN attrition = 'Yes' THEN 1 ELSE 0 END) AS employees_left,
       ROUND(100 * SUM(CASE WHEN attrition = 'Yes' THEN 1 ELSE 0 END)
             / NULLIF(COUNT(*), 0), 2) AS attrition_rate_pct
FROM employee_attrition
GROUP BY department
ORDER BY attrition_rate_pct DESC;

-- Attrition by tenure group
SELECT tenure_group, COUNT(*) AS total_employees,
       SUM(CASE WHEN attrition = 'Yes' THEN 1 ELSE 0 END) AS employees_left,
       ROUND(100 * SUM(CASE WHEN attrition = 'Yes' THEN 1 ELSE 0 END)
             / NULLIF(COUNT(*), 0), 2) AS attrition_rate_pct
FROM employee_attrition
GROUP BY tenure_group
ORDER BY tenure_group;

-- Attrition by salary band
SELECT salary_band, COUNT(*) AS total_employees,
       SUM(CASE WHEN attrition = 'Yes' THEN 1 ELSE 0 END) AS employees_left,
       ROUND(100 * SUM(CASE WHEN attrition = 'Yes' THEN 1 ELSE 0 END)
             / NULLIF(COUNT(*), 0), 2) AS attrition_rate_pct
FROM employee_attrition
GROUP BY salary_band
ORDER BY salary_band;

-- Analytic/window function: department ranking by attrition rate
WITH department_rates AS (
    SELECT department,
           100 * SUM(CASE WHEN attrition = 'Yes' THEN 1 ELSE 0 END)
               / NULLIF(COUNT(*), 0) AS attrition_rate_pct
    FROM employee_attrition
    GROUP BY department
)
SELECT department, ROUND(attrition_rate_pct, 2) AS attrition_rate_pct,
       DENSE_RANK() OVER (ORDER BY attrition_rate_pct DESC) AS attrition_rank
FROM department_rates
ORDER BY attrition_rank;

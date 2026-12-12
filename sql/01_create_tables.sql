CREATE TABLE employee_attrition_staging (
    employee_id       NUMBER(10),
    department        VARCHAR2(100),
    gender            VARCHAR2(30),
    attrition         VARCHAR2(3),
    years_at_company  NUMBER(5,2),
    monthly_income    NUMBER(12,2),
    salary_band       VARCHAR2(30),
    tenure_group      VARCHAR2(30)
);

CREATE TABLE employee_attrition (
    employee_id       NUMBER(10) PRIMARY KEY,
    department        VARCHAR2(100),
    gender            VARCHAR2(30),
    attrition         VARCHAR2(3),
    years_at_company  NUMBER(5,2),
    monthly_income    NUMBER(12,2),
    salary_band       VARCHAR2(30),
    tenure_group      VARCHAR2(30),
    CONSTRAINT attrition_yes_no_ck CHECK (attrition IN ('Yes', 'No'))
);

-- =============================================================================
-- SCRIPT: oracle_load.sql
-- DESCRIPTION: Data Ingestion and ETL Transformation into Oracle Star Schema
-- DIALECT: Oracle Database 19c / 21c / 23c
-- =============================================================================

-- =============================================================================
-- 1. POPULATE DIM_DATE (Calendar Dimension 2023-01-01 to 2024-12-31)
-- =============================================================================
INSERT INTO DIM_DATE (
    date_key,
    full_date,
    day_of_month,
    day_name,
    day_of_week,
    week_of_year,
    month_number,
    month_name,
    calendar_quarter,
    calendar_year,
    is_weekend
)
WITH date_generator AS (
    SELECT TO_DATE('2023-01-01', 'YYYY-MM-DD') + LEVEL - 1 AS d_date
    FROM DUAL
    CONNECT BY LEVEL <= 731 -- 2 full years (2023 and 2024)
)
SELECT
    TO_NUMBER(TO_CHAR(d_date, 'YYYYMMDD')) AS date_key,
    d_date AS full_date,
    TO_NUMBER(TO_CHAR(d_date, 'DD')) AS day_of_month,
    TRIM(TO_CHAR(d_date, 'Day')) AS day_name,
    TO_NUMBER(TO_CHAR(d_date, 'D')) AS day_of_week,
    TO_NUMBER(TO_CHAR(d_date, 'IW')) AS week_of_year,
    TO_NUMBER(TO_CHAR(d_date, 'MM')) AS month_number,
    TRIM(TO_CHAR(d_date, 'Month')) AS month_name,
    TO_NUMBER(TO_CHAR(d_date, 'Q')) AS calendar_quarter,
    TO_NUMBER(TO_CHAR(d_date, 'YYYY')) AS calendar_year,
    CASE WHEN TO_CHAR(d_date, 'DY', 'NLS_DATE_LANGUAGE=ENGLISH') IN ('SAT', 'SUN') THEN 'Y' ELSE 'N' END AS is_weekend
FROM date_generator;

COMMIT;

-- =============================================================================
-- 2. POPULATE DIM_PRIORITY
-- =============================================================================
INSERT INTO DIM_PRIORITY (priority_key, priority_name, target_resolution_hours, priority_rank) VALUES (1, 'Critical', 4.0, 1);
INSERT INTO DIM_PRIORITY (priority_key, priority_name, target_resolution_hours, priority_rank) VALUES (2, 'High', 8.0, 2);
INSERT INTO DIM_PRIORITY (priority_key, priority_name, target_resolution_hours, priority_rank) VALUES (3, 'Medium', 24.0, 3);
INSERT INTO DIM_PRIORITY (priority_key, priority_name, target_resolution_hours, priority_rank) VALUES (4, 'Low', 48.0, 4);

COMMIT;

-- =============================================================================
-- 3. POPULATE DIM_STATUS
-- =============================================================================
INSERT INTO DIM_STATUS (status_key, status_name, is_resolved, is_active_backlog) VALUES (1, 'Open', 'N', 'Y');
INSERT INTO DIM_STATUS (status_key, status_name, is_resolved, is_active_backlog) VALUES (2, 'Assigned', 'N', 'Y');
INSERT INTO DIM_STATUS (status_key, status_name, is_resolved, is_active_backlog) VALUES (3, 'Pending', 'N', 'Y');
INSERT INTO DIM_STATUS (status_key, status_name, is_resolved, is_active_backlog) VALUES (4, 'Resolved', 'Y', 'N');
INSERT INTO DIM_STATUS (status_key, status_name, is_resolved, is_active_backlog) VALUES (5, 'Closed', 'Y', 'N');

COMMIT;

-- =============================================================================
-- 4. ORACLE SQL*LOADER & EXTERNAL TABLE INGESTION SPECIFICATION
-- In production Oracle environments, clean CSV files are staged via External Tables.
-- Example External Table definition for STG_CLEAN_TICKETS:
-- =============================================================================
/*
CREATE OR REPLACE DIRECTORY DATA_DIR AS '/data/clean';

CREATE TABLE STG_CLEAN_TICKETS (
    ticket_id           VARCHAR2(12),
    employee_id         VARCHAR2(10),
    department_id       VARCHAR2(10),
    technician_id       VARCHAR2(10),
    category_id         VARCHAR2(10),
    priority            VARCHAR2(15),
    status              VARCHAR2(20),
    created_at          VARCHAR2(30),
    assigned_at         VARCHAR2(30),
    resolved_at         VARCHAR2(30),
    closed_at           VARCHAR2(30),
    sla_target_hours    NUMBER(4,1),
    resolution_hours    NUMBER(6,2),
    satisfaction_rating NUMBER(1),
    region              VARCHAR2(30),
    source_channel      VARCHAR2(20)
)
ORGANIZATION EXTERNAL (
    TYPE ORACLE_LOADER
    DEFAULT DIRECTORY DATA_DIR
    ACCESS PARAMETERS (
        RECORDS DELIMITED BY NEWLINE
        SKIP 1
        FIELDS TERMINATED BY ',' OPTIONALLY ENCLOSED BY '"'
        MISSING FIELD VALUES ARE NULL
    )
    LOCATION ('tickets.csv')
);
*/

-- =============================================================================
-- 5. FACT_TICKETS TRANSFORMATION & INSERTION TEMPLATE
-- Demonstrates surrogate key lookups and transformation logic from staging:
-- =============================================================================
/*
INSERT INTO FACT_TICKETS (
    ticket_id,
    created_date_key,
    resolved_date_key,
    employee_key,
    technician_key,
    department_key,
    category_key,
    priority_key,
    status_key,
    region,
    source_channel,
    created_at,
    assigned_at,
    resolved_at,
    closed_at,
    sla_target_hours,
    resolution_hours,
    is_sla_compliant,
    satisfaction_rating,
    ticket_count
)
SELECT
    s.ticket_id,
    TO_NUMBER(TO_CHAR(TO_TIMESTAMP(s.created_at, 'YYYY-MM-DD HH24:MI:SS'), 'YYYYMMDD')) AS created_date_key,
    CASE 
        WHEN s.resolved_at IS NOT NULL THEN TO_NUMBER(TO_CHAR(TO_TIMESTAMP(s.resolved_at, 'YYYY-MM-DD HH24:MI:SS'), 'YYYYMMDD'))
        ELSE NULL 
    END AS resolved_date_key,
    e.employee_key,
    t.technician_key,
    d.department_key,
    c.category_key,
    p.priority_key,
    st.status_key,
    s.region,
    s.source_channel,
    TO_TIMESTAMP(s.created_at, 'YYYY-MM-DD HH24:MI:SS'),
    CASE WHEN s.assigned_at IS NOT NULL THEN TO_TIMESTAMP(s.assigned_at, 'YYYY-MM-DD HH24:MI:SS') ELSE NULL END,
    CASE WHEN s.resolved_at IS NOT NULL THEN TO_TIMESTAMP(s.resolved_at, 'YYYY-MM-DD HH24:MI:SS') ELSE NULL END,
    CASE WHEN s.closed_at IS NOT NULL THEN TO_TIMESTAMP(s.closed_at, 'YYYY-MM-DD HH24:MI:SS') ELSE NULL END,
    s.sla_target_hours,
    s.resolution_hours,
    CASE 
        WHEN s.resolution_hours IS NULL THEN NULL
        WHEN s.resolution_hours <= s.sla_target_hours THEN 1
        ELSE 0 
    END AS is_sla_compliant,
    s.satisfaction_rating,
    1 AS ticket_count
FROM STG_CLEAN_TICKETS s
JOIN DIM_EMPLOYEE e ON s.employee_id = e.employee_id
LEFT JOIN DIM_TECHNICIAN t ON s.technician_id = t.technician_id
JOIN DIM_DEPARTMENT d ON s.department_id = d.department_id
JOIN DIM_CATEGORY c ON s.category_id = c.category_id
JOIN DIM_PRIORITY p ON s.priority = p.priority_name
JOIN DIM_STATUS st ON s.status = st.status_name;

COMMIT;
*/

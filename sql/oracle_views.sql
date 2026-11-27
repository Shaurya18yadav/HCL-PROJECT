-- =============================================================================
-- SCRIPT: oracle_views.sql
-- DESCRIPTION: Analytical Database Views for Business Intelligence & Reporting
-- DIALECT: Oracle Database 19c / 21c / 23c
-- =============================================================================

-- =============================================================================
-- VIEW 1: VW_TICKET_MASTER
-- Denormalized master reporting view linking FACT_TICKETS with all dimensions
-- =============================================================================
CREATE OR REPLACE VIEW VW_TICKET_MASTER AS
SELECT
    f.ticket_key,
    f.ticket_id,
    f.created_at,
    f.assigned_at,
    f.resolved_at,
    f.closed_at,
    d_created.calendar_year AS creation_year,
    d_created.month_name AS creation_month_name,
    d_created.month_number AS creation_month,
    d_created.day_name AS creation_day_name,
    e.employee_id,
    e.employee_name,
    dept.department_name,
    f.region,
    f.source_channel,
    cat.category_name,
    prio.priority_name,
    prio.target_resolution_hours,
    st.status_name,
    st.is_resolved,
    st.is_active_backlog,
    tech.technician_name,
    tech.support_team,
    f.resolution_hours,
    f.is_sla_compliant,
    f.satisfaction_rating
FROM FACT_TICKETS f
JOIN DIM_DATE d_created ON f.created_date_key = d_created.date_key
JOIN DIM_EMPLOYEE e ON f.employee_key = e.employee_key
JOIN DIM_DEPARTMENT dept ON f.department_key = dept.department_key
JOIN DIM_CATEGORY cat ON f.category_key = cat.category_key
JOIN DIM_PRIORITY prio ON f.priority_key = prio.priority_key
JOIN DIM_STATUS st ON f.status_key = st.status_key
LEFT JOIN DIM_TECHNICIAN tech ON f.technician_key = tech.technician_key;

-- =============================================================================
-- VIEW 2: VW_SLA_PERFORMANCE
-- Aggregated SLA adherence and breach metrics across priority tiers
-- =============================================================================
CREATE OR REPLACE VIEW VW_SLA_PERFORMANCE AS
SELECT
    prio.priority_name,
    prio.target_resolution_hours AS sla_target_hours,
    COUNT(f.ticket_key) AS total_logged,
    COUNT(f.resolution_hours) AS total_resolved,
    SUM(CASE WHEN f.is_sla_compliant = 1 THEN 1 ELSE 0 END) AS compliant_count,
    SUM(CASE WHEN f.is_sla_compliant = 0 THEN 1 ELSE 0 END) AS breached_count,
    ROUND(
        AVG(CASE WHEN f.is_sla_compliant = 1 THEN 100.0 ELSE 0.0 END), 2
    ) AS sla_compliance_pct,
    ROUND(AVG(f.resolution_hours), 2) AS avg_resolution_hours
FROM FACT_TICKETS f
JOIN DIM_PRIORITY prio ON f.priority_key = prio.priority_key
JOIN DIM_STATUS st ON f.status_key = st.status_key
WHERE st.is_resolved = 'Y'
GROUP BY prio.priority_name, prio.target_resolution_hours, prio.priority_rank
ORDER BY prio.priority_rank;

-- =============================================================================
-- VIEW 3: VW_TECHNICIAN_SCORECARD
-- Operational efficiency and customer satisfaction metrics by technician
-- =============================================================================
CREATE OR REPLACE VIEW VW_TECHNICIAN_SCORECARD AS
SELECT
    tech.technician_id,
    tech.technician_name,
    tech.support_team,
    tech.experience_years,
    COUNT(f.ticket_key) AS tickets_assigned,
    SUM(CASE WHEN st.is_resolved = 'Y' THEN 1 ELSE 0 END) AS tickets_resolved,
    ROUND(
        SUM(CASE WHEN st.is_resolved = 'Y' THEN 1.0 ELSE 0.0 END) / COUNT(f.ticket_key) * 100.0, 2
    ) AS resolution_rate_pct,
    ROUND(AVG(f.resolution_hours), 2) AS avg_resolution_hours,
    ROUND(
        SUM(CASE WHEN f.is_sla_compliant = 1 THEN 1.0 ELSE 0.0 END) /
        NULLIF(SUM(CASE WHEN st.is_resolved = 'Y' THEN 1 ELSE 0 END), 0) * 100.0, 2
    ) AS sla_compliance_pct,
    ROUND(AVG(f.satisfaction_rating), 2) AS avg_csat_score
FROM DIM_TECHNICIAN tech
LEFT JOIN FACT_TICKETS f ON tech.technician_key = f.technician_key
LEFT JOIN DIM_STATUS st ON f.status_key = st.status_key
GROUP BY tech.technician_id, tech.technician_name, tech.support_team, tech.experience_years;

-- =============================================================================
-- VIEW 4: VW_EXECUTIVE_SUMMARY
-- Monthly rolling trend metrics for executive monitoring
-- =============================================================================
CREATE OR REPLACE VIEW VW_EXECUTIVE_SUMMARY AS
SELECT
    d.calendar_year,
    d.month_number,
    d.month_name,
    COUNT(f.ticket_key) AS total_tickets_created,
    SUM(CASE WHEN st.is_resolved = 'Y' THEN 1 ELSE 0 END) AS total_resolved,
    SUM(CASE WHEN st.is_active_backlog = 'Y' THEN 1 ELSE 0 END) AS active_backlog,
    ROUND(AVG(f.resolution_hours), 2) AS avg_mttr_hours,
    ROUND(
        SUM(CASE WHEN f.is_sla_compliant = 1 THEN 100.0 ELSE 0.0 END) /
        NULLIF(SUM(CASE WHEN st.is_resolved = 'Y' THEN 1 ELSE 0 END), 0), 2
    ) AS monthly_sla_pct,
    ROUND(AVG(f.satisfaction_rating), 2) AS monthly_avg_csat
FROM FACT_TICKETS f
JOIN DIM_DATE d ON f.created_date_key = d.date_key
JOIN DIM_STATUS st ON f.status_key = st.status_key
GROUP BY d.calendar_year, d.month_number, d.month_name
ORDER BY d.calendar_year, d.month_number;

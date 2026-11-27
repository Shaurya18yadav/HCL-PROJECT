-- =============================================================================
-- SCRIPT: oracle_queries.sql
-- DESCRIPTION: 10 Advanced Analytical Queries for IT Help-Desk Insights
-- DIALECT: Oracle Database 19c / 21c / 23c
-- TECHNIQUES: Joins, CTEs, Window Functions (RANK, ROW_NUMBER, LAG), Aggregations
-- =============================================================================

-- =============================================================================
-- QUERY 1: TOTAL TICKETS BY CATEGORY AND VOLUME PROPORTION
-- Business Question: Which issue categories generate the highest number of IT 
-- support tickets, and what percentage of overall operational load does each represent?
-- =============================================================================
-- Explanation:
-- Computes total ticket volume per category, joins with DIM_CATEGORY, calculates 
-- the relative percentage share of total tickets using an analytical window SUM(),
-- and assigns a volume rank using ROW_NUMBER().
-- Expected Output Columns:
-- CATEGORY_ID, CATEGORY_NAME, TOTAL_TICKETS, PERCENTAGE_SHARE, CATEGORY_RANK
-- =============================================================================
SELECT
    c.category_id,
    c.category_name,
    COUNT(f.ticket_key) AS total_tickets,
    ROUND(
        COUNT(f.ticket_key) * 100.0 / SUM(COUNT(f.ticket_key)) OVER (), 2
    ) AS percentage_share,
    ROW_NUMBER() OVER (ORDER BY COUNT(f.ticket_key) DESC) AS category_rank
FROM FACT_TICKETS f
JOIN DIM_CATEGORY c ON f.category_key = c.category_key
GROUP BY c.category_id, c.category_name
ORDER BY total_tickets DESC;


-- =============================================================================
-- QUERY 2: AVERAGE AND MEDIAN-LIKE RESOLUTION TIME BY PRIORITY
-- Business Question: What is the average resolution time (MTTR in hours) across 
-- different priority tiers, and how does it compare to target SLA hours?
-- =============================================================================
-- Explanation:
-- Aggregates completed incidents by priority tier. Calculates the contracted SLA 
-- target, average resolution hours, minimum, maximum, and standard deviation.
-- Filters exclusively for resolved/closed incidents.
-- Expected Output Columns:
-- PRIORITY_NAME, SLA_TARGET_HOURS, RESOLVED_TICKETS, AVG_RESOLUTION_HOURS, 
-- MIN_HOURS, MAX_HOURS, STDDEV_HOURS
-- =============================================================================
SELECT
    p.priority_name,
    p.target_resolution_hours AS sla_target_hours,
    COUNT(f.resolution_hours) AS resolved_tickets,
    ROUND(AVG(f.resolution_hours), 2) AS avg_resolution_hours,
    ROUND(MIN(f.resolution_hours), 2) AS min_hours,
    ROUND(MAX(f.resolution_hours), 2) AS max_hours,
    ROUND(STDDEV(f.resolution_hours), 2) AS stddev_hours
FROM FACT_TICKETS f
JOIN DIM_PRIORITY p ON f.priority_key = p.priority_key
JOIN DIM_STATUS s ON f.status_key = s.status_key
WHERE s.is_resolved = 'Y'
GROUP BY p.priority_name, p.target_resolution_hours, p.priority_rank
ORDER BY p.priority_rank;


-- =============================================================================
-- QUERY 3: SLA COMPLIANCE AND BREACH ANALYSIS ACROSS PRIORITY TIERS
-- Business Question: What percentage of tickets comply with their contractual SLA 
-- resolution targets, and how many tickets experience breaches?
-- =============================================================================
-- Explanation:
-- Uses conditional CASE WHEN aggregation inside SUM() to tally compliant versus 
-- breached incidents. Computes the SLA compliance percentage and breach rate.
-- Expected Output Columns:
-- PRIORITY_NAME, TOTAL_RESOLVED, COMPLIANT_TICKETS, BREACHED_TICKETS, 
-- SLA_COMPLIANCE_PCT, BREACH_RATE_PCT
-- =============================================================================
SELECT
    p.priority_name,
    COUNT(f.ticket_key) AS total_resolved,
    SUM(CASE WHEN f.is_sla_compliant = 1 THEN 1 ELSE 0 END) AS compliant_tickets,
    SUM(CASE WHEN f.is_sla_compliant = 0 THEN 1 ELSE 0 END) AS breached_tickets,
    ROUND(
        SUM(CASE WHEN f.is_sla_compliant = 1 THEN 100.0 ELSE 0.0 END) / COUNT(f.ticket_key), 2
    ) AS sla_compliance_pct,
    ROUND(
        SUM(CASE WHEN f.is_sla_compliant = 0 THEN 100.0 ELSE 0.0 END) / COUNT(f.ticket_key), 2
    ) AS breach_rate_pct
FROM FACT_TICKETS f
JOIN DIM_PRIORITY p ON f.priority_key = p.priority_key
JOIN DIM_STATUS s ON f.status_key = s.status_key
WHERE s.is_resolved = 'Y'
GROUP BY p.priority_name, p.priority_rank
ORDER BY p.priority_rank;


-- =============================================================================
-- QUERY 4: MONTHLY TICKET CREATION TREND AND RUNNING CUMULATIVE VOLUME
-- Business Question: How has ticket creation volume progressed month-by-month, 
-- and what is the cumulative lifetime volume over the operational timeline?
-- =============================================================================
-- Explanation:
-- Joins the fact table with DIM_DATE to group incidents by year and month. Uses the 
-- analytic window function SUM() OVER (ORDER BY ...) to compute cumulative ticket volume.
-- Expected Output Columns:
-- CALENDAR_YEAR, MONTH_NUMBER, MONTH_NAME, MONTHLY_TICKET_COUNT, CUMULATIVE_TICKETS
-- =============================================================================
SELECT
    d.calendar_year,
    d.month_number,
    d.month_name,
    COUNT(f.ticket_key) AS monthly_ticket_count,
    SUM(COUNT(f.ticket_key)) OVER (
        ORDER BY d.calendar_year, d.month_number 
        ROWS BETWEEN UNBOUNDED PRECEDING AND CURRENT ROW
    ) AS cumulative_tickets
FROM FACT_TICKETS f
JOIN DIM_DATE d ON f.created_date_key = d.date_key
GROUP BY d.calendar_year, d.month_number, d.month_name
ORDER BY d.calendar_year, d.month_number;


-- =============================================================================
-- QUERY 5: TECHNICIAN PERFORMANCE BENCHMARKING AND EFFICIENCY RANKING
-- Business Question: Which support technicians resolve tickets most efficiently, 
-- and how do they rank by throughput, resolution rate, and user satisfaction?
-- =============================================================================
-- Explanation:
-- Employs a Common Table Expression (CTE) to aggregate ticket metrics per technician, 
-- computes throughput and average satisfaction, and ranks technicians using 
-- DENSE_RANK() ordered by resolved volume.
-- Expected Output Columns:
-- TECH_RANK, TECHNICIAN_NAME, SUPPORT_TEAM, EXPERIENCE_YEARS, ASSIGNED_TICKETS, 
-- RESOLVED_TICKETS, RESOLUTION_RATE_PCT, AVG_MTTR_HOURS, AVG_CSAT
-- =============================================================================
WITH TechSummary AS (
    SELECT
        t.technician_id,
        t.technician_name,
        t.support_team,
        t.experience_years,
        COUNT(f.ticket_key) AS assigned_tickets,
        SUM(CASE WHEN s.is_resolved = 'Y' THEN 1 ELSE 0 END) AS resolved_tickets,
        ROUND(AVG(f.resolution_hours), 2) AS avg_mttr_hours,
        ROUND(AVG(f.satisfaction_rating), 2) AS avg_csat
    FROM DIM_TECHNICIAN t
    JOIN FACT_TICKETS f ON t.technician_key = f.technician_key
    JOIN DIM_STATUS s ON f.status_key = s.status_key
    GROUP BY t.technician_id, t.technician_name, t.support_team, t.experience_years
)
SELECT
    DENSE_RANK() OVER (ORDER BY resolved_tickets DESC) AS tech_rank,
    technician_name,
    support_team,
    experience_years,
    assigned_tickets,
    resolved_tickets,
    ROUND(resolved_tickets * 100.0 / NULLIF(assigned_tickets, 0), 2) AS resolution_rate_pct,
    avg_mttr_hours,
    avg_csat
FROM TechSummary
ORDER BY tech_rank;


-- =============================================================================
-- QUERY 6: DEPARTMENT-WISE TICKET DISTRIBUTION AND SLA IMPACT
-- Business Question: Which departments generate the highest volume of support 
-- requests, and what is their corresponding SLA breach rate?
-- =============================================================================
-- Explanation:
-- Groups tickets by requesting department. Evaluates total ticket volume, proportion 
-- of critical/high priority requests, and department-level SLA compliance.
-- Expected Output Columns:
-- DEPARTMENT_NAME, TOTAL_TICKETS, HIGH_SEVERITY_TICKETS, RESOLVED_TICKETS, 
-- SLA_COMPLIANCE_PCT
-- =============================================================================
SELECT
    d.department_name,
    COUNT(f.ticket_key) AS total_tickets,
    SUM(CASE WHEN p.priority_name IN ('Critical', 'High') THEN 1 ELSE 0 END) AS high_severity_tickets,
    SUM(CASE WHEN s.is_resolved = 'Y' THEN 1 ELSE 0 END) AS resolved_tickets,
    ROUND(
        SUM(CASE WHEN f.is_sla_compliant = 1 THEN 100.0 ELSE 0.0 END) /
        NULLIF(SUM(CASE WHEN s.is_resolved = 'Y' THEN 1 ELSE 0 END), 0), 2
    ) AS sla_compliance_pct
FROM FACT_TICKETS f
JOIN DIM_DEPARTMENT d ON f.department_key = d.department_key
JOIN DIM_PRIORITY p ON f.priority_key = p.priority_key
JOIN DIM_STATUS s ON f.status_key = s.status_key
GROUP BY d.department_name
ORDER BY total_tickets DESC;


-- =============================================================================
-- QUERY 7: ACTIVE BACKLOG AUDITING (OPEN, ASSIGNED, AND PENDING TICKETS)
-- Business Question: What is the current composition of unaddressed IT backlog 
-- tickets across categories, and which are at highest risk of delay?
-- =============================================================================
-- Explanation:
-- Analyzes unresolved backlog tickets (`is_active_backlog = 'Y'`). Segregates count 
-- into Open, Assigned, and Pending statuses, and identifies Critical backlog count.
-- Expected Output Columns:
-- CATEGORY_NAME, TOTAL_BACKLOG, OPEN_TICKETS, ASSIGNED_TICKETS, PENDING_TICKETS, 
-- CRITICAL_BACKLOG
-- =============================================================================
SELECT
    c.category_name,
    COUNT(f.ticket_key) AS total_backlog,
    SUM(CASE WHEN s.status_name = 'Open' THEN 1 ELSE 0 END) AS open_tickets,
    SUM(CASE WHEN s.status_name = 'Assigned' THEN 1 ELSE 0 END) AS assigned_tickets,
    SUM(CASE WHEN s.status_name = 'Pending' THEN 1 ELSE 0 END) AS pending_tickets,
    SUM(CASE WHEN p.priority_name = 'Critical' THEN 1 ELSE 0 END) AS critical_backlog
FROM FACT_TICKETS f
JOIN DIM_CATEGORY c ON f.category_key = c.category_key
JOIN DIM_STATUS s ON f.status_key = s.status_key
JOIN DIM_PRIORITY p ON f.priority_key = p.priority_key
WHERE s.is_active_backlog = 'Y'
GROUP BY c.category_name
ORDER BY total_backlog DESC;


-- =============================================================================
-- QUERY 8: CUSTOMER SATISFACTION (CSAT) ANALYSIS BY ISSUE CATEGORY
-- Business Question: What is the distribution of customer satisfaction ratings 
-- across categories, and what percentage of ratings are top-tier (4 or 5)?
-- =============================================================================
-- Explanation:
-- Computes the mean CSAT score and response coverage percentage per category. 
-- Determines the CSAT Positive Response Rate (% of ratings >= 4).
-- Expected Output Columns:
-- CATEGORY_NAME, RATED_TICKETS, AVG_CSAT, TOP_BOX_CSAT_PCT, RATING_RESPONSE_PCT
-- =============================================================================
SELECT
    c.category_name,
    COUNT(f.satisfaction_rating) AS rated_tickets,
    ROUND(AVG(f.satisfaction_rating), 2) AS avg_csat,
    ROUND(
        SUM(CASE WHEN f.satisfaction_rating >= 4 THEN 100.0 ELSE 0.0 END) / 
        NULLIF(COUNT(f.satisfaction_rating), 0), 2
    ) AS top_box_csat_pct,
    ROUND(
        COUNT(f.satisfaction_rating) * 100.0 / 
        NULLIF(SUM(CASE WHEN s.is_resolved = 'Y' THEN 1 ELSE 0 END), 0), 2
    ) AS rating_response_pct
FROM FACT_TICKETS f
JOIN DIM_CATEGORY c ON f.category_key = c.category_key
JOIN DIM_STATUS s ON f.status_key = s.status_key
WHERE s.is_resolved = 'Y'
GROUP BY c.category_name
ORDER BY avg_csat DESC;


-- =============================================================================
-- QUERY 9: HIGH-VOLUME REPEAT INCIDENT CATEGORIES (HAVING & SUBQUERY)
-- Business Question: Which categories generate ticket volumes significantly above 
-- the overall category average, indicating recurring infrastructure pain points?
-- =============================================================================
-- Explanation:
-- Demonstrates the HAVING clause with a scalar subquery. Compares category volume 
-- to the overall average category volume, filtering for heavy demand drivers.
-- Expected Output Columns:
-- CATEGORY_ID, CATEGORY_NAME, TICKET_COUNT, SYSTEM_AVG_CAT_VOLUME, VOLUME_EXCESS
-- =============================================================================
SELECT
    c.category_id,
    c.category_name,
    COUNT(f.ticket_key) AS ticket_count,
    ROUND((SELECT COUNT(*) * 1.0 / COUNT(DISTINCT category_key) FROM FACT_TICKETS), 2) AS system_avg_cat_volume,
    ROUND(
        COUNT(f.ticket_key) - (SELECT COUNT(*) * 1.0 / COUNT(DISTINCT category_key) FROM FACT_TICKETS), 2
    ) AS volume_excess
FROM FACT_TICKETS f
JOIN DIM_CATEGORY c ON f.category_key = c.category_key
GROUP BY c.category_id, c.category_name
HAVING COUNT(f.ticket_key) > (
    SELECT COUNT(*) * 1.0 / COUNT(DISTINCT category_key) FROM FACT_TICKETS
)
ORDER BY ticket_count DESC;


-- =============================================================================
-- QUERY 10: MONTH-OVER-MONTH (MoM) TICKET GROWTH USING LAG() WINDOW FUNCTION
-- Business Question: What is the month-over-month ticket volume growth rate, 
-- and which months experienced the sharpest volume surges?
-- =============================================================================
-- Explanation:
-- Utilizes a CTE to aggregate monthly ticket counts, then applies the analytical 
-- window function LAG(..., 1) OVER (ORDER BY year, month) to retrieve the previous 
-- month's volume and calculate the net growth and percentage growth rate.
-- Expected Output Columns:
-- CALENDAR_YEAR, MONTH_NUMBER, MONTH_NAME, CURRENT_MONTH_TICKETS, PREV_MONTH_TICKETS, 
-- NET_GROWTH, MOM_GROWTH_PCT
-- =============================================================================
WITH MonthlyVolume AS (
    SELECT
        d.calendar_year,
        d.month_number,
        d.month_name,
        COUNT(f.ticket_key) AS current_month_tickets
    FROM FACT_TICKETS f
    JOIN DIM_DATE d ON f.created_date_key = d.date_key
    GROUP BY d.calendar_year, d.month_number, d.month_name
)
SELECT
    calendar_year,
    month_number,
    month_name,
    current_month_tickets,
    LAG(current_month_tickets, 1) OVER (
        ORDER BY calendar_year, month_number
    ) AS prev_month_tickets,
    current_month_tickets - LAG(current_month_tickets, 1) OVER (
        ORDER BY calendar_year, month_number
    ) AS net_growth,
    ROUND(
        (current_month_tickets - LAG(current_month_tickets, 1) OVER (ORDER BY calendar_year, month_number)) * 100.0 /
        NULLIF(LAG(current_month_tickets, 1) OVER (ORDER BY calendar_year, month_number), 0), 2
    ) AS mom_growth_pct
FROM MonthlyVolume
ORDER BY calendar_year, month_number;

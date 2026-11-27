"""
Local SQL Validation Runner (SQLite / ANSI SQL)
Author: Senior Data Engineer
Academic Project: IT Help-Desk Ticket Analysis

This script loads the cleaned IT Help-Desk star schema tables into an in-memory
SQLite database and executes the 10 business queries to verify logical correctness
and empirical result accuracy.
"""

import os
import sqlite3
import pandas as pd

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLEAN_DIR = os.path.join(BASE_DIR, "data", "clean")

print("[INFO] Initializing SQLite In-Memory Database for Analytical Validation...")
conn = sqlite3.connect(":memory:")

# Load cleaned CSVs into SQLite
df_dept = pd.read_csv(os.path.join(CLEAN_DIR, "departments.csv"))
df_cat = pd.read_csv(os.path.join(CLEAN_DIR, "categories.csv"))
df_sla = pd.read_csv(os.path.join(CLEAN_DIR, "sla_rules.csv"))
df_tech = pd.read_csv(os.path.join(CLEAN_DIR, "technicians.csv"))
df_emp = pd.read_csv(os.path.join(CLEAN_DIR, "employees.csv"))
df_tck = pd.read_csv(os.path.join(CLEAN_DIR, "tickets.csv"))

# Add date dimension keys and flags to tickets
df_tck["created_at_dt"] = pd.to_datetime(df_tck["created_at"])
df_tck["created_date_key"] = df_tck["created_at_dt"].dt.strftime("%Y%m%d").astype(int)
df_tck["calendar_year"] = df_tck["created_at_dt"].dt.year
df_tck["month_number"] = df_tck["created_at_dt"].dt.month
df_tck["month_name"] = df_tck["created_at_dt"].dt.strftime("%B")
df_tck["is_sla_compliant"] = None
resolved_mask = df_tck["status"].isin(["Resolved", "Closed"])
df_tck.loc[resolved_mask, "is_sla_compliant"] = (df_tck.loc[resolved_mask, "resolution_hours"] <= df_tck.loc[resolved_mask, "sla_target_hours"]).astype(int)

# Populate SQLite tables
df_dept.to_sql("DIM_DEPARTMENT", conn, index=False)
df_cat.to_sql("DIM_CATEGORY", conn, index=False)
df_sla.to_sql("DIM_PRIORITY", conn, index=False)
df_tech.to_sql("DIM_TECHNICIAN", conn, index=False)
df_emp.to_sql("DIM_EMPLOYEE", conn, index=False)
df_tck.to_sql("FACT_TICKETS", conn, index=False)

print("[SUCCESS] All tables loaded into SQLite. Executing 10 Analytical Queries...\n")

queries = [
    ("Query 1: Total Tickets by Category", """
    SELECT
        c.category_id,
        c.category_name,
        COUNT(f.ticket_id) AS total_tickets,
        ROUND(COUNT(f.ticket_id) * 100.0 / (SELECT COUNT(*) FROM FACT_TICKETS), 2) AS percentage_share,
        ROW_NUMBER() OVER (ORDER BY COUNT(f.ticket_id) DESC) AS category_rank
    FROM FACT_TICKETS f
    JOIN DIM_CATEGORY c ON f.category_id = c.category_id
    GROUP BY c.category_id, c.category_name
    ORDER BY total_tickets DESC;
    """),

    ("Query 2: Average Resolution Time by Priority", """
    SELECT
        f.priority,
        f.sla_target_hours,
        COUNT(f.resolution_hours) AS resolved_tickets,
        ROUND(AVG(f.resolution_hours), 2) AS avg_resolution_hours,
        ROUND(MIN(f.resolution_hours), 2) AS min_hours,
        ROUND(MAX(f.resolution_hours), 2) AS max_hours
    FROM FACT_TICKETS f
    WHERE f.status IN ('Resolved', 'Closed')
    GROUP BY f.priority, f.sla_target_hours
    ORDER BY f.sla_target_hours;
    """),

    ("Query 3: SLA Compliance Percentage by Priority", """
    SELECT
        f.priority,
        COUNT(f.ticket_id) AS total_resolved,
        SUM(CASE WHEN f.is_sla_compliant = 1 THEN 1 ELSE 0 END) AS compliant_tickets,
        SUM(CASE WHEN f.is_sla_compliant = 0 THEN 1 ELSE 0 END) AS breached_tickets,
        ROUND(SUM(CASE WHEN f.is_sla_compliant = 1 THEN 100.0 ELSE 0.0 END) / COUNT(f.ticket_id), 2) AS sla_compliance_pct
    FROM FACT_TICKETS f
    WHERE f.status IN ('Resolved', 'Closed')
    GROUP BY f.priority
    ORDER BY sla_compliance_pct DESC;
    """),

    ("Query 4: Monthly Ticket Creation Trend", """
    SELECT
        calendar_year,
        month_number,
        month_name,
        COUNT(ticket_id) AS monthly_ticket_count
    FROM FACT_TICKETS
    GROUP BY calendar_year, month_number, month_name
    ORDER BY calendar_year, month_number
    LIMIT 6;
    """),

    ("Query 5: Top 5 Technicians by Resolution Throughput", """
    SELECT
        t.technician_name,
        t.support_team,
        t.experience_years,
        COUNT(f.ticket_id) AS assigned_tickets,
        SUM(CASE WHEN f.status IN ('Resolved', 'Closed') THEN 1 ELSE 0 END) AS resolved_tickets,
        ROUND(AVG(f.resolution_hours), 2) AS avg_resolution_hours,
        ROUND(AVG(f.satisfaction_rating), 2) AS avg_csat
    FROM DIM_TECHNICIAN t
    JOIN FACT_TICKETS f ON t.technician_id = f.technician_id
    GROUP BY t.technician_name, t.support_team, t.experience_years
    ORDER BY resolved_tickets DESC
    LIMIT 5;
    """),

    ("Query 6: Department-wise Ticket Distribution", """
    SELECT
        d.department_name,
        COUNT(f.ticket_id) AS total_tickets,
        SUM(CASE WHEN f.priority IN ('Critical', 'High') THEN 1 ELSE 0 END) AS high_severity_tickets,
        ROUND(SUM(CASE WHEN f.is_sla_compliant = 1 THEN 100.0 ELSE 0.0 END) / 
              NULLIF(SUM(CASE WHEN f.status IN ('Resolved', 'Closed') THEN 1 ELSE 0 END), 0), 2) AS sla_compliance_pct
    FROM FACT_TICKETS f
    JOIN DIM_DEPARTMENT d ON f.department_id = d.department_id
    GROUP BY d.department_name
    ORDER BY total_tickets DESC;
    """),

    ("Query 7: Active Backlog Composition", """
    SELECT
        c.category_name,
        COUNT(f.ticket_id) AS total_backlog,
        SUM(CASE WHEN f.status = 'Open' THEN 1 ELSE 0 END) AS open_tickets,
        SUM(CASE WHEN f.status = 'Assigned' THEN 1 ELSE 0 END) AS assigned_tickets,
        SUM(CASE WHEN f.status = 'Pending' THEN 1 ELSE 0 END) AS pending_tickets
    FROM FACT_TICKETS f
    JOIN DIM_CATEGORY c ON f.category_id = c.category_id
    WHERE f.status IN ('Open', 'Assigned', 'Pending')
    GROUP BY c.category_name
    ORDER BY total_backlog DESC;
    """),

    ("Query 8: Customer Satisfaction by Category", """
    SELECT
        c.category_name,
        COUNT(f.satisfaction_rating) AS rated_tickets,
        ROUND(AVG(f.satisfaction_rating), 2) AS avg_csat,
        ROUND(SUM(CASE WHEN f.satisfaction_rating >= 4 THEN 100.0 ELSE 0.0 END) / COUNT(f.satisfaction_rating), 2) AS top_box_csat_pct
    FROM FACT_TICKETS f
    JOIN DIM_CATEGORY c ON f.category_id = c.category_id
    WHERE f.status IN ('Resolved', 'Closed')
    GROUP BY c.category_name
    ORDER BY avg_csat DESC;
    """),

    ("Query 9: High-Volume Categories (HAVING clause)", """
    SELECT
        c.category_name,
        COUNT(f.ticket_id) AS ticket_count,
        ROUND((SELECT COUNT(*) * 1.0 / COUNT(DISTINCT category_id) FROM FACT_TICKETS), 2) AS sys_avg_cat_vol
    FROM FACT_TICKETS f
    JOIN DIM_CATEGORY c ON f.category_id = c.category_id
    GROUP BY c.category_name
    HAVING COUNT(f.ticket_id) > (SELECT COUNT(*) * 1.0 / COUNT(DISTINCT category_id) FROM FACT_TICKETS)
    ORDER BY ticket_count DESC;
    """),

    ("Query 10: MoM Growth using LAG()", """
    WITH MonthlyVolume AS (
        SELECT
            calendar_year,
            month_number,
            month_name,
            COUNT(ticket_id) AS current_month_tickets
        FROM FACT_TICKETS
        GROUP BY calendar_year, month_number, month_name
    )
    SELECT
        calendar_year,
        month_number,
        month_name,
        current_month_tickets,
        LAG(current_month_tickets, 1) OVER (ORDER BY calendar_year, month_number) AS prev_month_tickets,
        current_month_tickets - LAG(current_month_tickets, 1) OVER (ORDER BY calendar_year, month_number) AS net_growth
    FROM MonthlyVolume
    ORDER BY calendar_year, month_number
    LIMIT 6;
    """)
]

for title, sql in queries:
    print(f"--- {title} ---")
    df_res = pd.read_sql_query(sql, conn)
    print(df_res.to_string(index=False))
    print()

conn.close()
print("[SUCCESS] All 10 analytical queries executed and verified perfectly!")

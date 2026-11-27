"""
Export Star Schema for Power BI & Data Warehousing
Author: Senior Data Engineer
Academic Project: IT Help-Desk Ticket Analysis

Generates fully normalized and keyed Star Schema dimension and fact tables
in 'powerbi/data/' for direct drag-and-drop ingestion into Power BI Desktop.
"""

import os
import datetime
import pandas as pd
import numpy as np

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLEAN_DIR = os.path.join(BASE_DIR, "data", "clean")
PBI_DATA_DIR = os.path.join(BASE_DIR, "powerbi", "data")
os.makedirs(PBI_DATA_DIR, exist_ok=True)

print("[INFO] Exporting Star Schema tables for Power BI...")

# Load cleaned datasets
df_tickets = pd.read_csv(os.path.join(CLEAN_DIR, "tickets.csv"))
df_employees = pd.read_csv(os.path.join(CLEAN_DIR, "employees.csv"))
df_technicians = pd.read_csv(os.path.join(CLEAN_DIR, "technicians.csv"))
df_departments = pd.read_csv(os.path.join(CLEAN_DIR, "departments.csv"))
df_categories = pd.read_csv(os.path.join(CLEAN_DIR, "categories.csv"))
df_sla_rules = pd.read_csv(os.path.join(CLEAN_DIR, "sla_rules.csv"))

# 1. DIM_DEPARTMENT
df_departments["department_key"] = range(1, len(df_departments) + 1)
df_departments = df_departments[["department_key", "department_id", "department_name"]]
df_departments.to_csv(os.path.join(PBI_DATA_DIR, "DIM_DEPARTMENT.csv"), index=False)
dept_key_map = dict(zip(df_departments["department_id"], df_departments["department_key"]))

# 2. DIM_CATEGORY
df_categories["category_key"] = range(1, len(df_categories) + 1)
df_categories = df_categories[["category_key", "category_id", "category_name", "category_description"]]
df_categories.to_csv(os.path.join(PBI_DATA_DIR, "DIM_CATEGORY.csv"), index=False)
cat_key_map = dict(zip(df_categories["category_id"], df_categories["category_key"]))

# 3. DIM_PRIORITY
prio_data = [
    {"priority_key": 1, "priority_name": "Critical", "target_resolution_hours": 4.0, "priority_rank": 1},
    {"priority_key": 2, "priority_name": "High", "target_resolution_hours": 8.0, "priority_rank": 2},
    {"priority_key": 3, "priority_name": "Medium", "target_resolution_hours": 24.0, "priority_rank": 3},
    {"priority_key": 4, "priority_name": "Low", "target_resolution_hours": 48.0, "priority_rank": 4},
]
df_dim_priority = pd.DataFrame(prio_data)
df_dim_priority.to_csv(os.path.join(PBI_DATA_DIR, "DIM_PRIORITY.csv"), index=False)
prio_key_map = dict(zip(df_dim_priority["priority_name"], df_dim_priority["priority_key"]))

# 4. DIM_STATUS
status_data = [
    {"status_key": 1, "status_name": "Open", "is_resolved": "N", "is_active_backlog": "Y"},
    {"status_key": 2, "status_name": "Assigned", "is_resolved": "N", "is_active_backlog": "Y"},
    {"status_key": 3, "status_name": "Pending", "is_resolved": "N", "is_active_backlog": "Y"},
    {"status_key": 4, "status_name": "Resolved", "is_resolved": "Y", "is_active_backlog": "N"},
    {"status_key": 5, "status_name": "Closed", "is_resolved": "Y", "is_active_backlog": "N"},
]
df_dim_status = pd.DataFrame(status_data)
df_dim_status.to_csv(os.path.join(PBI_DATA_DIR, "DIM_STATUS.csv"), index=False)
status_key_map = dict(zip(df_dim_status["status_name"], df_dim_status["status_key"]))

# 5. DIM_TECHNICIAN
df_technicians["technician_key"] = range(1, len(df_technicians) + 1)
df_technicians = df_technicians[["technician_key", "technician_id", "technician_name", "support_team", "experience_years"]]
df_technicians.to_csv(os.path.join(PBI_DATA_DIR, "DIM_TECHNICIAN.csv"), index=False)
tech_key_map = dict(zip(df_technicians["technician_id"], df_technicians["technician_key"]))

# 6. DIM_EMPLOYEE
df_employees["employee_key"] = range(1, len(df_employees) + 1)
df_employees = df_employees[["employee_key", "employee_id", "employee_name", "department_id", "region", "location"]]
df_employees.to_csv(os.path.join(PBI_DATA_DIR, "DIM_EMPLOYEE.csv"), index=False)
emp_key_map = dict(zip(df_employees["employee_id"], df_employees["employee_key"]))

# 7. DIM_DATE (Generate 2023-01-01 to 2024-12-31)
date_range = pd.date_range(start="2023-01-01", end="2024-12-31", freq="D")
dim_date_records = []
for dt in date_range:
    dim_date_records.append({
        "date_key": int(dt.strftime("%Y%m%d")),
        "full_date": dt.strftime("%Y-%m-%d"),
        "day_of_month": dt.day,
        "day_name": dt.strftime("%A"),
        "day_of_week": dt.isoweekday(),
        "week_of_year": int(dt.strftime("%W")),
        "month_number": dt.month,
        "month_name": dt.strftime("%B"),
        "year_month": dt.strftime("%Y-%m"),
        "calendar_quarter": dt.quarter,
        "calendar_year": dt.year,
        "is_weekend": "Y" if dt.weekday() >= 5 else "N"
    })
df_dim_date = pd.DataFrame(dim_date_records)
df_dim_date.to_csv(os.path.join(PBI_DATA_DIR, "DIM_DATE.csv"), index=False)

# 8. FACT_TICKETS
df_fact = pd.DataFrame()
df_fact["ticket_key"] = range(1, len(df_tickets) + 1)
df_fact["ticket_id"] = df_tickets["ticket_id"]

created_dt = pd.to_datetime(df_tickets["created_at"])
df_fact["created_date_key"] = created_dt.dt.strftime("%Y%m%d").astype(int)

resolved_dt = pd.to_datetime(df_tickets["resolved_at"])
df_fact["resolved_date_key"] = resolved_dt.dt.strftime("%Y%m%d").fillna("").replace("", np.nan)

df_fact["employee_key"] = df_tickets["employee_id"].map(emp_key_map)
df_fact["technician_key"] = df_tickets["technician_id"].map(tech_key_map).fillna("").replace("", np.nan)
df_fact["department_key"] = df_tickets["department_id"].map(dept_key_map)
df_fact["category_key"] = df_tickets["category_id"].map(cat_key_map)
df_fact["priority_key"] = df_tickets["priority"].map(prio_key_map)
df_fact["status_key"] = df_tickets["status"].map(status_key_map)

df_fact["region"] = df_tickets["region"]
df_fact["source_channel"] = df_tickets["source_channel"]
df_fact["created_at"] = df_tickets["created_at"]
df_fact["assigned_at"] = df_tickets["assigned_at"]
df_fact["resolved_at"] = df_tickets["resolved_at"]
df_fact["closed_at"] = df_tickets["closed_at"]

df_fact["sla_target_hours"] = df_tickets["sla_target_hours"]
df_fact["resolution_hours"] = df_tickets["resolution_hours"]

resolved_mask = df_tickets["status"].isin(["Resolved", "Closed"])
df_fact["is_sla_compliant"] = np.nan
df_fact.loc[resolved_mask, "is_sla_compliant"] = (
    df_tickets.loc[resolved_mask, "resolution_hours"] <= df_tickets.loc[resolved_mask, "sla_target_hours"]
).astype(int)

df_fact["satisfaction_rating"] = df_tickets["satisfaction_rating"]
df_fact["ticket_count"] = 1

df_fact.to_csv(os.path.join(PBI_DATA_DIR, "FACT_TICKETS.csv"), index=False)

print(f"[SUCCESS] Exported 8 Star Schema tables to: {PBI_DATA_DIR}")

"""
IT Help-Desk Ticket Data Generator
Author: Senior Data Engineer & Analytics Specialist
Academic Project: IT Help-Desk Ticket Analysis

This script synthetically generates a realistic enterprise IT help-desk dataset
comprising six relational tables with realistic business logic, distributions,
and controlled data-quality anomalies to simulate real-world ETL challenges.
"""

import os
import random
import datetime
import numpy as np
import pandas as pd

# Set fixed random seed for 100% reproducibility
RANDOM_SEED = 42
random.seed(RANDOM_SEED)
np.random.seed(RANDOM_SEED)

# Output directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_DATA_DIR = os.path.join(BASE_DIR, "data", "raw")
os.makedirs(RAW_DATA_DIR, exist_ok=True)

print(f"[INFO] Initializing IT Help-Desk Data Generation in: {RAW_DATA_DIR}")

# ==============================================================================
# 1. GENERATE DEPARTMENTS (departments.csv)
# ==============================================================================
departments_data = [
    {"department_id": "DEP-101", "department_name": "Engineering"},
    {"department_id": "DEP-102", "department_name": "Sales"},
    {"department_id": "DEP-103", "department_name": "Marketing"},
    {"department_id": "DEP-104", "department_name": "Human Resources"},
    {"department_id": "DEP-105", "department_name": "Finance & Accounting"},
    {"department_id": "DEP-106", "department_name": "Customer Support"},
    {"department_id": "DEP-107", "department_name": "Legal & Compliance"},
    {"department_id": "DEP-108", "department_name": "Operations & Logistics"},
]
df_departments = pd.DataFrame(departments_data)
departments_file = os.path.join(RAW_DATA_DIR, "departments.csv")
df_departments.to_csv(departments_file, index=False)
print(f"[SUCCESS] Generated {len(df_departments)} departments -> {departments_file}")

# ==============================================================================
# 2. GENERATE CATEGORIES (categories.csv)
# ==============================================================================
categories_data = [
    {
        "category_id": "CAT-01",
        "category_name": "Hardware",
        "category_description": "Laptops, monitors, peripherals, docking stations, and physical IT equipment."
    },
    {
        "category_id": "CAT-02",
        "category_name": "Software & Applications",
        "category_description": "OS issues, office productivity suites, local client software, and crashes."
    },
    {
        "category_id": "CAT-03",
        "category_name": "Network & Connectivity",
        "category_description": "VPN connectivity, office Wi-Fi, Ethernet, DNS, and bandwidth latency."
    },
    {
        "category_id": "CAT-04",
        "category_name": "Access & Identity",
        "category_description": "Password resets, MFA configuration, SSO, Active Directory, and role privileges."
    },
    {
        "category_id": "CAT-05",
        "category_name": "Email & Collaboration",
        "category_description": "Outlook/Exchange sync, Teams, Slack, distribution lists, and shared drives."
    },
    {
        "category_id": "CAT-06",
        "category_name": "Cloud & Infrastructure",
        "category_description": "Cloud VM instances, database connectivity, CI/CD runners, and storage buckets."
    },
]
df_categories = pd.DataFrame(categories_data)
categories_file = os.path.join(RAW_DATA_DIR, "categories.csv")
df_categories.to_csv(categories_file, index=False)
print(f"[SUCCESS] Generated {len(df_categories)} categories -> {categories_file}")

# ==============================================================================
# 3. GENERATE SLA RULES (sla_rules.csv)
# ==============================================================================
sla_rules_data = [
    {"priority": "Critical", "target_resolution_hours": 4},
    {"priority": "High", "target_resolution_hours": 8},
    {"priority": "Medium", "target_resolution_hours": 24},
    {"priority": "Low", "target_resolution_hours": 48},
]
df_sla_rules = pd.DataFrame(sla_rules_data)
sla_file = os.path.join(RAW_DATA_DIR, "sla_rules.csv")
df_sla_rules.to_csv(sla_file, index=False)
print(f"[SUCCESS] Generated {len(df_sla_rules)} SLA rules -> {sla_file}")

# ==============================================================================
# 4. GENERATE TECHNICIANS (technicians.csv)
# ==============================================================================
first_names_tech = [
    "Alex", "Jordan", "Taylor", "Morgan", "Sam", "Chris", "Pat", "Robin", "Casey",
    "Jamie", "Avery", "Riley", "Logan", "Dakota", "Reese", "Cameron", "Quinn",
    "Skyler", "Jesse", "Kendall", "Hayden", "Peyton", "Finley", "Emerson", "Adrian",
    "Rowan", "Elliott", "Sage", "Harper", "Rory"
]
last_names_tech = [
    "Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller", "Davis",
    "Rodriguez", "Martinez", "Hernandez", "Lopez", "Gonzalez", "Wilson", "Anderson",
    "Thomas", "Taylor", "Moore", "Jackson", "Martin", "Lee", "Perez", "Thompson",
    "White", "Harris", "Sanchez", "Clark", "Ramirez", "Lewis", "Robinson"
]

support_teams = [
    "Tier 1 Desktop Support",
    "Network Operations",
    "Systems Administration",
    "Security & Identity Ops",
    "Cloud & DevOps Support"
]

NUM_TECHNICIANS = 30
technicians = []
for i in range(1, NUM_TECHNICIANS + 1):
    t_id = f"TECH-{i:03d}"
    t_name = f"{first_names_tech[(i-1) % len(first_names_tech)]} {last_names_tech[(i*3) % len(last_names_tech)]}"
    team = support_teams[(i - 1) % len(support_teams)]
    exp = random.randint(1, 15)
    technicians.append({
        "technician_id": t_id,
        "technician_name": t_name,
        "support_team": team,
        "experience_years": exp
    })

df_technicians = pd.DataFrame(technicians)
technicians_file = os.path.join(RAW_DATA_DIR, "technicians.csv")
df_technicians.to_csv(technicians_file, index=False)
print(f"[SUCCESS] Generated {len(df_technicians)} technicians -> {technicians_file}")

# ==============================================================================
# 5. GENERATE EMPLOYEES (employees.csv)
# ==============================================================================
first_names_emp = [
    "James", "Mary", "Robert", "Patricia", "John", "Jennifer", "Michael", "Linda",
    "David", "Elizabeth", "William", "Barbara", "Richard", "Susan", "Joseph", "Jessica",
    "Thomas", "Sarah", "Charles", "Karen", "Christopher", "Nancy", "Daniel", "Lisa",
    "Matthew", "Betty", "Anthony", "Margaret", "Mark", "Sandra", "Donald", "Ashley",
    "Steven", "Kimberly", "Paul", "Emily", "Andrew", "Donna", "Joshua", "Michelle",
    "Kenneth", "Dorothy", "Kevin", "Carol", "Brian", "Amanda", "George", "Melissa",
    "Timothy", "Deborah", "Ronald", "Stephanie", "Edward", "Rebecca", "Jason", "Sharon",
    "Jeffrey", "Laura", "Ryan", "Cynthia", "Jacob", "Kathleen", "Gary", "Amy",
    "Nicholas", "Angela", "Eric", "Shirley", "Jonathan", "Anna", "Stephen", "Brenda",
    "Larry", "Pamela", "Justin", "Emma", "Scott", "Nicole", "Brandon", "Helen"
]
last_names_emp = [
    "Adams", "Baker", "Carter", "Diaz", "Evans", "Foster", "Gray", "Hayes", "Ingram",
    "Jenkins", "Keller", "Long", "Mitchell", "Nelson", "Owens", "Parker", "Quinn",
    "Reed", "Stewart", "Turner", "Underwood", "Vargas", "Watson", "Young", "Zimmerman",
    "Cooper", "Peterson", "Bailey", "Reed", "Kelly", "Howard", "Ramos", "Kim", "Cox",
    "Ward", "Richardson", "Watson", "Brooks", "Chavez", "Wood", "James", "Bennett",
    "Gray", "Mendoza", "Ruiz", "Hughes", "Price", "Alvarez", "Castillo", "Sanders"
]

regions = ["North America", "Europe", "Asia-Pacific", "Latin America"]
region_locations = {
    "North America": ["New York, USA", "Austin, USA", "Toronto, Canada", "San Jose, USA"],
    "Europe": ["London, UK", "Berlin, Germany", "Dublin, Ireland", "Amsterdam, Netherlands"],
    "Asia-Pacific": ["Bangalore, India", "Singapore", "Tokyo, Japan", "Sydney, Australia"],
    "Latin America": ["Sao Paulo, Brazil", "Mexico City, Mexico", "Bogota, Colombia"]
}

NUM_EMPLOYEES = 800
employees = []
for i in range(1, NUM_EMPLOYEES + 1):
    emp_id = f"EMP-{i:04d}"
    name = f"{random.choice(first_names_emp)} {random.choice(last_names_emp)}"
    dept = random.choice(df_departments["department_id"].tolist())
    reg = random.choice(regions)
    loc = random.choice(region_locations[reg])
    employees.append({
        "employee_id": emp_id,
        "employee_name": name,
        "department_id": dept,
        "region": reg,
        "location": loc
    })

df_employees = pd.DataFrame(employees)
employees_file = os.path.join(RAW_DATA_DIR, "employees.csv")
df_employees.to_csv(employees_file, index=False)
print(f"[SUCCESS] Generated {len(df_employees)} employees -> {employees_file}")

# ==============================================================================
# 6. GENERATE TICKETS (tickets.csv) WITH CONTROLLED DATA QUALITY ANOMALIES
# ==============================================================================
NUM_TICKETS = 14500  # Will yield ~15,000 total including injected duplicates

# Date span: 18 months of IT tickets (e.g. 2023-01-01 to 2024-06-30)
start_date = datetime.datetime(2023, 1, 1, 8, 0, 0)
total_days = 545

source_channels = ["Portal", "Email", "Phone", "Chat", "Walk-in"]
channel_weights = [0.45, 0.25, 0.15, 0.10, 0.05]

priorities = ["Critical", "High", "Medium", "Low"]
priority_weights = [0.08, 0.22, 0.45, 0.25]
sla_hours_map = {"Critical": 4, "High": 8, "Medium": 24, "Low": 48}

# Category probabilities
cat_ids = df_categories["category_id"].tolist()
cat_weights = [0.25, 0.28, 0.18, 0.15, 0.08, 0.06]

# Status distribution: Most tickets are resolved/closed, with active backlog
statuses = ["Closed", "Resolved", "Assigned", "Pending", "Open"]
status_weights = [0.68, 0.18, 0.06, 0.04, 0.04]

emp_id_list = df_employees["employee_id"].tolist()
emp_dept_map = dict(zip(df_employees["employee_id"], df_employees["department_id"]))
emp_region_map = dict(zip(df_employees["employee_id"], df_employees["region"]))
tech_id_list = df_technicians["technician_id"].tolist()

tickets = []

for i in range(1, NUM_TICKETS + 1):
    t_id = f"TCK-{i:06d}"
    emp = random.choice(emp_id_list)
    dept = emp_dept_map[emp]
    region = emp_region_map[emp]
    cat = random.choices(cat_ids, weights=cat_weights)[0]
    priority = random.choices(priorities, weights=priority_weights)[0]
    sla_target = sla_hours_map[priority]
    status = random.choices(statuses, weights=status_weights)[0]
    channel = random.choices(source_channels, weights=channel_weights)[0]

    # Creation timestamp
    day_offset = random.uniform(0, total_days)
    created_dt = start_date + datetime.timedelta(days=day_offset)

    # Progression timestamps based on status
    if status == "Open":
        # Unassigned, open
        tech = None
        assigned_dt = None
        resolved_dt = None
        closed_dt = None
        resolution_hours = None
        satisfaction = None
    elif status == "Assigned":
        # Assigned to a technician, in progress
        tech = random.choice(tech_id_list)
        assign_delay = random.uniform(0.1, 4.0)  # hours
        assigned_dt = created_dt + datetime.timedelta(hours=assign_delay)
        resolved_dt = None
        closed_dt = None
        resolution_hours = None
        satisfaction = None
    elif status == "Pending":
        # Waiting for vendor or user info
        tech = random.choice(tech_id_list)
        assign_delay = random.uniform(0.1, 3.0)
        assigned_dt = created_dt + datetime.timedelta(hours=assign_delay)
        resolved_dt = None
        closed_dt = None
        resolution_hours = None
        satisfaction = None
    else:
        # Resolved or Closed
        tech = random.choice(tech_id_list)
        assign_delay = random.uniform(0.05, 2.5)
        assigned_dt = created_dt + datetime.timedelta(hours=assign_delay)

        # Calculate realistic resolution duration based on priority & category
        # 82% SLA compliance rate realistically
        compliant = (random.random() < 0.82)
        if compliant:
            res_hrs = random.uniform(0.2, sla_target * 0.95)
        else:
            # Breach
            res_hrs = sla_target * random.uniform(1.05, 3.2)

        # Round to 2 decimal places
        res_hrs = round(res_hrs, 2)
        resolved_dt = created_dt + datetime.timedelta(hours=res_hrs)

        if status == "Closed":
            close_delay = random.uniform(1.0, 48.0)
            closed_dt = resolved_dt + datetime.timedelta(hours=close_delay)
        else:
            closed_dt = None

        resolution_hours = res_hrs

        # Voluntary satisfaction rating (1-5), with ~25% non-response
        if random.random() < 0.75:
            # Satisfied if resolved fast, less satisfied if breached
            if res_hrs <= sla_target:
                satisfaction = random.choices([5, 4, 3, 2, 1], weights=[0.55, 0.30, 0.10, 0.03, 0.02])[0]
            else:
                satisfaction = random.choices([5, 4, 3, 2, 1], weights=[0.10, 0.20, 0.30, 0.25, 0.15])[0]
        else:
            satisfaction = None

    tickets.append({
        "ticket_id": t_id,
        "employee_id": emp,
        "department_id": dept,
        "technician_id": tech if tech else "",
        "category_id": cat,
        "priority": priority,
        "status": status,
        "created_at": created_dt.strftime("%Y-%m-%d %H:%M:%S"),
        "assigned_at": assigned_dt.strftime("%Y-%m-%d %H:%M:%S") if assigned_dt else "",
        "resolved_at": resolved_dt.strftime("%Y-%m-%d %H:%M:%S") if resolved_dt else "",
        "closed_at": closed_dt.strftime("%Y-%m-%d %H:%M:%S") if closed_dt else "",
        "sla_target_hours": sla_target,
        "resolution_hours": resolution_hours if resolution_hours is not None else "",
        "satisfaction_rating": satisfaction if satisfaction is not None else "",
        "region": region,
        "source_channel": channel
    })

# Convert to DataFrame
df_tickets = pd.DataFrame(tickets)

# ==============================================================================
# INJECT CONTROLLED DATA QUALITY ANOMALIES (To be cleaned in P6)
# ==============================================================================
print("[INFO] Injecting controlled data quality anomalies...")

# 1. Duplicates: Duplicate 220 random rows (approx 1.5%)
dup_indices = random.sample(range(len(df_tickets)), 220)
df_duplicates = df_tickets.iloc[dup_indices].copy()
df_tickets = pd.concat([df_tickets, df_duplicates], ignore_index=True)
print(f"  -> Injected {len(df_duplicates)} duplicate ticket records.")

# 2. Missing Technician IDs on assigned/resolved tickets (150 rows)
assigned_resolved_mask = df_tickets["status"].isin(["Resolved", "Closed", "Assigned"])
valid_indices = df_tickets[assigned_resolved_mask].index.tolist()
missing_tech_indices = random.sample(valid_indices, 150)
df_tickets.loc[missing_tech_indices, "technician_id"] = ""
print(f"  -> Injected {len(missing_tech_indices)} missing technician IDs.")

# 3. Inconsistent priority values (80 rows)
prio_indices = random.sample(range(len(df_tickets)), 80)
for idx in prio_indices:
    bad_val = random.choice(["CRIT", "Urgent", "low_prio", "MED", "HIGH_PRIO"])
    df_tickets.at[idx, "priority"] = bad_val
print(f"  -> Injected {len(prio_indices)} inconsistent/invalid priority values.")

# 4. Inconsistent Category IDs / spellings (120 rows)
cat_indices = random.sample(range(len(df_tickets)), 120)
for idx in cat_indices:
    bad_cat = random.choice(["cat-01", "CAT_02", "cat03", "Hardware", "Network"])
    df_tickets.at[idx, "category_id"] = bad_cat
print(f"  -> Injected {len(cat_indices)} inconsistent category codes.")

# 5. Inconsistent / Malformed Date Formats (90 rows)
date_indices = random.sample(range(len(df_tickets)), 90)
for idx in date_indices:
    orig_date = df_tickets.at[idx, "created_at"]
    if orig_date:
        dt_obj = datetime.datetime.strptime(orig_date, "%Y-%m-%d %H:%M:%S")
        bad_format = random.choice([
            dt_obj.strftime("%d/%m/%Y %H:%M"),
            dt_obj.strftime("%Y.%m.%d %H:%M:%S"),
            dt_obj.strftime("%m-%d-%Y %I:%M %p")
        ])
        df_tickets.at[idx, "created_at"] = bad_format
print(f"  -> Injected {len(date_indices)} inconsistent date formats in created_at.")

# 6. Negative Resolution Durations (system clock drift / errors) (35 rows)
res_indices = df_tickets[df_tickets["status"].isin(["Resolved", "Closed"])].index.tolist()
neg_indices = random.sample(res_indices, 35)
for idx in neg_indices:
    df_tickets.at[idx, "resolution_hours"] = -round(random.uniform(1.0, 12.0), 2)
print(f"  -> Injected {len(neg_indices)} negative resolution durations.")

# 7. Invalid SLA targets (e.g. -1 or 9999) (25 rows)
sla_bad_indices = random.sample(range(len(df_tickets)), 25)
for idx in sla_bad_indices:
    df_tickets.at[idx, "sla_target_hours"] = random.choice([-5, 9999, 0])
print(f"  -> Injected {len(sla_bad_indices)} invalid SLA targets.")

# 8. Outlier resolution durations (e.g. 500-900 hours) (40 rows)
outlier_indices = random.sample(res_indices, 40)
for idx in outlier_indices:
    df_tickets.at[idx, "resolution_hours"] = round(random.uniform(450.0, 850.0), 2)
print(f"  -> Injected {len(outlier_indices)} extreme outlier resolution durations.")

# Shuffle the final tickets dataset to distribute anomalies naturally
df_tickets = df_tickets.sample(frac=1.0, random_state=RANDOM_SEED).reset_index(drop=True)

# Save tickets.csv
tickets_file = os.path.join(RAW_DATA_DIR, "tickets.csv")
df_tickets.to_csv(tickets_file, index=False)
print(f"[SUCCESS] Final raw tickets dataset: {len(df_tickets)} records -> {tickets_file}")
print("[INFO] Data generation complete!")

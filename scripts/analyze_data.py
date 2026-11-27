"""
IT Help-Desk Statistical Analysis & Visualization Pipeline
Author: Senior Data Analyst & Visualization Specialist
Academic Project: IT Help-Desk Ticket Analysis

This script computes core ITSM KPIs, saves verified results to 'reports/kpis.json',
and renders 8 high-resolution publication-quality charts saved to 'reports/charts/'.
"""

import os
import json
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Set Matplotlib & Seaborn aesthetic defaults
plt.style.use("seaborn-v0_8-whitegrid" if "seaborn-v0_8-whitegrid" in plt.style.available else "default")
plt.rcParams["font.family"] = "sans-serif"
plt.rcParams["font.size"] = 10
plt.rcParams["axes.titlesize"] = 12
plt.rcParams["axes.titleweight"] = "bold"
plt.rcParams["axes.labelsize"] = 10
plt.rcParams["axes.labelweight"] = "bold"
plt.rcParams["figure.dpi"] = 300

# Directory Configuration
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CLEAN_DIR = os.path.join(BASE_DIR, "data", "clean")
REPORTS_DIR = os.path.join(BASE_DIR, "reports")
CHARTS_DIR = os.path.join(REPORTS_DIR, "charts")

os.makedirs(REPORTS_DIR, exist_ok=True)
os.makedirs(CHARTS_DIR, exist_ok=True)

print("=" * 80)
print("IT HELP-DESK STATISTICAL ANALYSIS & VISUALIZATION PIPELINE")
print("=" * 80)

# ==============================================================================
# 1. LOAD CLEANED DATASETS
# ==============================================================================
print("[STEP 1] Loading cleaned datasets from 'data/clean/'...")
df_tickets = pd.read_csv(os.path.join(CLEAN_DIR, "tickets.csv"))
df_employees = pd.read_csv(os.path.join(CLEAN_DIR, "employees.csv"))
df_technicians = pd.read_csv(os.path.join(CLEAN_DIR, "technicians.csv"))
df_departments = pd.read_csv(os.path.join(CLEAN_DIR, "departments.csv"))
df_categories = pd.read_csv(os.path.join(CLEAN_DIR, "categories.csv"))
df_sla_rules = pd.read_csv(os.path.join(CLEAN_DIR, "sla_rules.csv"))

# Parse datetimes
df_tickets["created_at_dt"] = pd.to_datetime(df_tickets["created_at"])
df_tickets["year_month"] = df_tickets["created_at_dt"].dt.to_period("M").astype(str)

# Join category and department names for rich reporting
df_tickets = df_tickets.merge(df_categories[["category_id", "category_name"]], on="category_id", how="left")
df_tickets = df_tickets.merge(df_departments[["department_id", "department_name"]], on="department_id", how="left")
df_tickets = df_tickets.merge(df_technicians[["technician_id", "technician_name", "support_team"]], on="technician_id", how="left")

# Identify resolved and open tickets
resolved_mask = df_tickets["status"].isin(["Resolved", "Closed"])
open_mask = df_tickets["status"].isin(["Open", "Assigned", "Pending"])

# Determine SLA compliance
df_tickets["is_sla_compliant"] = np.nan
df_tickets.loc[resolved_mask, "is_sla_compliant"] = (
    df_tickets.loc[resolved_mask, "resolution_hours"] <= df_tickets.loc[resolved_mask, "sla_target_hours"]
).astype(int)

# ==============================================================================
# 2. CALCULATE 10 CORE ITSM KPIS
# ==============================================================================
print("\n[STEP 2] Computing 10 Core ITSM Key Performance Indicators...")

total_tickets = int(len(df_tickets))
total_resolved_tickets = int(resolved_mask.sum())
total_open_tickets = int(open_mask.sum())

resolved_df = df_tickets[resolved_mask]
avg_resolution_time = float(round(resolved_df["resolution_hours"].mean(), 2))
median_resolution_time = float(round(resolved_df["resolution_hours"].median(), 2))

compliant_count = int((resolved_df["is_sla_compliant"] == 1).sum())
sla_compliance_pct = float(round((compliant_count / total_resolved_tickets) * 100.0, 2))

rated_df = resolved_df[resolved_df["satisfaction_rating"].notna()]
avg_satisfaction_rating = float(round(rated_df["satisfaction_rating"].mean(), 2))

resolution_rate_pct = float(round((total_resolved_tickets / total_tickets) * 100.0, 2))

tickets_by_priority = df_tickets["priority"].value_counts().to_dict()
tickets_by_category = df_tickets["category_name"].value_counts().to_dict()

kpi_data = {
    "project_title": "IT Help-Desk Ticket Analysis",
    "generated_at": pd.Timestamp.now().strftime("%Y-%m-%d %H:%M:%S"),
    "kpis": {
        "1_total_tickets": {
            "value": total_tickets,
            "unit": "tickets",
            "description": "Total volume of unique IT support tickets logged."
        },
        "2_total_resolved_tickets": {
            "value": total_resolved_tickets,
            "unit": "tickets",
            "description": "Total incidents successfully resolved or closed."
        },
        "3_total_open_tickets": {
            "value": total_open_tickets,
            "unit": "tickets",
            "description": "Active unresolved incident backlog (Open, Assigned, Pending)."
        },
        "4_average_resolution_time_hours": {
            "value": avg_resolution_time,
            "unit": "hours",
            "description": "Mean Time to Resolution (MTTR) for resolved incidents."
        },
        "5_median_resolution_time_hours": {
            "value": median_resolution_time,
            "unit": "hours",
            "description": "Median resolution duration, robust against severe outliers."
        },
        "6_sla_compliance_percentage": {
            "value": sla_compliance_pct,
            "unit": "%",
            "description": "Percentage of resolved tickets meeting target SLA resolution hours."
        },
        "7_average_satisfaction_rating": {
            "value": avg_satisfaction_rating,
            "unit": "score (1-5)",
            "description": "Mean Customer Satisfaction (CSAT) rating across rated tickets."
        },
        "8_ticket_resolution_rate_percentage": {
            "value": resolution_rate_pct,
            "unit": "%",
            "description": "Percentage of total logged tickets that have reached resolution."
        },
        "9_tickets_by_priority": {
            "breakdown": tickets_by_priority,
            "unit": "tickets",
            "description": "Distribution of tickets across contractual urgency tiers."
        },
        "10_tickets_by_category": {
            "breakdown": tickets_by_category,
            "unit": "tickets",
            "description": "Distribution of tickets across technical taxonomy categories."
        }
    }
}

kpis_file = os.path.join(REPORTS_DIR, "kpis.json")
with open(kpis_file, "w") as f:
    json.dump(kpi_data, f, indent=4)
print(f"[SUCCESS] Exported KPIs to: {kpis_file}")

# Print KPI Summary Table
print("\n" + "-" * 60)
print(f"{'KPI Name':<35} | {'Value':<20}")
print("-" * 60)
print(f"{'Total Tickets':<35} | {total_tickets:,}")
print(f"{'Total Resolved Tickets':<35} | {total_resolved_tickets:,} ({resolution_rate_pct}%)")
print(f"{'Total Open / Backlog Tickets':<35} | {total_open_tickets:,} ({100-resolution_rate_pct:.1f}%)")
print(f"{'Average Resolution Time (MTTR)':<35} | {avg_resolution_time:.2f} hours")
print(f"{'Median Resolution Time':<35} | {median_resolution_time:.2f} hours")
print(f"{'SLA Compliance Rate':<35} | {sla_compliance_pct:.2f}%")
print(f"{'Average Customer Satisfaction':<35} | {avg_satisfaction_rating:.2f} / 5.00")
print("-" * 60)

# ==============================================================================
# 3. GENERATE HIGH-QUALITY CHARTS
# ==============================================================================
print("\n[STEP 3] Generating 8 publication-grade analytical charts in 'reports/charts/'...")

palette_primary = ["#2563EB", "#3B82F6", "#60A5FA", "#93C5FD", "#BFDBFE", "#DBEAFE"]
palette_status = {"Resolved": "#10B981", "Closed": "#059669", "Assigned": "#F59E0B", "Pending": "#8B5CF6", "Open": "#EF4444"}
palette_prio = {"Critical": "#DC2626", "High": "#EA580C", "Medium": "#F59E0B", "Low": "#10B981"}

# --- CHART 1: Monthly Ticket Creation Trend ---
fig, ax = plt.subplots(figsize=(10, 5))
monthly_counts = df_tickets.groupby("year_month").size()
ax.plot(monthly_counts.index, monthly_counts.values, marker="o", color="#1E40AF", linewidth=2.5, markersize=6)
ax.fill_between(monthly_counts.index, monthly_counts.values, color="#3B82F6", alpha=0.15)
ax.set_title("Monthly IT Help-Desk Ticket Creation Trend (2023 - 2024)", pad=15)
ax.set_xlabel("Year - Month")
ax.set_ylabel("Number of Tickets Logged")
plt.xticks(rotation=45, ha="right")
for i, v in enumerate(monthly_counts.values):
    if i % 2 == 0:  # Annotate alternate points for clarity
        ax.text(i, v + 12, f"{v:,}", ha="center", fontsize=8, weight="semibold")
plt.tight_layout()
chart1_path = os.path.join(CHARTS_DIR, "01_monthly_ticket_trend.png")
fig.savefig(chart1_path)
plt.close(fig)
print(f"  [CHART 1] -> {chart1_path}")

# --- CHART 2: Ticket Distribution by Category ---
fig, ax = plt.subplots(figsize=(9, 5))
cat_series = df_tickets["category_name"].value_counts(ascending=True)
bars = ax.barh(cat_series.index, cat_series.values, color="#2563EB", edgecolor="#1E3A8A", height=0.65)
ax.set_title("Total Ticket Distribution by Incident Category", pad=15)
ax.set_xlabel("Number of Tickets")
ax.set_ylabel("Incident Category")
for bar in bars:
    w = bar.get_width()
    pct = (w / total_tickets) * 100
    ax.text(w + 50, bar.get_y() + bar.get_height()/2, f"{w:,} ({pct:.1f}%)", va="center", fontsize=9, weight="bold")
ax.set_xlim(0, cat_series.max() * 1.18)
plt.tight_layout()
chart2_path = os.path.join(CHARTS_DIR, "02_tickets_by_category.png")
fig.savefig(chart2_path)
plt.close(fig)
print(f"  [CHART 2] -> {chart2_path}")

# --- CHART 3: Ticket Distribution by Priority ---
fig, ax = plt.subplots(figsize=(8, 5))
prio_order = ["Critical", "High", "Medium", "Low"]
prio_counts = df_tickets["priority"].value_counts().reindex(prio_order)
colors = [palette_prio[p] for p in prio_order]
bars = ax.bar(prio_counts.index, prio_counts.values, color=colors, edgecolor="#374151", width=0.55)
ax.set_title("Ticket Distribution Across Priority Tiers", pad=15)
ax.set_xlabel("Priority Level")
ax.set_ylabel("Ticket Count")
for bar in bars:
    h = bar.get_height()
    pct = (h / total_tickets) * 100
    ax.text(bar.get_x() + bar.get_width()/2, h + 80, f"{h:,}\n({pct:.1f}%)", ha="center", fontsize=9, weight="bold")
ax.set_ylim(0, prio_counts.max() * 1.15)
plt.tight_layout()
chart3_path = os.path.join(CHARTS_DIR, "03_tickets_by_priority.png")
fig.savefig(chart3_path)
plt.close(fig)
print(f"  [CHART 3] -> {chart3_path}")

# --- CHART 4: Average Resolution Time by Category ---
fig, ax = plt.subplots(figsize=(9, 5))
cat_mttr = resolved_df.groupby("category_name")["resolution_hours"].mean().sort_values(ascending=True)
bars = ax.barh(cat_mttr.index, cat_mttr.values, color="#0D9488", edgecolor="#115E59", height=0.65)
ax.set_title("Mean Time to Resolution (MTTR) by Category", pad=15)
ax.set_xlabel("Average Resolution Time (Hours)")
ax.set_ylabel("Incident Category")
for bar in bars:
    w = bar.get_width()
    ax.text(w + 0.4, bar.get_y() + bar.get_height()/2, f"{w:.2f} hrs", va="center", fontsize=9, weight="bold")
ax.set_xlim(0, cat_mttr.max() * 1.15)
plt.tight_layout()
chart4_path = os.path.join(CHARTS_DIR, "04_mttr_by_category.png")
fig.savefig(chart4_path)
plt.close(fig)
print(f"  [CHART 4] -> {chart4_path}")

# --- CHART 5: SLA Compliance by Priority ---
fig, ax = plt.subplots(figsize=(8, 5))
sla_prio = resolved_df.groupby("priority")["is_sla_compliant"].mean().reindex(prio_order) * 100
bars = ax.bar(sla_prio.index, sla_prio.values, color=[palette_prio[p] for p in prio_order], width=0.55, edgecolor="#374151")
ax.axhline(80.0, color="#B91C1C", linestyle="--", linewidth=1.5, label="Target SLA Benchmark (80%)")
ax.set_title("SLA Compliance Percentage by Priority Tier", pad=15)
ax.set_xlabel("Priority Tier")
ax.set_ylabel("SLA Compliance Rate (%)")
ax.set_ylim(0, 105)
for bar in bars:
    h = bar.get_height()
    ax.text(bar.get_x() + bar.get_width()/2, h + 2, f"{h:.1f}%", ha="center", fontsize=9, weight="bold")
ax.legend(loc="lower right")
plt.tight_layout()
chart5_path = os.path.join(CHARTS_DIR, "05_sla_compliance_by_priority.png")
fig.savefig(chart5_path)
plt.close(fig)
print(f"  [CHART 5] -> {chart5_path}")

# --- CHART 6: Technician Resolution Performance (Top 10) ---
fig, ax = plt.subplots(figsize=(10, 5))
top_techs = resolved_df["technician_name"].value_counts().head(10).sort_values(ascending=True)
bars = ax.barh(top_techs.index, top_techs.values, color="#6366F1", edgecolor="#4338CA", height=0.65)
ax.set_title("Top 10 Technicians by Resolved Ticket Throughput", pad=15)
ax.set_xlabel("Number of Tickets Resolved")
ax.set_ylabel("Technician Name")
for bar in bars:
    w = bar.get_width()
    ax.text(w + 5, bar.get_y() + bar.get_height()/2, f"{w:,}", va="center", fontsize=9, weight="bold")
ax.set_xlim(0, top_techs.max() * 1.12)
plt.tight_layout()
chart6_path = os.path.join(CHARTS_DIR, "06_top_technicians_performance.png")
fig.savefig(chart6_path)
plt.close(fig)
print(f"  [CHART 6] -> {chart6_path}")

# --- CHART 7: Department-wise Ticket Volume Distribution ---
fig, ax = plt.subplots(figsize=(9, 5))
dept_counts = df_tickets["department_name"].value_counts(ascending=True)
bars = ax.barh(dept_counts.index, dept_counts.values, color="#F97316", edgecolor="#C2410C", height=0.65)
ax.set_title("Ticket Demand Across Corporate Departments", pad=15)
ax.set_xlabel("Total Tickets Raised")
ax.set_ylabel("Department")
for bar in bars:
    w = bar.get_width()
    ax.text(w + 25, bar.get_y() + bar.get_height()/2, f"{w:,}", va="center", fontsize=9, weight="bold")
ax.set_xlim(0, dept_counts.max() * 1.12)
plt.tight_layout()
chart7_path = os.path.join(CHARTS_DIR, "07_department_distribution.png")
fig.savefig(chart7_path)
plt.close(fig)
print(f"  [CHART 7] -> {chart7_path}")

# --- CHART 8: Customer Satisfaction Rating (CSAT) Distribution ---
fig, ax = plt.subplots(figsize=(8, 5))
csat_counts = rated_df["satisfaction_rating"].astype(int).value_counts().sort_index()
colors_csat = ["#EF4444", "#F97316", "#FBBF24", "#34D399", "#10B981"]
bars = ax.bar(csat_counts.index, csat_counts.values, color=colors_csat, edgecolor="#374151", width=0.55)
ax.set_title("Customer Satisfaction (CSAT) Rating Distribution (1 - 5 Scale)", pad=15)
ax.set_xlabel("Rating Score (1=Very Dissatisfied, 5=Very Satisfied)")
ax.set_ylabel("Frequency of Responses")
for bar in bars:
    h = bar.get_height()
    pct = (h / len(rated_df)) * 100
    ax.text(bar.get_x() + bar.get_width()/2, h + 60, f"{h:,}\n({pct:.1f}%)", ha="center", fontsize=9, weight="bold")
ax.set_ylim(0, csat_counts.max() * 1.15)
plt.tight_layout()
chart8_path = os.path.join(CHARTS_DIR, "08_csat_distribution.png")
fig.savefig(chart8_path)
plt.close(fig)
print(f"  [CHART 8] -> {chart8_path}")

print("[SUCCESS] All 8 analytical charts generated and saved successfully!")

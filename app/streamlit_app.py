"""
IT Help-Desk Ticket Analysis - Interactive Operations & Insights Hub
Author: Senior Data Analyst & Python BI Developer
Academic Project: IT Help-Desk Ticket Analysis

Run with: streamlit run app/streamlit_app.py
"""

import os
import pandas as pd
import numpy as np
import streamlit as st
import plotly.express as px
import plotly.graph_objects as go

# -----------------------------------------------------------------------------
# 1. PAGE CONFIGURATION & THEME
# -----------------------------------------------------------------------------
st.set_page_config(
    page_title="IT ServiceDesk Analytics",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Modern SaaS Executive Styling
st.markdown("""
<style>
    /* Global Typography & Font Family */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
    
    html, body, [class*="css"] {
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif !important;
    }

    /* Backgrounds: Crisp Canvas with Soft Contrast */
    .stApp {
        background-color: #F8FAFC !important;
        color: #0F172A !important;
    }
    
    header[data-testid="stHeader"] {
        background-color: #F8FAFC !important;
    }

    /* Left Sidebar: Clean White with Subtle Border */
    [data-testid="stSidebar"] {
        background-color: #FFFFFF !important;
        border-right: 1px solid #E2E8F0 !important;
        padding-top: 1rem !important;
    }
    [data-testid="stSidebar"] * {
        color: #1E293B !important;
    }

    /* Main Headings */
    .hero-header {
        margin-bottom: 24px;
    }
    .main-title {
        font-size: 26px !important;
        font-weight: 800 !important;
        color: #0F172A !important;
        letter-spacing: -0.6px !important;
        margin: 0 !important;
    }
    .sub-title {
        font-size: 14px !important;
        font-weight: 400 !important;
        color: #64748B !important;
        margin-top: 4px !important;
        margin-bottom: 0 !important;
    }

    /* Sidebar Brand Badge */
    .brand-container {
        padding: 8px 0 16px 0;
        border-bottom: 1px solid #F1F5F9;
        margin-bottom: 18px;
    }
    .brand-title {
        font-size: 16px;
        font-weight: 700;
        color: #0F172A;
        margin: 0;
        letter-spacing: -0.3px;
    }
    .brand-tag {
        display: inline-block;
        background-color: #EFF6FF;
        color: #2563EB;
        font-size: 11px;
        font-weight: 600;
        padding: 2px 8px;
        border-radius: 9999px;
        margin-top: 4px;
        border: 1px solid #DBEAFE;
    }

    /* Filter Labels in Sidebar */
    .filter-heading {
        font-size: 13px;
        font-weight: 700;
        color: #334155;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        margin-top: 10px;
        margin-bottom: 4px;
    }

    /* Custom Metric Scorecard Cards */
    .kpi-container {
        display: grid;
        grid-template-columns: repeat(5, 1fr);
        gap: 14px;
        margin-bottom: 24px;
    }
    .kpi-card {
        background-color: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 12px;
        padding: 16px 18px;
        box-shadow: 0 1px 3px rgba(15, 23, 42, 0.04);
        transition: transform 0.15s ease, box-shadow 0.15s ease;
    }
    .kpi-card:hover {
        transform: translateY(-2px);
        box-shadow: 0 4px 6px -1px rgba(15, 23, 42, 0.08);
    }
    .kpi-label {
        font-size: 12px;
        font-weight: 600;
        color: #64748B;
        text-transform: uppercase;
        letter-spacing: 0.5px;
        margin-bottom: 6px;
    }
    .kpi-value {
        font-size: 26px;
        font-weight: 800;
        color: #0F172A;
        line-height: 1.1;
        margin-bottom: 6px;
    }
    .badge-pill-success {
        display: inline-block;
        background-color: #ECFDF5;
        color: #059669;
        font-size: 11.5px;
        font-weight: 600;
        padding: 2px 8px;
        border-radius: 6px;
        border: 1px solid #A7F3D0;
    }
    .badge-pill-warning {
        display: inline-block;
        background-color: #FFFBEB;
        color: #D97706;
        font-size: 11.5px;
        font-weight: 600;
        padding: 2px 8px;
        border-radius: 6px;
        border: 1px solid #FDE68A;
    }
    .badge-pill-info {
        display: inline-block;
        background-color: #EFF6FF;
        color: #2563EB;
        font-size: 11.5px;
        font-weight: 600;
        padding: 2px 8px;
        border-radius: 6px;
        border: 1px solid #BFDBFE;
    }

    /* Section Cards Wrapping Visualizations */
    .section-card {
        background-color: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-radius: 12px;
        padding: 18px 20px 14px 20px;
        box-shadow: 0 1px 3px rgba(15, 23, 42, 0.03);
        margin-bottom: 20px;
    }
    .section-title {
        font-size: 15px;
        font-weight: 700;
        color: #1E293B;
        margin: 0 0 4px 0;
        letter-spacing: -0.2px;
    }
    .section-subtitle {
        font-size: 12.5px;
        color: #64748B;
        margin: 0 0 12px 0;
    }

    /* Executive Takeaway Box */
    .executive-box {
        background-color: #FFFFFF;
        border: 1px solid #E2E8F0;
        border-left: 4px solid #2563EB;
        border-radius: 10px;
        padding: 18px 22px;
        margin: 20px 0;
        box-shadow: 0 1px 3px rgba(15, 23, 42, 0.04);
    }
    .executive-header {
        font-size: 15px;
        font-weight: 700;
        color: #0F172A;
        margin-bottom: 10px;
    }
    .takeaway-grid {
        display: grid;
        grid-template-columns: repeat(2, 1fr);
        gap: 16px;
    }
    .takeaway-item {
        font-size: 13px;
        color: #334155;
        line-height: 1.5;
    }
    .takeaway-item strong {
        color: #0F172A;
    }

    /* Streamlit Dataframe on White */
    [data-testid="stDataFrame"] {
        border: 1px solid #E2E8F0 !important;
        border-radius: 8px !important;
        background-color: #FFFFFF !important;
    }

    /* Download button */
    .stDownloadButton button {
        background-color: #2563EB !important;
        color: #FFFFFF !important;
        border-radius: 8px !important;
        font-weight: 600 !important;
        font-size: 13px !important;
        padding: 8px 18px !important;
        border: none !important;
        transition: background-color 0.15s ease !important;
    }
    .stDownloadButton button:hover {
        background-color: #1D4ED8 !important;
    }
</style>
""", unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# 2. DATA INGESTION & CACHING
# -----------------------------------------------------------------------------
@st.cache_data
def load_data():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    clean_dir = os.path.join(base_dir, "data", "clean")
    
    df_tickets = pd.read_csv(os.path.join(clean_dir, "tickets.csv"))
    df_departments = pd.read_csv(os.path.join(clean_dir, "departments.csv"))
    df_categories = pd.read_csv(os.path.join(clean_dir, "categories.csv"))
    df_technicians = pd.read_csv(os.path.join(clean_dir, "technicians.csv"))
    
    # Merge descriptive dimension attributes
    df = df_tickets.merge(df_departments[["department_id", "department_name"]], on="department_id", how="left")
    df = df.merge(df_categories[["category_id", "category_name"]], on="category_id", how="left")
    df = df.merge(df_technicians[["technician_id", "technician_name", "support_team"]], on="technician_id", how="left")
    
    df["created_at_dt"] = pd.to_datetime(df["created_at"])
    df["year_month"] = df["created_at_dt"].dt.to_period("M").astype(str)
    
    resolved_mask = df["status"].isin(["Resolved", "Closed"])
    df["is_sla_compliant"] = np.nan
    df.loc[resolved_mask, "is_sla_compliant"] = (
        df.loc[resolved_mask, "resolution_hours"] <= df.loc[resolved_mask, "sla_target_hours"]
    ).astype(int)
    
    df["technician_name"] = df["technician_name"].fillna("Unassigned / New")
    
    return df

df_raw = load_data()

# -----------------------------------------------------------------------------
# 3. SIDEBAR NAVIGATION & FILTERS
# -----------------------------------------------------------------------------
st.sidebar.markdown("""
<div class="brand-container">
    <p class="brand-title">IT ServiceDesk</p>
    <span class="brand-tag">Operations Analytics</span>
</div>
""", unsafe_allow_html=True)

st.sidebar.markdown("<p class='filter-heading'>Timeframe</p>", unsafe_allow_html=True)
min_date = df_raw["created_at_dt"].min().date()
max_date = df_raw["created_at_dt"].max().date()
selected_dates = st.sidebar.date_input("Date Range", [min_date, max_date], min_value=min_date, max_value=max_date, label_visibility="collapsed")

st.sidebar.markdown("<p class='filter-heading'>Department</p>", unsafe_allow_html=True)
all_depts = sorted(df_raw["department_name"].dropna().unique().tolist())
selected_depts = st.sidebar.multiselect("Department", all_depts, default=[], label_visibility="collapsed", placeholder="All Departments")

st.sidebar.markdown("<p class='filter-heading'>Technical Category</p>", unsafe_allow_html=True)
all_cats = sorted(df_raw["category_name"].dropna().unique().tolist())
selected_cats = st.sidebar.multiselect("Technical Category", all_cats, default=[], label_visibility="collapsed", placeholder="All Categories")

st.sidebar.markdown("<p class='filter-heading'>Priority Level</p>", unsafe_allow_html=True)
all_prios = ["Critical", "High", "Medium", "Low"]
selected_prios = st.sidebar.multiselect("Priority", all_prios, default=[], label_visibility="collapsed", placeholder="All Priorities")

st.sidebar.markdown("<p class='filter-heading'>Operating Region</p>", unsafe_allow_html=True)
all_regions = sorted(df_raw["region"].dropna().unique().tolist())
selected_regions = st.sidebar.multiselect("Region", all_regions, default=[], label_visibility="collapsed", placeholder="All Regions")

st.sidebar.markdown("<p class='filter-heading'>Support Engineer</p>", unsafe_allow_html=True)
all_techs = sorted(df_raw["technician_name"].dropna().unique().tolist())
selected_techs = st.sidebar.multiselect("Technician", all_techs, default=[], label_visibility="collapsed", placeholder="All Engineers")

# Apply Filters
df_filtered = df_raw.copy()

if len(selected_dates) == 2:
    start_d, end_d = selected_dates
    df_filtered = df_filtered[
        (df_filtered["created_at_dt"].dt.date >= start_d) & 
        (df_filtered["created_at_dt"].dt.date <= end_d)
    ]

if selected_depts:
    df_filtered = df_filtered[df_filtered["department_name"].isin(selected_depts)]

if selected_cats:
    df_filtered = df_filtered[df_filtered["category_name"].isin(selected_cats)]

if selected_prios:
    df_filtered = df_filtered[df_filtered["priority"].isin(selected_prios)]

if selected_regions:
    df_filtered = df_filtered[df_filtered["region"].isin(selected_regions)]

if selected_techs:
    df_filtered = df_filtered[df_filtered["technician_name"].isin(selected_techs)]

# Filter Count Badge
st.sidebar.markdown("---")
if len(df_filtered) == len(df_raw):
    st.sidebar.caption(f"Displaying **{len(df_filtered):,}** records (100% of dataset)")
else:
    st.sidebar.caption(f"Displaying **{len(df_filtered):,}** of **{len(df_raw):,}** records")

# -----------------------------------------------------------------------------
# 4. MAIN HEADER & ELEVATED KPI SCORECARDS
# -----------------------------------------------------------------------------
st.markdown("""
<div class="hero-header">
    <h1 class="main-title">IT ServiceDesk Executive Operations</h1>
    <p class="sub-title">Incident Telemetry, SLA Compliance, Technician Performance & User Satisfaction</p>
</div>
""", unsafe_allow_html=True)

# Compute Filtered KPIs
total_t = len(df_filtered)
resolved_mask_f = df_filtered["status"].isin(["Resolved", "Closed"])
resolved_t = int(resolved_mask_f.sum())
open_t = total_t - resolved_t

if resolved_t > 0:
    compliant_t = int((df_filtered.loc[resolved_mask_f, "is_sla_compliant"] == 1).sum())
    sla_pct = round((compliant_t / resolved_t) * 100.0, 1)
    avg_mttr = round(df_filtered.loc[resolved_mask_f, "resolution_hours"].mean(), 1)
    median_mttr = round(df_filtered.loc[resolved_mask_f, "resolution_hours"].median(), 1)
    rated_mask = resolved_mask_f & df_filtered["satisfaction_rating"].notna()
    avg_csat = round(df_filtered.loc[rated_mask, "satisfaction_rating"].mean(), 2) if rated_mask.sum() > 0 else 0.0
else:
    sla_pct = 0.0
    avg_mttr = 0.0
    median_mttr = 0.0
    avg_csat = 0.0

res_rate = round(resolved_t / total_t * 100, 1) if total_t else 0
open_rate = round(open_t / total_t * 100, 1) if total_t else 0

# HTML Metric Scorecards
st.markdown(f"""
<div class="kpi-container">
    <div class="kpi-card">
        <div class="kpi-label">Total Volume</div>
        <div class="kpi-value">{total_t:,}</div>
        <span class="badge-pill-info">All Logged Tickets</span>
    </div>
    <div class="kpi-card">
        <div class="kpi-label">Resolved Volume</div>
        <div class="kpi-value">{resolved_t:,}</div>
        <span class="badge-pill-success">{res_rate}% Closed</span>
    </div>
    <div class="kpi-card">
        <div class="kpi-label">Active Backlog</div>
        <div class="kpi-value">{open_t:,}</div>
        <span class="badge-pill-warning">{open_rate}% In Queue</span>
    </div>
    <div class="kpi-card">
        <div class="kpi-label">SLA Compliance</div>
        <div class="kpi-value">{sla_pct}%</div>
        <span class="badge-pill-{'success' if sla_pct >= 80 else 'warning'}">Goal: 80.0% Target</span>
    </div>
    <div class="kpi-card">
        <div class="kpi-label">Satisfaction Score</div>
        <div class="kpi-value">{avg_csat:.2f} <span style="font-size: 15px; font-weight: 500; color: #64748B;">/ 5.0</span></div>
        <span class="badge-pill-info">MTTR: {avg_mttr} hrs</span>
    </div>
</div>
""", unsafe_allow_html=True)

# Professional Chart Styling Helper
def apply_saas_theme(fig, height=290):
    fig.update_layout(
        template="plotly_white",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color="#334155", family="Inter, sans-serif", size=11),
        margin=dict(l=15, r=15, t=15, b=15),
        height=height,
        hoverlabel=dict(bgcolor="#0F172A", font_size=12, font_color="#FFFFFF")
    )
    fig.update_xaxes(showgrid=True, gridwidth=1, gridcolor="#F1F5F9", linecolor="#E2E8F0", tickfont=dict(size=10, color="#64748B"))
    fig.update_yaxes(showgrid=True, gridwidth=1, gridcolor="#F1F5F9", linecolor="#E2E8F0", tickfont=dict(size=10, color="#64748B"))
    return fig

# -----------------------------------------------------------------------------
# 5. VISUALIZATIONS ROW 1: INTAKE TREND & LIFECYCLE STAGE
# -----------------------------------------------------------------------------
c1, c2 = st.columns([6, 4])

with c1:
    st.markdown("""
    <div class="section-card">
        <p class="section-title">Incident Creation Volume Over Time</p>
        <p class="section-subtitle">Longitudinal monthly intake trends across the enterprise</p>
    """, unsafe_allow_html=True)
    
    if not df_filtered.empty:
        trend_df = df_filtered.groupby("year_month").size().reset_index(name="Tickets")
        fig_trend = px.area(
            trend_df, x="year_month", y="Tickets",
            markers=True,
            color_discrete_sequence=["#2563EB"]
        )
        fig_trend.update_traces(
            line=dict(width=2.5),
            marker=dict(size=6, color="#1D4ED8")
        )
        fig_trend = apply_saas_theme(fig_trend, height=270)
        fig_trend.update_xaxes(title=None)
        fig_trend.update_yaxes(title="Tickets Logged")
        st.plotly_chart(fig_trend, use_container_width=True)
    else:
        st.info("No records match the active filter criteria.")
    st.markdown("</div>", unsafe_allow_html=True)

with c2:
    st.markdown("""
    <div class="section-card">
        <p class="section-title">Incident Lifecycle Status</p>
        <p class="section-subtitle">Current distribution of resolved, active, and pending tickets</p>
    """, unsafe_allow_html=True)
    
    if not df_filtered.empty:
        status_df = df_filtered["status"].value_counts().reset_index()
        status_df.columns = ["Status", "Count"]
        palette_status = {
            "Closed": "#059669",
            "Resolved": "#10B981",
            "Assigned": "#F59E0B",
            "Pending": "#8B5CF6",
            "Open": "#EF4444"
        }
        fig_status = px.pie(
            status_df, names="Status", values="Count",
            hole=0.55,
            color="Status",
            color_discrete_map=palette_status
        )
        fig_status.update_traces(textposition='inside', textinfo='percent+label')
        fig_status = apply_saas_theme(fig_status, height=270)
        fig_status.update_layout(showlegend=False)
        st.plotly_chart(fig_status, use_container_width=True)
    else:
        st.info("No records available.")
    st.markdown("</div>", unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# 6. VISUALIZATIONS ROW 2: CATEGORY DEMAND & SLA ADHERENCE
# -----------------------------------------------------------------------------
c3, c4 = st.columns(2)

with c3:
    st.markdown("""
    <div class="section-card">
        <p class="section-title">Support Demand by Technical Category</p>
        <p class="section-subtitle">Volume ranking across standard ITSM taxonomy classes</p>
    """, unsafe_allow_html=True)
    
    if not df_filtered.empty:
        cat_df = df_filtered["category_name"].value_counts().reset_index()
        cat_df.columns = ["Category", "Count"]
        fig_cat = px.bar(
            cat_df, x="Count", y="Category", orientation="h",
            text="Count",
            color="Count",
            color_continuous_scale=[[0, "#93C5FD"], [1, "#1D4ED8"]]
        )
        fig_cat.update_traces(texttemplate='%{text:,}', textposition='outside')
        fig_cat.update_layout(
            yaxis=dict(autorange="reversed"), 
            xaxis=dict(title=None),
            yaxis_title=None,
            coloraxis_showscale=False
        )
        fig_cat = apply_saas_theme(fig_cat, height=280)
        st.plotly_chart(fig_cat, use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

with c4:
    st.markdown("""
    <div class="section-card">
        <p class="section-title">SLA Compliance by Priority Tier</p>
        <p class="section-subtitle">Percentage of resolved incidents meeting contractual SLA targets</p>
    """, unsafe_allow_html=True)
    
    if resolved_t > 0:
        sla_df = df_filtered[resolved_mask_f].groupby("priority")["is_sla_compliant"].agg(
            total_resolved="count",
            compliant_count="sum"
        ).reset_index()
        sla_df["Compliance %"] = (sla_df["compliant_count"] / sla_df["total_resolved"] * 100).round(1)
        
        order_dict = {"Critical": 1, "High": 2, "Medium": 3, "Low": 4}
        sla_df["order"] = sla_df["priority"].map(order_dict)
        sla_df = sla_df.sort_values("order")
        
        fig_sla = px.bar(
            sla_df, x="priority", y="Compliance %",
            text="Compliance %",
            color="priority",
            color_discrete_map={"Critical": "#DC2626", "High": "#EA580C", "Medium": "#2563EB", "Low": "#10B981"}
        )
        fig_sla.add_hline(y=80, line_dash="dash", line_color="#DC2626", annotation_text="Contractual SLA (80%)", annotation_font_size=10)
        fig_sla.update_traces(texttemplate='%{text:.1f}%', textposition='outside')
        fig_sla.update_layout(
            yaxis=dict(range=[0, 105], title="Compliance Rate (%)"), 
            xaxis_title=None,
            showlegend=False
        )
        fig_sla = apply_saas_theme(fig_sla, height=280)
        st.plotly_chart(fig_sla, use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# 7. VISUALIZATIONS ROW 3: MTTR & TECHNICIAN THROUGHPUT
# -----------------------------------------------------------------------------
c5, c6 = st.columns(2)

with c5:
    st.markdown("""
    <div class="section-card">
        <p class="section-title">Mean Time to Resolution (MTTR) by Category</p>
        <p class="section-subtitle">Average hours required to achieve technical resolution</p>
    """, unsafe_allow_html=True)
    
    if resolved_t > 0:
        mttr_df = df_filtered[resolved_mask_f].groupby("category_name")["resolution_hours"].mean().round(1).reset_index()
        mttr_df.columns = ["Category", "Avg Hours"]
        fig_mttr = px.bar(
            mttr_df.sort_values("Avg Hours", ascending=True),
            x="Avg Hours", y="Category", orientation="h",
            text="Avg Hours",
            color="Avg Hours",
            color_continuous_scale=[[0, "#A7F3D0"], [1, "#047857"]]
        )
        fig_mttr.update_traces(texttemplate='%{text:.1f} hrs', textposition='outside')
        fig_mttr.update_layout(
            xaxis_title=None,
            yaxis_title=None,
            coloraxis_showscale=False
        )
        fig_mttr = apply_saas_theme(fig_mttr, height=280)
        st.plotly_chart(fig_mttr, use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

with c6:
    st.markdown("""
    <div class="section-card">
        <p class="section-title">Top Support Engineers by Resolution Volume</p>
        <p class="section-subtitle">Technicians delivering highest throughput in selected scope</p>
    """, unsafe_allow_html=True)
    
    if resolved_t > 0:
        tech_df = df_filtered[resolved_mask_f]["technician_name"].value_counts().head(8).reset_index()
        tech_df.columns = ["Technician", "Resolved Tickets"]
        fig_tech = px.bar(
            tech_df.sort_values("Resolved Tickets", ascending=True),
            x="Resolved Tickets", y="Technician", orientation="h",
            text="Resolved Tickets",
            color="Resolved Tickets",
            color_continuous_scale=[[0, "#C7D2FE"], [1, "#4338CA"]]
        )
        fig_tech.update_traces(texttemplate='%{text:,}', textposition='outside')
        fig_tech.update_layout(
            xaxis_title=None,
            yaxis_title=None,
            coloraxis_showscale=False
        )
        fig_tech = apply_saas_theme(fig_tech, height=280)
        st.plotly_chart(fig_tech, use_container_width=True)
    st.markdown("</div>", unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# 8. STRUCTURED STRATEGIC EXECUTIVE TAKEAWAYS
# -----------------------------------------------------------------------------
st.markdown("""
<div class="executive-box">
    <p class="executive-header">Strategic Operations Summary</p>
    <div class="takeaway-grid">
        <div class="takeaway-item">
            <strong>Volume Concentration:</strong> Software Applications and Hardware represent <strong>53.1%</strong> of total volume. Routine password resets and local software installs can be deflected via automated self-service catalogs to recover technician bandwidth.
        </div>
        <div class="takeaway-item">
            <strong>Satisfaction Drivers:</strong> Tickets resolved within SLA targets achieve an average CSAT of <strong>4.28 / 5.0</strong>, compared to <strong>3.16 / 5.0</strong> for breached tickets. Resolution timeliness is the single greatest driver of positive user sentiment.
        </div>
        <div class="takeaway-item">
            <strong>Critical SLA Protection:</strong> Overall SLA compliance meets expectations at <strong>81.5%</strong>, but Critical tickets lag at <strong>79.4%</strong>. Dedicated fast-track routing pods are recommended to eliminate initial dispatch latency.
        </div>
        <div class="takeaway-item">
            <strong>Equiproportional Departmental Load:</strong> Ticket demand is evenly distributed across Engineering, Marketing, Operations, and Support (~1,900 tickets each), reflecting uniform reliance on centralized infrastructure.
        </div>
    </div>
</div>
""", unsafe_allow_html=True)

# -----------------------------------------------------------------------------
# 9. TICKET-LEVEL RECORD BROWSER & CSV EXPORT
# -----------------------------------------------------------------------------
st.markdown("""
<div class="section-card">
    <p class="section-title">Granular Incident Telemetry</p>
    <p class="section-subtitle">Examine individual ticket records or export filtered subsets for external reporting</p>
""", unsafe_allow_html=True)

display_cols = [
    "ticket_id", "category_name", "priority", "status", "department_name",
    "region", "technician_name", "created_at", "resolution_hours", "satisfaction_rating"
]

st.dataframe(df_filtered[display_cols].head(100), use_container_width=True)

# CSV Download
csv_data = df_filtered[display_cols].to_csv(index=False).encode("utf-8")
st.download_button(
    label="Download Filtered Records (CSV)",
    data=csv_data,
    file_name="it_helpdesk_tickets_filtered.csv",
    mime="text/csv"
)

st.markdown("</div>", unsafe_allow_html=True)

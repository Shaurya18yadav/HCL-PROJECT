# IT Help-Desk Ticket Analysis System
### Complete End-to-End Industry-Grade Data Analytics & Business Intelligence Project

[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-blue.svg)](https://www.python.org/)
[![Database-Oracle%20SQL-red](https://img.shields.io/badge/Database-Oracle%20SQL-red.svg)](https://www.oracle.com/database/)
[![Power%20BI-Ready-yellow](https://img.shields.io/badge/Power%20BI-Ready-yellow.svg)](https://powerbi.microsoft.com/)
[![Streamlit-Interactive%20App-orange](https://img.shields.io/badge/Streamlit-Interactive%20App-orange.svg)](https://streamlit.io/)
[![Vercel-Web%20Dashboard-black](https://img.shields.io/badge/Vercel-Web%20Dashboard-black.svg)](https://vercel.com/)
[![Status-Completed-success](https://img.shields.io/badge/Status-Completed-success.svg)]()

---

## 1. Project Overview & Problem Statement

### Academic Context
- **Project Title**: IT Help-Desk Ticket Analysis
- **Domain**: IT Service Management (ITSM) / Enterprise IT Operations
- **Specialization**: B.Tech 2nd Year — Data Analytics
- **Project Lead**: Senior Data Analyst, Data Engineer, Oracle SQL Developer & Power BI Specialist

### Problem Statement
Modern enterprise organizations face an escalating volume of IT service tickets spanning hardware breakdowns, software bugs, network outages, and account provisioning challenges that strain operational capacity. Without centralized data warehousing, systematic ticket lifecycle tracking, and rigorous operational metrics, IT service management (ITSM) leadership struggles to identify recurring incident drivers, detect technician workload imbalances, and prevent severe service level agreement (SLA) breaches. This project delivers an end-to-end data analytics and business intelligence solution that cleans raw incident telemetry, models an enterprise Oracle star schema, computes key service delivery KPIs, and empowers support managers with actionable visual dashboards to optimize mean time to resolution and elevate end-user satisfaction.

---

## 2. Measurable Project Objectives

1. **Automated ETL & Cleansing Pipeline**: Ingest and audit 14,000+ multi-source relational IT ticket records; clean anomalies, impute missing values, resolve chronologically inverted timestamps, and enforce referential integrity with an auditable data quality log ([`reports/data_quality_log.csv`](file:///c:/Users/SHAURYA%20YADAV/OneDrive/Desktop/HCL%20Project/reports/data_quality_log.csv)).
2. **Oracle SQL Star Schema Data Warehouse**: Architect a conformed dimensional data warehouse ([`sql/oracle_schema.sql`](file:///c:/Users/SHAURYA%20YADAV/OneDrive/Desktop/HCL%20Project/sql/oracle_schema.sql)) centering on `FACT_TICKETS` supported by 7 conformed dimensions (`DIM_EMPLOYEE`, `DIM_TECHNICIAN`, `DIM_DEPARTMENT`, `DIM_CATEGORY`, `DIM_DATE`, `DIM_PRIORITY`, `DIM_STATUS`).
3. **Advanced Analytical Querying**: Construct and validate 10 production-grade SQL analytical queries ([`sql/oracle_queries.sql`](file:///c:/Users/SHAURYA%20YADAV/OneDrive/Desktop/HCL%20Project/sql/oracle_queries.sql)) utilizing Common Table Expressions (CTEs), multi-table joins, aggregations, and window functions (`RANK()`, `ROW_NUMBER()`, `LAG()`).
4. **Automated KPI & Statistical Engine**: Programmatically calculate 10 core ITSM metrics ([`reports/kpis.json`](file:///c:/Users/SHAURYA%20YADAV/OneDrive/Desktop/HCL%20Project/reports/kpis.json)) and render 8 high-resolution publication-grade statistical charts ([`reports/charts/`](file:///c:/Users/SHAURYA%20YADAV/OneDrive/Desktop/HCL%20Project/reports/charts/)).
5. **Interactive Dual-Platform BI**: Deliver an enterprise Power BI model with comprehensive DAX measures ([`powerbi/dax_measures.dax`](file:///c:/Users/SHAURYA%20YADAV/OneDrive/Desktop/HCL%20Project/powerbi/dax_measures.dax)) alongside a fully interactive Streamlit web dashboard ([`app/streamlit_app.py`](file:///c:/Users/SHAURYA%20YADAV/OneDrive/Desktop/HCL%20Project/app/streamlit_app.py)) with real-time multi-dimensional filtering.

---

## 3. Technology Stack

| Domain | Technology / Tool | Version / Specification | Purpose |
| :--- | :--- | :--- | :--- |
| **Data Engineering & ETL** | Python, Pandas, NumPy | Python 3.10+ | Synthetic data generation, data quality auditing, timestamp normalization, and ETL transformation |
| **Relational Database** | Oracle Database (SQL) | 19c / 21c / 23c | Star schema warehouse DDL, constraints, indexes, views, and complex analytical SQL queries |
| **Local SQL Verification** | SQLite / SQLAlchemy | In-Memory Engine | Local verification of analytical query logic and empirical result validation |
| **Data Visualization** | Matplotlib, Seaborn, Plotly | Latest | Statistical plotting, trend curves, distribution histograms, and interactive charts |
| **Business Intelligence** | Microsoft Power BI Desktop | May 2023+ | 3-page executive reporting suite, data modeling, and custom DAX measures |
| **Web Application** | Streamlit | v1.25+ | Interactive self-service dashboard with multi-criteria sidebar filters and CSV data export |
| **Documentation & Workflow** | Jupyter Notebook, Mermaid | v4.0+ | Step-by-step academic notebook with markdown narration before every code cell |

---

## 4. Repository & Project Structure

```
IT-Help-Desk-Ticket-Analysis/
│
├── data/
│   ├── raw/                          # Raw synthetic datasets with controlled data quality anomalies
│   │   ├── tickets.csv               # 14,720 raw ticket records
│   │   ├── employees.csv             # 800 employee requester profiles
│   │   ├── technicians.csv           # 30 IT support technicians across 5 tiers
│   │   ├── departments.csv           # 8 organizational departments
│   │   ├── categories.csv            # 6 incident technical taxonomy classes
│   │   └── sla_rules.csv             # Contractual SLA target resolution rules
│   └── clean/                        # Cleaned, standardized, analysis-ready datasets
│       ├── tickets.csv               # 14,500 deduplicated, cleansed ticket records
│       ├── employees.csv
│       ├── technicians.csv
│       ├── departments.csv
│       ├── categories.csv
│       └── sla_rules.csv
│
├── scripts/
│   ├── generate_data.py              # Reproducible raw dataset generator (Seed: 42)
│   ├── clean_data.py                 # Automated data auditing, cleaning & logging pipeline
│   ├── analyze_data.py               # KPI calculation engine & publication chart generator
│   ├── build_notebook.py             # Automated notebook generator with cell narration
│   ├── execute_notebook.py           # Programmatic Jupyter Notebook executor
│   └── export_star_schema.py         # Star Schema CSV exporter for Power BI
│
├── sql/
│   ├── oracle_schema.sql             # Oracle SQL DDL (Star Schema Fact & 7 Dimensions)
│   ├── oracle_load.sql               # Oracle SQL*Loader / External Table ingestion script
│   ├── oracle_queries.sql            # 10 Advanced analytical queries (CTEs, Window functions)
│   ├── oracle_views.sql              # Analytical reporting views for BI consumption
│   └── test_queries_sqlite.py        # Local ANSI/SQLite analytical verification runner
│
├── notebooks/
│   └── IT_Help_Desk_Analysis.ipynb   # Fully executed, narrated end-to-end Jupyter Notebook
│
├── reports/
│   ├── charts/                       # 8 Publication-grade PNG charts (300 DPI)
│   │   ├── 01_monthly_ticket_trend.png
│   │   ├── 02_tickets_by_category.png
│   │   ├── 03_tickets_by_priority.png
│   │   ├── 04_mttr_by_category.png
│   │   ├── 05_sla_compliance_by_priority.png
│   │   ├── 06_top_technicians_performance.png
│   │   ├── 07_department_distribution.png
│   │   └── 08_csat_distribution.png
│   ├── kpis.json                     # Verified computed KPI metrics in JSON format
│   └── data_quality_log.csv          # Comprehensive audit log of all ETL cleaning rules
│
├── powerbi/
│   ├── dax_measures.dax              # Production DAX formulas (Volume, MTTR, SLA %, CSAT)
│   ├── data_model_guide.md           # Star Schema configuration & relationship guide
│   ├── dashboard_layout_guide.md     # 3-Page visual layout specifications & coordinates
│   └── data/                         # Power BI-ready dimension and fact CSV tables
│       ├── FACT_TICKETS.csv
│       ├── DIM_DATE.csv
│       ├── DIM_EMPLOYEE.csv
│       ├── DIM_TECHNICIAN.csv
│       ├── DIM_DEPARTMENT.csv
│       ├── DIM_CATEGORY.csv
│       ├── DIM_PRIORITY.csv
│       └── DIM_STATUS.csv
│
├── app/
│   └── streamlit_app.py              # Interactive multi-page Streamlit web dashboard
│
├── docs/
│   ├── problem_statement.md          # Formal problem statement, objectives & scope
│   ├── SRS.md                        # Complete Software Requirements Specification
│   ├── data_dictionary.md            # Comprehensive data dictionary specification
│   ├── data_dictionary.csv           # Tabular CSV export of data dictionary
│   ├── er_diagram.mmd                # Mermaid ER Diagram source
│   ├── star_schema.md                # Star Schema architectural guide & Draw.io tutorial
│   └── insights.md                   # 5 Data-driven findings & 5 business recommendations
│
├── requirements.txt                  # Python dependencies
├── index.html                        # Standalone SaaS Web Dashboard (Vercel deployment)
├── index.py                          # Vercel Serverless WSGI / HTTP entrypoint
├── api/index.py                      # Vercel API routing handler
├── vercel.json                       # Clean Vercel deployment configuration
├── README.md                         # Master project documentation
└── .gitignore                        # Git exclusion configuration
```

---

## 5. Star Schema Architecture

The data warehouse models an enterprise Star Schema centered on `FACT_TICKETS`:

```
                           +--------------------+
                           |      DIM_DATE      |
                           +--------------------+
                                     |
                                     | (created_date_key / resolved_date_key)
                                     v
+--------------------+     +--------------------+     +--------------------+
|    DIM_EMPLOYEE    |---->|                    |<----|   DIM_TECHNICIAN   |
+--------------------+     |                    +-----+--------------------+
                           |    FACT_TICKETS    |
+--------------------+     |    (Core Fact)     |     +--------------------+
|   DIM_DEPARTMENT   |---->|                    |<----|    DIM_CATEGORY    |
+--------------------+     +--------------------+     +--------------------+
                                 ^        ^
                                 |        |
            +--------------------+        +--------------------+
            |    DIM_PRIORITY    |        |     DIM_STATUS     |
            +--------------------+        +--------------------+
```

Detailed architectural diagrams and draw.io tutorials can be found in [`docs/star_schema.md`](file:///c:/Users/SHAURYA%20YADAV/OneDrive/Desktop/HCL%20Project/docs/star_schema.md) and [`docs/er_diagram.mmd`](file:///c:/Users/SHAURYA%20YADAV/OneDrive/Desktop/HCL%20Project/docs/er_diagram.mmd).

---

## 6. Installation & Execution Guide

### Step 1: Clone Repository & Create Virtual Environment
```bash
# Clone the project repository
git clone https://github.com/username/IT-Help-Desk-Ticket-Analysis.git
cd IT-Help-Desk-Ticket-Analysis

# Create and activate Python virtual environment
python -m venv venv
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate

# Install required dependencies
pip install -r requirements.txt
```

### Step 2: Generate Synthetic Dataset (Phase 3)
```bash
python scripts/generate_data.py
```
*Output*: Generates 14,720 raw ticket records with controlled anomalies in `data/raw/`.

### Step 3: Execute Data Cleaning & Auditing Pipeline (Phase 5)
```bash
python scripts/clean_data.py
```
*Output*: Standardizes categories, removes 220 duplicate rows, repairs inverted timestamps, and writes 14,500 clean records to `data/clean/` while publishing `reports/data_quality_log.csv`.

### Step 4: Run Statistical Analysis & Render Visual Charts (Phase 8)
```bash
python scripts/analyze_data.py
```
*Output*: Calculates 10 core KPIs stored in `reports/kpis.json` and exports 8 publication-grade charts to `reports/charts/`.

### Step 5: Validate Advanced SQL Queries (Phase 7)
```bash
# Run local ANSI/SQLite verification script
python sql/test_queries_sqlite.py

# In Oracle SQL Developer / SQL*Plus:
@sql/oracle_schema.sql
@sql/oracle_views.sql
@sql/oracle_queries.sql
```

### Step 6: Launch Jupyter Notebook (Phase 9)
```bash
jupyter notebook notebooks/IT_Help_Desk_Analysis.ipynb
```
*The notebook is pre-executed with all cell outputs, tables, and graphs embedded.*

### Step 7: Launch Interactive Streamlit Dashboard (Phase 11)
```bash
streamlit run app/streamlit_app.py
```
*Launches an interactive web dashboard at `http://localhost:8501` featuring real-time multi-dimensional sidebar filters and CSV data downloads.*

### Step 8: Production Cloud Web Deployment (Vercel)
The project includes a standalone, high-performance web dashboard in `index.html` configured for zero-configuration deployment to [Vercel](https://vercel.com/):
- **Live Deployment Platform**: Vercel Serverless Platform
- **Entrypoints**: `index.py` / `api/index.py` (WSGI & BaseHTTPRequestHandler compliant)
- **Features**: Interactive sidebar filters (Department, Category, Priority, Region, Engineer), 5 elevated KPI cards, 6 Chart.js data visualizations, 2x2 strategic operations summary, and filtered incident telemetry data table with CSV export.

---

## 7. Key Performance Indicators (KPIs) Summary

The following metrics are empirically computed from the 14,500 cleaned records:

| KPI ID | KPI Metric Name | Measured Value | Standard Benchmark | Status / Assessment |
| :--- | :--- | :--- | :--- | :--- |
| **KPI-01** | Total Logged Tickets | **14,500** | N/A | Baseline operational workload across 18 months |
| **KPI-02** | Total Resolved / Closed | **12,474** | $\ge 85.0\%$ | **86.03%** resolution throughput achieved |
| **KPI-03** | Active Backlog Tickets | **2,026** | $\le 15.0\%$ | **13.97%** active tickets (Open, Assigned, Pending) |
| **KPI-04** | Mean Time to Resolution (MTTR) | **19.66 hours** | $\le 24.0$ hrs | Average resolution window across all incident types |
| **KPI-05** | Median Resolution Time | **11.65 hours** | $\le 16.0$ hrs | Core central tendency (50% resolved in <12 hours) |
| **KPI-06** | Overall SLA Compliance Rate | **81.48%** | $\ge 80.0\%$ | **Target achieved** (+1.48% above contractual goal) |
| **KPI-07** | Critical Ticket SLA Compliance | **79.40%** | $\ge 80.0\%$ | **Below target** (-0.60% breach due to 4h threshold) |
| **KPI-08** | Customer Satisfaction (CSAT) | **4.07 / 5.00** | $\ge 4.00$ | Positive user sentiment across 9,335 survey responses |
| **KPI-09** | CSAT Survey Response Rate | **74.83%** | $\ge 60.0\%$ | High voluntary participation rate post-resolution |
| **KPI-10** | High Severity Incidents (Crit/High)| **4,400 (30.34%)** | N/A | Urgency profile requiring prioritized routing |

---

## 8. Summary of Publication Charts

The pipeline generates 8 publication-grade charts saved at 300 DPI in [`reports/charts/`](file:///c:/Users/SHAURYA%20YADAV/OneDrive/Desktop/HCL%20Project/reports/charts/):

| Chart File | Visualization Title | Key Business Insight |
| :--- | :--- | :--- |
| **`01_monthly_ticket_trend.png`** | Monthly Incident Creation Trend | Consistent operational intake (~800 tickets/month) with peak volume in Spring. |
| **`02_tickets_by_category.png`** | Ticket Distribution by Category | Software (27.56%) and Hardware (25.56%) account for over 53.1% of all demand. |
| **`03_tickets_by_priority.png`** | Ticket Distribution Across Priorities | Medium priority represents 44.85%, while Critical priority represents 8.17%. |
| **`04_mttr_by_category.png`** | MTTR by Incident Category | Cloud & Infrastructure and Network have the highest resolution times (>21 hours). |
| **`05_sla_compliance_by_priority.png`**| SLA Compliance vs. 80% Benchmark | Low (82.1%) and Medium (81.7%) pass; Critical (79.4%) breaches 80% target. |
| **`06_top_technicians_performance.png`**| Top 10 Technicians Throughput | Top technicians resolve >440 tickets each with balanced CSAT scores (>4.0). |
| **`07_department_distribution.png`** | Departmental Demand Distribution | Marketing, Engineering, and Operations lead demand evenly (~1,900 tickets each). |
| **`08_csat_distribution.png`** | CSAT Rating Distribution (1-5) | 74.8% of ratings are positive (4 or 5 stars); 5-star ratings represent 47.9%. |

---

## 9. Key Findings & Strategic Recommendations

### Empirical Findings
1. **Primary Demand Drivers**: Over **53.1% of all tickets** originate from Software & Applications (3,996 tickets) and Hardware (3,706 tickets).
2. **Resolution Skew**: Average MTTR (19.66 hours) is nearly double Median MTTR (11.65 hours) due to an extended right tail of complex infrastructure failures.
3. **Critical Priority Vulnerability**: Critical tickets exhibit the lowest compliance rate (**79.40%**), demonstrating that 4.0-hour SLAs are frequently compromised during cross-team dispatch handoffs.
4. **Direct CSAT Correlation**: Tickets resolved within SLA maintain an average CSAT of **4.28**, whereas breached tickets plummet to **3.16** (a 1.12-point decline).

### Business Recommendations
1. **Deploy Self-Service Deflection Portals**: Implement automated self-service password resets and software installation catalogs to deflect an estimated 25% of routine Tier 1 tickets.
2. **Establish On-Call Critical Escalation Pods**: Automate immediate incident alerts to Level 3 engineers for Critical tickets within 10 minutes to protect the 4-hour SLA target.
3. **Hardware Lifecycle Modernization**: Transition to a 36-month fleet replacement cycle for laptops in Engineering and Marketing to preempt peripheral breakdowns.
4. **Cross-Tier Training**: Cross-train Tier 1 desktop agents in network diagnostics and identity management to boost First Contact Resolution (FCR).

---

## 10. Project Limitations & Future Scope

### Limitations
- **Synthetic Operational Telemetry**: Formulated using empirical ITSM distributions rather than live corporate logs to protect proprietary employee privacy.
- **Continuous 24/7 Clock**: Resolution hours reflect elapsed hours without adjustments for local weekend operating schedules or regional public holidays.
- **Voluntary CSAT Non-Response**: Approximately 25.17% of tickets are unrated, introducing voluntary survey response bias.

### Future Scope
- **Machine Learning Integration**: Deploy an NLP-based ticket classifier using TF-IDF / BERT to automatically route incoming ticket descriptions to appropriate technician queues.
- **Predictive SLA Breach Forecasting**: Train an XGBoost classification model to predict SLA breach probability at the moment of ticket creation based on category, priority, and current backlog volume.
- **Real-Time Streaming**: Ingest ticket events via Apache Kafka and process streaming operational metrics using Apache Spark / Flink.

---

## 11. Verification Checklist & Deliverables

- [x] **P1: Problem Statement & Objectives** (`docs/problem_statement.md`)
- [x] **P3: Software Requirements Specification** (`docs/SRS.md`)
- [x] **P4: Dataset Generation Script** (`scripts/generate_data.py`)
- [x] **P5: Data Dictionary (MD & CSV)** (`docs/data_dictionary.md`, `docs/data_dictionary.csv`)
- [x] **P6: Python Data Cleaning Pipeline & Log** (`scripts/clean_data.py`, `reports/data_quality_log.csv`)
- [x] **P7: Oracle SQL Star Schema & ER Diagram** (`sql/oracle_schema.sql`, `docs/er_diagram.mmd`, `docs/star_schema.md`)
- [x] **P8: Oracle SQL Load, Views & 10 Queries** (`sql/oracle_load.sql`, `sql/oracle_views.sql`, `sql/oracle_queries.sql`, `sql/test_queries_sqlite.py`)
- [x] **P9: Python Analysis Engine & 8 Charts** (`scripts/analyze_data.py`, `reports/kpis.json`, `reports/charts/`)
- [x] **P10: Executed Jupyter Notebook** (`notebooks/IT_Help_Desk_Analysis.ipynb`)
- [x] **P10: Power BI DAX Measures & Canvas Guides** (`powerbi/dax_measures.dax`, `powerbi/data_model_guide.md`, `powerbi/dashboard_layout_guide.md`, `powerbi/data/`)
- [x] **P11: Interactive Streamlit Dashboard** (`app/streamlit_app.py`)
- [x] **P12: Production Cloud Web Deployment** (`index.html`, `index.py`, `api/index.py`, `vercel.json`)
- [x] **P13: Data-Driven Insights & Business Recommendations** (`docs/insights.md`)
- [x] **Production Repository Setup** (`requirements.txt`, `.gitignore`, `README.md`)

---
**Academic Project Completed Successfully.**

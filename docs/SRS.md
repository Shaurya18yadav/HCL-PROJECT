# Software Requirements Specification (SRS)
## IT Help-Desk Ticket Analysis System

---

## 1. Introduction

### 1.1 Purpose
This Software Requirements Specification (SRS) document details the functional, non-functional, data, and operational requirements for the **IT Help-Desk Ticket Analysis System**. The primary objective of this project is to build an end-to-end data analytics and business intelligence solution that ingests, cleans, stores, analyzes, and visualizes IT support ticket data to uncover operational bottlenecks, optimize Mean Time to Resolution (MTTR), enhance SLA compliance, and evaluate technician performance.

### 1.2 Project Scope
The system encompasses:
- Ingestion and validation of relational incident datasets across tickets, employees, departments, technicians, incident categories, and SLA contracts.
- Automated data quality auditing and Python-based cleansing pipeline with traceable issue logging.
- Relational schema and dimensional Star Schema modeling implemented in Oracle Database.
- Complex SQL analytics demonstrating advanced querying techniques (CTEs, window functions, aggregations).
- Automated KPI calculation and static report generation using Matplotlib and Seaborn.
- Interactive multi-page Power BI dashboard data modeling and DAX calculation definitions.
- Responsive Streamlit interactive web application for self-service analytics and filtering.
- Comprehensive end-to-end documentation, academic Jupyter Notebook, and data dictionary.

### 1.3 Project Objectives
- Enable data-driven visibility into IT service desk operational health.
- Reduce Mean Time to Resolution (MTTR) by diagnosing high-latency incident categories.
- Ensure minimum 80% SLA compliance across all incident priority classes.
- Empower IT managers with multi-dimensional slicing across departments, regions, and technician rosters.
- Provide a reproducible, industry-standard data analytics blueprint suitable for technical presentation.

### 1.4 Intended Audience
- **IT Service Management (ITSM) Executives & CIOs**: Seeking strategic high-level KPIs, SLA trends, and organizational resource allocation data.
- **Support Operations Team Leads**: Needing technician workload analytics, resolution bottlenecks, and queue backlogs.
- **Data Analysts & Business Intelligence Developers**: Reviewing ETL architecture, star schema design, DAX logic, and SQL scripts.
- **Academic Evaluators & Technical Reviewers**: Assessing software engineering rigor, data quality handling, statistical analysis, and documentation completeness.

---

## 2. Overall Description

### 2.1 User Roles and Personas
| Role | Description | Core Capabilities |
| :--- | :--- | :--- |
| **IT Executive / Director** | High-level decision maker overseeing budget, service quality, and vendor SLAs. | Views executive KPI cards, monthly trends, department cost drivers, and overall SLA compliance. |
| **Service Desk Team Lead** | Operational supervisor managing daily ticket dispatch, queues, and technician rosters. | Monitors technician productivity, ticket backlogs, high-priority incident escalations, and category frequencies. |
| **IT Quality / Process Analyst** | Analyst auditing ticket workflows, customer satisfaction (CSAT), and data integrity. | Drills down into low satisfaction drivers, repeat incidents, missing metadata logs, and resolution anomalies. |
| **Data Engineer / BI Developer** | Technical maintainer of the data pipelines, schema, queries, and dashboard models. | Executes ETL scripts, manages warehouse schemas, optimizes SQL views, and updates DAX measures. |

### 2.2 System Environment
- **Operating Environment**: Cross-platform (Windows 10/11, macOS, Linux).
- **Execution Runtimes**: Python 3.10+ (tested on Python 3.14).
- **Database Engine**: Oracle Database 19c / 21c / 23c (primary SQL dialect), with SQLite support for local lightweight verification.
- **Business Intelligence Platforms**: Power BI Desktop (May 2023 release or newer) and Streamlit (v1.30+).
- **Notebook Environment**: Jupyter Notebook / JupyterLab / VS Code Interactive Python.

### 2.3 Assumptions
- Help-desk ticket telemetry is periodically batched from enterprise ITSM systems (e.g., ServiceNow, Jira Service Management, Zendesk).
- Timestamps are recorded in ISO 8601 (`YYYY-MM-DD HH:MM:SS`) or standard Unix epoch, normalized during ETL.
- Customer satisfaction surveys are voluntary, resulting in an expected natural missingness rate of 20%–35%.
- SLA targets are defined deterministically per priority tier (Critical: 4 hrs, High: 8 hrs, Medium: 24 hrs, Low: 48 hrs).

### 2.4 Dependencies
- Python libraries: `pandas`, `numpy`, `matplotlib`, `seaborn`, `streamlit`, `plotly`, `jupyter`, `nbformat`.
- Font engines and graphic drivers capable of rendering SVG and high-resolution PNG charts.
- Modern web browser (Chrome, Edge, Firefox, Safari) with JavaScript enabled for Streamlit and interactive charts.

### 2.5 Constraints
- The solution operates in a local or self-hosted analytical environment without external cloud vendor lock-in.
- Memory consumption during local ETL must not exceed 2 GB RAM for a standard 20,000-record dataset.
- Data privacy is paramount: employee names and IDs are anonymized or synthetic, ensuring zero PII compliance risk.

---

## 3. Functional Requirements

| Req ID | Functional Requirement Description | Category | Priority |
| :--- | :--- | :--- | :--- |
| **FR1** | The system shall ingest raw relational CSV files (`tickets`, `employees`, `technicians`, `departments`, `categories`, `sla_rules`). | Data Ingestion | High |
| **FR2** | The system shall identify and remove duplicate ticket records based on unique business keys (`ticket_id`). | Data Cleaning | High |
| **FR3** | The system shall detect, document, and standardize inconsistent category spellings and casing (e.g., "softwre", "Net work"). | Data Cleaning | High |
| **FR4** | The system shall validate timestamp sequences ensuring $\text{created\_at} \le \text{assigned\_at} \le \text{resolved\_at} \le \text{closed\_at}$. | Data Cleaning | High |
| **FR5** | The system shall flag and correct negative, zero, or physically impossible resolution durations. | Data Cleaning | High |
| **FR6** | The system shall preserve unresolved (Open, Assigned, Pending) tickets while assigning `NULL` to resolution timestamps and durations. | Data Cleaning | High |
| **FR7** | The system shall generate a structured CSV audit log (`data_quality_log.csv`) detailing issues, rules applied, and row counts affected. | Data Auditing | High |
| **FR8** | The system shall model an Oracle-compliant relational Star Schema consisting of `FACT_TICKETS` and 7 dimensions. | Database Storage | High |
| **FR9** | The system shall enforce primary key, foreign key, and CHECK constraints to ensure analytical referential integrity. | Database Storage | High |
| **FR10** | The system shall provide at least 10 Oracle SQL analytical queries utilizing CTEs, subqueries, and window functions (`RANK`, `LAG`). | SQL Analysis | High |
| **FR11** | The system shall compute 10 core ITSM KPIs (Volume, MTTR, SLA Compliance, Resolution Rate, CSAT, etc.) and export to `kpis.json`. | KPI Calculation | High |
| **FR12** | The system shall generate at least 6 high-resolution analytical charts and export them as publication-ready image files. | Data Visualization | High |
| **FR13** | The system shall provide an executable, cell-by-cell narrated Jupyter Notebook detailing the entire analytical workflow. | Academic Reporting | High |
| **FR14** | The system shall define standard DAX measures and dimensional star schema relationships for enterprise Power BI reporting. | BI Modeling | High |
| **FR15** | The system shall deploy an interactive Streamlit dashboard featuring multi-criteria sidebar filters and real-time visualization recalculation. | Interactive UI | High |
| **FR16** | The system shall allow users to download filtered ticket data subsets directly as CSV files from the interactive web dashboard. | Data Export | Medium |

---

## 4. Non-Functional Requirements

| Req ID | Non-Functional Requirement | Measurement Method | Expected Standard |
| :--- | :--- | :--- | :--- |
| **NFR1** | **Performance (ETL Throughput)** | Execution time of `clean_data.py` on 15,000 raw records. | $\le 5.0$ seconds on modern dual-core CPU. |
| **NFR2** | **Performance (Dashboard Latency)** | Interaction response time upon applying filters in Streamlit. | $\le 1.0$ second render time. |
| **NFR3** | **Data Accuracy & Completeness** | Comparison of cleaned record count and logged exclusions against raw input. | 100% reconciliation; 0 unexplained data dropouts. |
| **NFR4** | **Referential Integrity** | Verification of foreign key mappings between facts and dimensions. | 100% valid keys; 0 orphan records in Fact table. |
| **NFR5** | **Reproducibility** | Execution of `generate_data.py` with fixed random seed across environments. | Identical dataset generated with exact bit-for-bit checksums. |
| **NFR6** | **Maintainability & Modularity** | Clean architecture separation into `data/`, `scripts/`, `sql/`, `reports/`, and `docs/`. | Independent script execution without cyclic imports. |
| **NFR7** | **SQL Dialect Standard** | Syntax compliance with Oracle Database 19c/21c/23c specifications. | 100% valid Oracle SQL DDL/DML; no dialect collisions. |
| **NFR8** | **Usability & Accessibility** | UI layout clarity, high-contrast color palettes, readable axis labels in charts. | Intuitive navigation for both technical and non-technical stakeholders. |

---

## 5. Data Requirements

The project ingests and models 6 interconnected tabular datasets:

1. **`tickets.csv` / `FACT_TICKETS`**: Primary transaction fact table containing ticket identifiers, employee requester IDs, handling technician IDs, category IDs, department IDs, priority codes, lifecycle status, progression timestamps (`created_at`, `assigned_at`, `resolved_at`, `closed_at`), target SLA hours, actual resolution hours, voluntary satisfaction ratings (1–5), intake channel, and geographic region.
2. **`employees.csv` / `DIM_EMPLOYEE`**: Employee requester dimension tracking `employee_id`, full name, associated department, assigned operating region, and office location.
3. **`technicians.csv` / `DIM_TECHNICIAN`**: Support personnel dimension tracking `technician_id`, technician full name, specialized support tier/team (Tier 1 Desktop, Network Ops, Systems Admin, Security Ops), and years of experience.
4. **`departments.csv` / `DIM_DEPARTMENT`**: Organizational business units (`department_id`, `department_name`) such as Engineering, Sales, Marketing, HR, Finance, and Customer Support.
5. **`categories.csv` / `DIM_CATEGORY`**: Technical incident categorization hierarchy (`category_id`, `category_name`, `category_description`) covering Hardware, Software, Network, Access & Identity, Cloud Infrastructure, and Email & Collaboration.
6. **`sla_rules.csv` / `DIM_PRIORITY` & Reference**: Business SLA contracts specifying maximum permissible resolution durations mapped to incident priority tiers (Critical: 4 hrs, High: 8 hrs, Medium: 24 hrs, Low: 48 hrs).

---

## 6. Acceptance Criteria

The project shall be deemed complete and validated when all of the following conditions are satisfied:
1. `generate_data.py` executes reproducibly and populates `data/raw/` with 6 relational CSV files totaling $\ge 12,000$ ticket records.
2. `clean_data.py` executes without errors, removes duplicates, resolves anomalous timestamps, imputes invalid fields according to documented rules, outputs cleaned files to `data/clean/`, and generates `reports/data_quality_log.csv`.
3. Complete Data Dictionary is published in both Markdown (`docs/data_dictionary.md`) and CSV (`docs/data_dictionary.csv`) formats.
4. Oracle SQL DDL script (`sql/oracle_schema.sql`) constructs the complete Star Schema (`FACT_TICKETS` + 7 dimensions) with verified PK/FK constraints.
5. Oracle SQL analytical script (`sql/oracle_queries.sql`) contains at least 10 documented, fully working queries utilizing CTEs, window functions, and multi-table joins.
6. `analyze_data.py` calculates 10 verified KPIs saved to `reports/kpis.json` and outputs 6+ publication-grade visual charts in `reports/charts/`.
7. `notebooks/IT_Help_Desk_Analysis.ipynb` executes sequentially from start to finish with comprehensive markdown narration before each cell.
8. Power BI data model guide, DAX measure scripts, and dashboard layout documentation are fully created.
9. Streamlit web application (`app/streamlit_app.py`) runs interactively with responsive filters, metric scorecards, dynamic charts, and CSV export.
10. Final findings and actionable operational recommendations are documented in `docs/insights.md` based strictly on verified dataset metrics.

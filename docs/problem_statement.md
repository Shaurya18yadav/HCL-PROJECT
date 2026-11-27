# IT Help-Desk Ticket Analysis: Problem Statement and Objectives

## 1. Problem Statement
Modern enterprise organizations face an escalating volume of IT service tickets spanning hardware breakdowns, software bugs, network outages, and account provisioning challenges that strain operational capacity. Without centralized data warehousing, systematic ticket lifecycle tracking, and rigorous operational metrics, IT service management (ITSM) leadership struggles to identify recurring incident drivers, detect technician workload imbalances, and prevent severe service level agreement (SLA) breaches. This project delivers an end-to-end data analytics and business intelligence solution that cleans raw incident telemetry, models an enterprise Oracle star schema, computes key service delivery KPIs, and empowers support managers with actionable visual dashboards to optimize mean time to resolution and elevate end-user satisfaction.

---

## 2. Measurable Project Objectives
1. **Automated Data Quality & Ingestion Pipeline**: Ingest and audit 10,000+ multi-source relational IT ticket records; clean anomalies, impute missing metadata, deduplicate records, and validate referential integrity with a 100% transparent audit log (`reports/data_quality_log.csv`).
2. **Enterprise Relational & Dimensional Modeling**: Design and implement an Oracle SQL compliant Star Schema warehouse (`FACT_TICKETS` supported by 7 dimension tables: Employee, Technician, Department, Category, Date, Priority, Status) with primary/foreign keys, check constraints, and performance indexes.
3. **Automated KPI & Statistical Analysis**: Formulate, calculate, and benchmark 10 critical ITSM Key Performance Indicators—including Mean Time to Resolution (MTTR), SLA Compliance Rate (%), Resolution Throughput, and Customer Satisfaction (CSAT)—persisting verified metrics in `reports/kpis.json`.
4. **Interactive Multi-Platform Business Intelligence**: Develop an end-to-end analytical suite featuring 10 advanced Oracle analytical SQL queries (window functions, CTEs), an educational Jupyter Notebook, a production-grade multi-page Power BI dashboard model, and a responsive Streamlit interactive web application with dynamic cross-filtering.

---

## 3. Important Business Questions
1. **Resolution Efficiency**: What is the average and median resolution time (MTTR in hours) across different incident priorities and categories, and which combinations generate the longest delays?
2. **SLA Adherence & Risk**: What percentage of IT tickets achieve compliance with established SLA resolution targets, and which departments and severity tiers experience the highest SLA breach frequencies?
3. **Volume Drivers & Channel Trends**: Which issue categories and source channels account for the largest volume of support requests, and what are the month-over-month ticket volume trends?
4. **Technician Productivity & Workload**: How does ticket workload and resolution efficiency vary across support teams and individual technicians, and is there an identifiable correlation between technician experience, volume handled, and user satisfaction ratings?
5. **Organizational Impact**: Which user departments and geographical operating regions generate the highest frequency of support tickets, and what specific technical issues drive their recurring demand?

---

## 4. Project Scope and Limitations

### In Scope
- **Data Ingestion & Synthesis**: Relational data generation across 6 core ITSM entities (`tickets`, `employees`, `technicians`, `departments`, `categories`, `sla_rules`) with controlled data quality defects simulating real-world operational challenges.
- **Python ETL & Data Cleansing**: Automated auditing, duplicate removal, category normalization, timestamp validation, SLA flag validation, and referential integrity enforcement using Pandas and NumPy.
- **Data Warehouse Architecture**: Complete DDL and DML scripts for Oracle Database, creating a robust Star Schema with fact and dimension tables, constraints, indexes, and analytical views.
- **Advanced SQL Analytics**: 10 production-grade SQL queries demonstrating aggregations, joins, subqueries, CTEs, and window functions (`RANK()`, `ROW_NUMBER()`, `LAG()`).
- **Statistical & Exploratory Data Analysis**: Calculation of 10 key ITSM metrics, distribution profiling, and generation of 6+ publication-quality visualization figures.
- **Interactive Dashboards**:
  - Comprehensive Power BI data model, DAX measures repository, and page-by-page design guides.
  - Fully functional Streamlit web application with dynamic filters, real-time metric recalculation, Plotly charts, and CSV data export.
- **Academic & Industry Documentation**: SRS, Data Dictionary (MD + CSV), Star Schema specs, Mermaid ER diagram, Jupyter Notebook, and actionable business insights.

### Limitations
- **Synthetic Data Generation**: To safeguard corporate privacy and proprietary employee data, telemetry is synthesized based on empirical ITSM distributions rather than live enterprise production logs.
- **Continuous Time Calculation**: Resolution time calculations are based on elapsed elapsed hours rather than localized business hours or country-specific holiday calendars.
- **Voluntary Satisfaction Sampling**: Customer satisfaction ratings simulate real-world voluntary surveys, resulting in approximately 20% to 30% unrated tickets (handled as non-response rather than zero scores).
- **Batch Processing Scope**: The analytical pipeline operates on historical batch snapshots rather than real-time streaming architectures (e.g., Apache Kafka or Spark Streaming).

---

## 5. Key Performance Indicators (KPIs)

| KPI Name | Formula | Measurement Unit | Strategic Explanation |
| :--- | :--- | :--- | :--- |
| **Total Ticket Volume** | $\text{Count of unique tickets logged}$ | Count | Quantifies operational load and staffing capacity demand over time. |
| **Resolved Tickets** | $\sum [\text{Status} \in ('\text{Resolved}', '\text{Closed}')]$ | Count | Measures total volume of successfully resolved incidents. |
| **Open / Backlog Volume** | $\sum [\text{Status} \in ('\text{Open}', '\text{Assigned}', '\text{Pending}')]$ | Count | Quantifies active unaddressed support debt and current operational strain. |
| **Mean Time to Resolution (MTTR)** | $\frac{\sum (\text{resolved\_at} - \text{created\_at})}{\text{Count of Resolved Tickets}}$ | Hours | Primary ITSM efficiency metric indicating the average speed of technical resolution. |
| **Median Resolution Time** | $\text{Median}(\text{resolution\_hours for resolved tickets})$ | Hours | Robust central tendency metric that prevents skewing from extreme multi-month backlog outliers. |
| **SLA Compliance Rate** | $\frac{\text{Count of Resolved Tickets with } \text{resolution\_hours} \le \text{sla\_target\_hours}}{\text{Total Count of Resolved Tickets}} \times 100\%$ | Percentage (%) | Benchmarks operational quality against contractual service level agreements. |
| **Resolution Rate** | $\frac{\text{Count of Resolved & Closed Tickets}}{\text{Total Tickets Logged}} \times 100\%$ | Percentage (%) | Evaluates the overall closure efficiency and backlog clearance capability. |
| **Customer Satisfaction (CSAT)** | $\frac{\sum \text{satisfaction\_rating}}{\text{Count of non-null ratings}}$ | Score (1.0 - 5.0) | Direct feedback reflecting employee sentiment and perceived IT support quality. |
| **Priority Distribution Ratio** | $\frac{\text{Tickets in Priority } P}{\text{Total Tickets}} \times 100\%$ | Percentage (%) | Highlights severity distribution (Critical, High, Medium, Low) to guide resource allocation. |
| **Technician Throughput** | $\frac{\text{Tickets Resolved by Technician } T}{\text{Total Tickets Assigned to } T} \times 100\%$ | Percentage (%) | Assesses individual productivity and balances support workload distribution. |

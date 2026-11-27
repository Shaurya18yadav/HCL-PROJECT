# Data Dictionary: IT Help-Desk Ticket Analysis System

This document provides a comprehensive specification of all tables, fields, data types, constraints, descriptions, example values, and validation rules for the IT Help-Desk operational and analytical data warehouse.

---

## 1. Entity Overview & Relational Architecture

The dataset is partitioned into 6 relational entities representing ITSM incident operations:
- **`tickets`**: Transactional incident event log capturing the full ticket lifecycle.
- **`employees`**: Internal corporate employee dimension (ticket requesters).
- **`technicians`**: IT support personnel dimension (incident handlers).
- **`departments`**: Organizational departments / cost centers.
- **`categories`**: Standardized incident taxonomy classification.
- **`sla_rules`**: Contractual Service Level Agreement resolution target standards.

---

## 2. Comprehensive Data Dictionary Table

| Table Name | Column Name | Data Type | Key Type | Nullable | Description | Example Value | Validation Rule |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`departments`** | `department_id` | VARCHAR2(10) | **PK** | No | Unique identifier for organizational department | `DEP-101` | Must match regex `^DEP-\d{3}$` |
| **`departments`** | `department_name` | VARCHAR2(50) | None | No | Official title of corporate department | `Engineering` | Non-empty string; max length 50 |
| **`categories`** | `category_id` | VARCHAR2(10) | **PK** | No | Unique identifier for technical issue category | `CAT-01` | Must match regex `^CAT-\d{2}$` |
| **`categories`** | `category_name` | VARCHAR2(50) | None | No | Categorical name of technical domain | `Hardware` | Non-empty; standardized casing |
| **`categories`** | `category_description` | VARCHAR2(255) | None | No | Operational description of issues within category | `Laptops, monitors, peripherals...` | Informative text |
| **`sla_rules`** | `priority` | VARCHAR2(15) | **PK** | No | Severity level defining contractual SLA | `Critical` | In (`Critical`, `High`, `Medium`, `Low`) |
| **`sla_rules`** | `target_resolution_hours`| NUMBER(4,1) | None | No | Maximum permitted hours to resolve ticket | `4.0` | Value must be > 0 |
| **`technicians`** | `technician_id` | VARCHAR2(10) | **PK** | No | Unique identifier for IT support engineer | `TECH-001` | Must match regex `^TECH-\d{3}$` |
| **`technicians`** | `technician_name` | VARCHAR2(100) | None | No | Full name of IT technician | `Alex Smith` | Non-empty string |
| **`technicians`** | `support_team` | VARCHAR2(50) | None | No | Operational tier / specialized support group | `Tier 1 Desktop Support`| In predefined support teams |
| **`technicians`** | `experience_years` | NUMBER(3) | None | No | Professional IT experience in years | `5` | Integer between 1 and 40 |
| **`employees`** | `employee_id` | VARCHAR2(10) | **PK** | No | Unique corporate employee identifier | `EMP-0001` | Must match regex `^EMP-\d{4}$` |
| **`employees`** | `employee_name` | VARCHAR2(100) | None | No | Full name of corporate employee | `James Adams` | Non-empty string |
| **`employees`** | `department_id` | VARCHAR2(10) | **FK** | No | References department the employee belongs to | `DEP-101` | References `departments(department_id)` |
| **`employees`** | `region` | VARCHAR2(30) | None | No | Global operating region of the employee | `North America` | In (`North America`, `Europe`, `Asia-Pacific`, `Latin America`) |
| **`employees`** | `location` | VARCHAR2(100) | None | No | City and country office location | `Austin, USA` | Non-empty location string |
| **`tickets`** | `ticket_id` | VARCHAR2(12) | **PK** | No | Unique alphanumeric incident tracking number | `TCK-000001` | Must match regex `^TCK-\d{6}$`; Unique |
| **`tickets`** | `employee_id` | VARCHAR2(10) | **FK** | No | Identifier of employee raising the ticket | `EMP-0042` | References `employees(employee_id)` |
| **`tickets`** | `department_id` | VARCHAR2(10) | **FK** | No | Department associated with the requester | `DEP-101` | References `departments(department_id)` |
| **`tickets`** | `technician_id` | VARCHAR2(10) | **FK** | Yes | Assigned IT support technician | `TECH-015` | Nullable for unassigned; references `technicians(technician_id)` |
| **`tickets`** | `category_id` | VARCHAR2(10) | **FK** | No | Technical incident categorization | `CAT-03` | References `categories(category_id)` |
| **`tickets`** | `priority` | VARCHAR2(15) | **FK** | No | Incident urgency tier | `High` | In (`Critical`, `High`, `Medium`, `Low`); references `sla_rules` |
| **`tickets`** | `status` | VARCHAR2(20) | None | No | Current lifecycle state of ticket | `Resolved` | In (`Open`, `Assigned`, `Pending`, `Resolved`, `Closed`) |
| **`tickets`** | `created_at` | TIMESTAMP | None | No | Date and time ticket was logged into system | `2023-04-12 10:15:00` | Valid ISO timestamp |
| **`tickets`** | `assigned_at` | TIMESTAMP | None | Yes | Date and time ticket was dispatched to technician | `2023-04-12 10:45:00` | Must be $\ge \text{created\_at}$; Null if Open |
| **`tickets`** | `resolved_at` | TIMESTAMP | None | Yes | Date and time technical resolution was achieved | `2023-04-12 14:30:00` | Must be $\ge \text{assigned\_at}$; Null if not resolved |
| **`tickets`** | `closed_at` | TIMESTAMP | None | Yes | Date and time ticket was administratively closed | `2023-04-13 09:00:00` | Must be $\ge \text{resolved\_at}$; Null if not closed |
| **`tickets`** | `sla_target_hours` | NUMBER(4,1) | None | No | Maximum permitted duration under SLA contract | `8.0` | Value must equal priority's standard SLA hours |
| **`tickets`** | `resolution_hours` | NUMBER(6,2) | None | Yes | Total elapsed hours from created_at to resolved_at | `4.25` | $\ge 0$; Null for unresolved tickets |
| **`tickets`** | `satisfaction_rating`| NUMBER(1) | None | Yes | Voluntary customer satisfaction rating (CSAT) | `5` | Integer between 1 and 5; Null for non-response |
| **`tickets`** | `region` | VARCHAR2(30) | None | No | Operating region where incident occurred | `North America` | Valid corporate region |
| **`tickets`** | `source_channel` | VARCHAR2(20) | None | No | Intake channel through which request arrived | `Portal` | In (`Portal`, `Email`, `Phone`, `Chat`, `Walk-in`) |

---

## 3. Business Rules and Integrity Constraints

1. **Referential Integrity**: Every ticket must reference a valid `employee_id`, `department_id`, and `category_id`. If `technician_id` is populated, it must exist in `technicians`.
2. **Lifecycle State Transition Constraints**:
   - Tickets in `Open` status must have `resolved_at IS NULL`, `closed_at IS NULL`, and `resolution_hours IS NULL`.
   - Tickets in `Assigned` status must have `assigned_at IS NOT NULL`, but `resolved_at IS NULL` and `resolution_hours IS NULL`.
   - Tickets in `Pending` status are paused awaiting external input; `resolved_at` must remain `NULL`.
   - Tickets in `Resolved` or `Closed` status must have valid `resolved_at` and non-negative `resolution_hours`.
3. **Chronological Validity**:
   $$\text{created\_at} \le \text{assigned\_at} \le \text{resolved\_at} \le \text{closed\_at}$$
4. **SLA Compliance Determination**:
   A ticket is classified as **SLA Compliant** if and only if:
   $$\text{resolution\_hours} \le \text{sla\_target\_hours}$$
   Tickets with $\text{resolution\_hours} > \text{sla\_target\_hours}$ are classified as **SLA Breached**.
5. **Customer Satisfaction (CSAT) Handling**:
   - Scores range strictly from 1 (Very Dissatisfied) to 5 (Very Satisfied).
   - Missing ratings indicate survey non-response and are treated as `NULL`. They must never be imputed as zero.

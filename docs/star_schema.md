# Dimensional Modeling & Star Schema Design
## IT Help-Desk Ticket Data Warehouse

---

## 1. Architectural Overview

To deliver high-performance analytical querying and seamless business intelligence reporting, the IT Help-Desk data model follows Kimball’s dimensional modeling methodology structured as an enterprise **Star Schema**.

In this architecture:
- A central **`FACT_TICKETS`** table stores fine-grained transactional metrics, timestamps, and foreign keys.
- Seven conformed **Dimension Tables** (`DIM_DATE`, `DIM_EMPLOYEE`, `DIM_TECHNICIAN`, `DIM_DEPARTMENT`, `DIM_CATEGORY`, `DIM_PRIORITY`, `DIM_STATUS`) surround the fact table, providing rich textual attributes for slicing, dicing, and drill-down operations.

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

---

## 2. Granularity and Grain Definition

- **Grain of the Fact Table**: **One row represents exactly one unique IT help-desk support ticket** logged into the ITSM incident management system.
- Every ticket event tracks the complete lifecycle from creation, assignment, resolution, to final administrative closure.

---

## 3. Fact Table Specification (`FACT_TICKETS`)

### Fact Attributes & Foreign Keys
- `ticket_key`: Surrogate primary key generated via Oracle Identity.
- `ticket_id`: Degenerate business identifier (e.g. `TCK-000001`).
- `created_date_key`: Foreign key referencing the date dimension for incident creation.
- `resolved_date_key`: Foreign key referencing the date dimension for incident resolution (nullable for active tickets).
- `employee_key`: Foreign key referencing the requester.
- `technician_key`: Foreign key referencing the assigned support engineer (nullable for unassigned tickets).
- `department_key`: Foreign key referencing the organizational department.
- `category_key`: Foreign key referencing the technical issue category.
- `priority_key`: Foreign key referencing the SLA urgency level.
- `status_key`: Foreign key referencing the incident lifecycle status.
- `region`: Global operating region (Degenerate Dimension).
- `source_channel`: Intake channel (Portal, Email, Phone, Chat, Walk-in) (Degenerate Dimension).

### Measures & Classification
| Measure Name | Data Type | Additivity Type | Strategic Definition |
| :--- | :--- | :--- | :--- |
| `sla_target_hours` | NUMBER(4,1) | Semi-additive | Maximum allowed resolution window defined by priority SLA contract. |
| `resolution_hours` | NUMBER(6,2) | Additive / Averaged | Net elapsed hours from creation to resolution. |
| `is_sla_compliant` | NUMBER(1) | Semi-additive | Binary flag (1 = Compliant, 0 = Breached, NULL = Unresolved). |
| `satisfaction_rating`| NUMBER(1) | Non-additive (Averaged) | Voluntary customer feedback score (1 to 5). |
| `ticket_count` | NUMBER(1) | Fully additive | Constant unit counter (1) enabling high-speed aggregation. |

---

## 4. Dimension Tables Specification

### 4.1 `DIM_DATE` (Role-Playing Calendar Dimension)
- **Role**: Connected to `FACT_TICKETS` via two independent paths:
  1. `created_date_key` (Active primary relationship): Filters all intake metrics.
  2. `resolved_date_key` (Inactive or role-playing relationship): Filters completion metrics.
- **Attributes**: `date_key` (YYYYMMDD), `full_date`, `day_of_month`, `day_name`, `day_of_week`, `week_of_year`, `month_number`, `month_name`, `calendar_quarter`, `calendar_year`, `is_weekend`.

### 4.2 `DIM_EMPLOYEE`
- **Role**: Captures requester demographic context.
- **Attributes**: `employee_key` (Surrogate PK), `employee_id` (Business Key), `employee_name`, `department_id`, `region`, `location`.

### 4.3 `DIM_TECHNICIAN`
- **Role**: Tracks support staffing, operational tiers, and experience levels.
- **Attributes**: `technician_key` (Surrogate PK), `technician_id` (Business Key), `technician_name`, `support_team` (Tier 1 Desktop, Network Ops, Systems Admin, Security Ops, Cloud Support), `experience_years`.

### 4.4 `DIM_DEPARTMENT`
- **Role**: Represents internal business units initiating technical requests.
- **Attributes**: `department_key` (Surrogate PK), `department_id` (Business Key), `department_name` (Engineering, Sales, Marketing, HR, Finance, etc.).

### 4.5 `DIM_CATEGORY`
- **Role**: Defines the technical incident taxonomy.
- **Attributes**: `category_key` (Surrogate PK), `category_id` (Business Key), `category_name` (Hardware, Software, Network, Access & Identity, Cloud Infrastructure, Email & Collaboration), `category_description`.

### 4.6 `DIM_PRIORITY`
- **Role**: Encapsulates incident urgency tiers and contracted resolution targets.
- **Attributes**: `priority_key` (Surrogate PK), `priority_name` (Critical, High, Medium, Low), `target_resolution_hours` (4, 8, 24, 48), `priority_rank` (1 to 4).

### 4.7 `DIM_STATUS`
- **Role**: Tracks operational ticket progression states.
- **Attributes**: `status_key` (Surrogate PK), `status_name` (Open, Assigned, Pending, Resolved, Closed), `is_resolved` ('Y'/'N'), `is_active_backlog` ('Y'/'N').

---

## 5. Step-by-Step Instructions to Recreate Diagram in Draw.io

To visualize or present this Star Schema in **draw.io** (or diagrams.net):

1. **Open Draw.io**:
   - Navigate to [draw.io](https://app.diagrams.net/) in your web browser.
   - Select **Create New Diagram** -> **Blank Diagram**.

2. **Select Entity Relationship Stencils**:
   - In the left sidebar, click **More Shapes** at the bottom left.
   - Check the **Entity Relation** box and click **Apply**.

3. **Place the Central Fact Table**:
   - Drag an **Entity** or **Table** shape into the exact center of the canvas.
   - Title it **`FACT_TICKETS`**.
   - Style the header with a distinctive dark slate or navy blue fill (`#1E293B`) and white text.
   - Add fields with primary key (`PK`), foreign keys (`FK`), and measures.

4. **Arrange Conformed Dimension Tables**:
   - Place **`DIM_DATE`** directly above `FACT_TICKETS`.
   - Place **`DIM_EMPLOYEE`** and **`DIM_DEPARTMENT`** to the left.
   - Place **`DIM_TECHNICIAN`** and **`DIM_CATEGORY`** to the right.
   - Place **`DIM_PRIORITY`** and **`DIM_STATUS`** below.
   - Style dimension headers with a secondary teal or dark cyan fill (`#0F766E`) for visual hierarchy.

5. **Connect Fact and Dimensions (Cardinality 1-to-Many)**:
   - Use the **Entity Relation Connector** tool.
   - Connect from the primary key in each dimension table (1 side, represented with two parallel tick marks `||`) to the corresponding foreign key column in `FACT_TICKETS` (Many side, represented with a crow's foot `o{`).
   - For `DIM_DATE`, draw two connectors: one solid line to `created_date_key`, and one dashed line to `resolved_date_key` to represent the role-playing relationship.

6. **Export**:
   - Click **File** -> **Export as** -> **PNG** (300 DPI) or **PDF** for high-resolution project submission reports.

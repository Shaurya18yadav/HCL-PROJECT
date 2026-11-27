# Power BI Data Modeling Guide
## IT Help-Desk Ticket Analysis Star Schema

This guide provides step-by-step instructions for loading, relating, and configuring the IT Help-Desk Star Schema in **Power BI Desktop**.

---

## 1. Data Import Instructions

1. Open **Power BI Desktop**.
2. Click **Get Data** -> **Text/CSV**.
3. Navigate to `powerbi/data/` (or `data/clean/`) and import the following 8 CSV tables:
   - `FACT_TICKETS.csv`
   - `DIM_DATE.csv`
   - `DIM_EMPLOYEE.csv`
   - `DIM_TECHNICIAN.csv`
   - `DIM_DEPARTMENT.csv`
   - `DIM_CATEGORY.csv`
   - `DIM_PRIORITY.csv`
   - `DIM_STATUS.csv`
4. Click **Load** for each table.

---

## 2. Model View & Relationships Configuration

Switch to **Model View** (left navigation bar icon showing connected boxes).

Configure the following relationships with **1-to-Many ($1:*$) cardinality** and **Single cross-filter direction**:

| From Table (1 Side) | Primary Key Column | To Table (* Many Side) | Foreign Key Column | Cardinality | Cross Filter Direction | State |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **`DIM_DATE`** | `date_key` | **`FACT_TICKETS`** | `created_date_key` | 1 to Many ($1:*$) | Single (`DIM_DATE` filters `FACT_TICKETS`) | **Active** |
| **`DIM_DATE`** | `date_key` | **`FACT_TICKETS`** | `resolved_date_key` | 1 to Many ($1:*$) | Single | **Inactive** (Role-playing) |
| **`DIM_EMPLOYEE`** | `employee_key` | **`FACT_TICKETS`** | `employee_key` | 1 to Many ($1:*$) | Single | **Active** |
| **`DIM_TECHNICIAN`** | `technician_key` | **`FACT_TICKETS`** | `technician_key` | 1 to Many ($1:*$) | Single | **Active** |
| **`DIM_DEPARTMENT`** | `department_key` | **`FACT_TICKETS`** | `department_key` | 1 to Many ($1:*$) | Single | **Active** |
| **`DIM_CATEGORY`** | `category_key` | **`FACT_TICKETS`** | `category_key` | 1 to Many ($1:*$) | Single | **Active** |
| **`DIM_PRIORITY`** | `priority_key` | **`FACT_TICKETS`** | `priority_key` | 1 to Many ($1:*$) | Single | **Active** |
| **`DIM_STATUS`** | `status_key` | **`FACT_TICKETS`** | `status_key` | 1 to Many ($1:*$) | Single | **Active** |

---

## 3. Date Dimension Configuration

1. Select `DIM_DATE` in the Data pane.
2. In the top ribbon, click **Table Tools** -> **Mark as Date Table**.
3. Select `full_date` as the Date column and click **OK**.
4. Sort `month_name` by `month_number`:
   - Select `month_name`.
   - Click **Column Tools** -> **Sort by Column** -> **`month_number`**.
5. Sort `day_name` by `day_of_week`.

---

## 4. DAX Measures Table Setup

1. In the **Home** tab, click **Enter Data**.
2. Name the table `_Measures` and click **Load**.
3. Create a **New Measure** for each formula in `powerbi/dax_measures.dax`:
   - `Total Tickets`
   - `Resolved Tickets`
   - `Open Tickets`
   - `Resolution Rate %`
   - `Average Resolution Hours`
   - `Median Resolution Hours`
   - `SLA Compliance %`
   - `Average Satisfaction`
   - `Positive CSAT %`
   - `MoM Ticket Growth %`
4. Delete the default blank column in `_Measures` so that the table icon turns into a calculator icon at the top of the Data pane.

---

## 5. Column Formatting & Best Practices

- **Hide Foreign Keys**: Right-click each foreign key in `FACT_TICKETS` (e.g., `employee_key`, `category_key`, `created_date_key`) and select **Hide in report view** to prevent report creators from filtering on raw integer keys.
- **Percentages**: Format `SLA Compliance %`, `Resolution Rate %`, and `Positive CSAT %` as **Percentage** with 2 decimal places.
- **Averages**: Format `Average Resolution Hours` and `Average Satisfaction` as **Decimal number** with 2 decimal places.

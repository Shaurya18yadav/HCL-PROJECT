# Power BI Dashboard Canvas & Layout Specification
## IT Help-Desk Ticket Analysis

This document specifies the exact visual hierarchy, canvas layout, visual types, field bindings, and formatting properties across all 3 pages of the Power BI report suite.

---

## Global Theme & Visual Styling
- **Page Dimensions**: 16:9 Standard Widescreen (1280 x 720 px).
- **Background**: Soft neutral gray (`#F8FAFC`).
- **Card Background**: Crisp white (`#FFFFFF`) with subtle border shadow (`#E2E8F0`).
- **Primary Accent Palette**:
  - Primary Brand Blue: `#1E40AF`
  - Success / Compliant Green: `#10B981`
  - Warning Amber: `#F59E0B`
  - Critical Danger Red: `#DC2626`
  - Neutral Slate: `#475569`
- **Typography**: Segoe UI Semibold for titles; Segoe UI for labels.

---

## Page 1: Executive Overview

### Purpose
High-level operational health dashboard designed for IT leadership, CIOs, and Service Desk Directors.

### Canvas Layout Grid
```
+---------------------------------------------------------------------------------------+
|  HEADER: IT Help-Desk Executive Overview | SLICERS: Date Range | Priority | Region    |
+---------------------------------------------------------------------------------------+
| [CARD: 14,500]       | [CARD: 12,474]       | [CARD: 2,026]        | [CARD: 81.5%]    |
| Total Tickets        | Resolved Tickets     | Open Backlog         | SLA Compliance % |
+---------------------------------------------------------------------------------------+
| VISUAL 1: Monthly Ticket Intake Trend       | VISUAL 2: Ticket Status Distribution    |
| (Line & Area Chart)                         | (Donut Chart)                           |
+---------------------------------------------------------------------------------------+
| VISUAL 3: Tickets by Incident Category      | VISUAL 4: Tickets by Priority Tier      |
| (Stacked Bar Chart)                         | (Clustered Column Chart)                |
+---------------------------------------------------------------------------------------+
```

### Visual Specifications
1. **Top Slicer Bar (Y: 10, Height: 50)**:
   - Slicer 1: `DIM_DATE[full_date]` (Between date slider).
   - Slicer 2: `DIM_PRIORITY[priority_name]` (Dropdown).
   - Slicer 3: `FACT_TICKETS[region]` (Dropdown).
2. **KPI Scorecard Strip (Y: 70, Height: 90)**:
   - Card 1: `[Total Tickets]` (Display Units: None, Color: `#1E40AF`).
   - Card 2: `[Resolved Tickets]` (Color: `#059669`).
   - Card 3: `[Open Tickets]` (Color: `#DC2626`).
   - Card 4: `[SLA Compliance %]` (Color: `#2563EB`, Target benchmark: 80%).
3. **Monthly Ticket Intake Trend (X: 20, Y: 180, W: 780, H: 250)**:
   - Type: Line and Clustered Column Chart.
   - X-Axis: `DIM_DATE[year_month]` or `DIM_DATE[month_name]`.
   - Line Values: `[Total Tickets]`.
4. **Ticket Status Distribution (X: 820, Y: 180, W: 440, H: 250)**:
   - Type: Donut Chart.
   - Legend: `DIM_STATUS[status_name]`.
   - Values: `[Total Tickets]`.
5. **Tickets by Incident Category (X: 20, Y: 450, W: 680, H: 250)**:
   - Type: Clustered Bar Chart.
   - Y-Axis: `DIM_CATEGORY[category_name]`.
   - X-Axis: `[Total Tickets]`.
   - Data Labels: On.
6. **Tickets by Priority Tier (X: 720, Y: 450, W: 540, H: 250)**:
   - Type: Clustered Column Chart.
   - X-Axis: `DIM_PRIORITY[priority_name]`.
   - Y-Axis: `[Total Tickets]`.
   - Data Labels: On.

---

## Page 2: Resolution Performance

### Purpose
Granular operational diagnosis for Service Desk Team Leads to analyze bottlenecks, MTTR, and SLA adherence.

### Canvas Layout Grid
```
+---------------------------------------------------------------------------------------+
|  HEADER: Technical Resolution Performance & SLA Adherence | SLICERS: Category | Tech  |
+---------------------------------------------------------------------------------------+
| VISUAL 1: MTTR by Incident Category         | VISUAL 2: Average MTTR vs. SLA Target   |
| (Horizontal Bar Chart)                      | (Clustered Bar Chart)                   |
+---------------------------------------------------------------------------------------+
| VISUAL 3: SLA Compliance % by Priority      | VISUAL 4: Top 10 Technicians by Volume  |
| (Column Chart with 80% Target Line)         | (Horizontal Bar Chart)                  |
+---------------------------------------------------------------------------------------+
```

### Visual Specifications
1. **MTTR by Incident Category (X: 20, Y: 70, W: 610, H: 300)**:
   - Type: Clustered Bar Chart.
   - Y-Axis: `DIM_CATEGORY[category_name]`.
   - X-Axis: `[Average Resolution Hours]`.
   - Data Labels: On (Format: `0.00 hrs`).
2. **Average MTTR vs. SLA Target by Priority (X: 650, Y: 70, W: 610, H: 300)**:
   - Type: Clustered Column Chart.
   - X-Axis: `DIM_PRIORITY[priority_name]`.
   - Values: `[Average Resolution Hours]`, `AVERAGE(FACT_TICKETS[sla_target_hours])`.
3. **SLA Compliance % by Priority Tier (X: 20, Y: 390, W: 610, H: 310)**:
   - Type: Clustered Column Chart.
   - X-Axis: `DIM_PRIORITY[priority_name]`.
   - Y-Axis: `[SLA Compliance %]`.
   - Analytics Line: Constant Line at `80.0%` (Dashed, `#DC2626`).
4. **Top 10 Technicians by Throughput (X: 650, Y: 390, W: 610, H: 310)**:
   - Type: Clustered Bar Chart.
   - Y-Axis: `DIM_TECHNICIAN[technician_name]`.
   - X-Axis: `[Resolved Tickets]`.
   - Tooltip: `[Average Resolution Hours]`, `[Average Satisfaction]`.

---

## Page 3: Department and Satisfaction Analysis

### Purpose
Employee satisfaction assessment and organizational ticket distribution for IT HR, Finance, and Department Managers.

### Canvas Layout Grid
```
+---------------------------------------------------------------------------------------+
|  HEADER: Departmental Demand & CSAT Sentiment Analysis | SLICERS: Department | Region |
+---------------------------------------------------------------------------------------+
| VISUAL 1: Ticket Demand by Department       | VISUAL 2: Ticket Demand by Region       |
| (Clustered Bar Chart)                       | (Treemap / Donut Chart)                 |
+---------------------------------------------------------------------------------------+
| VISUAL 3: Customer Satisfaction (CSAT) Dist | VISUAL 4: Average Satisfaction by Cat   |
| (Column Chart: 1 to 5 Stars)                | (Lollipop / Bar Chart)                  |
+---------------------------------------------------------------------------------------+
```

### Visual Specifications
1. **Ticket Demand by Department (X: 20, Y: 70, W: 610, H: 300)**:
   - Type: Clustered Bar Chart.
   - Y-Axis: `DIM_DEPARTMENT[department_name]`.
   - X-Axis: `[Total Tickets]`.
2. **Ticket Demand by Global Region (X: 650, Y: 70, W: 610, H: 300)**:
   - Type: Donut Chart / Treemap.
   - Category: `FACT_TICKETS[region]`.
   - Values: `[Total Tickets]`.
3. **CSAT Rating Distribution (X: 20, Y: 390, W: 610, H: 310)**:
   - Type: Clustered Column Chart.
   - X-Axis: `FACT_TICKETS[satisfaction_rating]`.
   - Y-Axis: `[Rated Tickets Count]`.
   - Data Labels: On.
4. **Average Satisfaction by Category (X: 650, Y: 390, W: 610, H: 310)**:
   - Type: Clustered Bar Chart.
   - Y-Axis: `DIM_CATEGORY[category_name]`.
   - X-Axis: `[Average Satisfaction]`.
   - X-Axis Range: 1.0 to 5.0.
   - Data Labels: On (`0.00`).

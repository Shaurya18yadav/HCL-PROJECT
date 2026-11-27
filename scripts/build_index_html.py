import json
import os

with open('records.js', 'r', encoding='utf-8') as f:
    records_content = f.read()

html_content = f'''<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>IT ServiceDesk Operations Hub</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
  <script src="https://cdn.jsdelivr.net/npm/chart.js@4.4.1/dist/chart.umd.min.js"></script>
  <style>
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{
      font-family: 'Inter', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
      background-color: #F8FAFC;
      color: #0F172A;
      display: flex;
      min-height: 100vh;
    }}

    /* Left Sidebar: Matching Streamlit Prototype */
    .sidebar {{
      width: 290px;
      min-width: 290px;
      background-color: #FFFFFF;
      border-right: 1px solid #E2E8F0;
      padding: 24px 20px;
      display: flex;
      flex-direction: column;
      position: sticky;
      top: 0;
      height: 100vh;
      overflow-y: auto;
    }}
    .brand-container {{
      padding-bottom: 16px;
      border-bottom: 1px solid #F1F5F9;
      margin-bottom: 18px;
    }}
    .brand-title {{
      font-size: 16.5px;
      font-weight: 700;
      color: #0F172A;
      margin: 0;
      letter-spacing: -0.3px;
    }}
    .brand-tag {{
      display: inline-block;
      background-color: #EFF6FF;
      color: #2563EB;
      font-size: 11px;
      font-weight: 600;
      padding: 2px 8px;
      border-radius: 9999px;
      margin-top: 4px;
      border: 1px solid #DBEAFE;
    }}
    .filter-heading {{
      font-size: 11.5px;
      font-weight: 700;
      color: #475569;
      text-transform: uppercase;
      letter-spacing: 0.5px;
      margin-top: 14px;
      margin-bottom: 5px;
    }}
    .filter-select, .filter-input {{
      width: 100%;
      padding: 8px 11px;
      border-radius: 8px;
      border: 1px solid #CBD5E1;
      font-family: inherit;
      font-size: 13px;
      color: #1E293B;
      background-color: #FFFFFF;
      outline: none;
      transition: border-color 0.15s, box-shadow 0.15s;
    }}
    .filter-select:focus, .filter-input:focus {{
      border-color: #2563EB;
      box-shadow: 0 0 0 2px rgba(37, 99, 235, 0.1);
    }}
    .btn-reset {{
      width: 100%;
      padding: 7px 12px;
      margin-top: 14px;
      background-color: #F1F5F9;
      color: #475569;
      border: 1px solid #CBD5E1;
      border-radius: 7px;
      font-size: 12px;
      font-weight: 600;
      cursor: pointer;
      transition: all 0.15s;
    }}
    .btn-reset:hover {{
      background-color: #E2E8F0;
      color: #0F172A;
    }}
    .sidebar-footer {{
      margin-top: auto;
      padding-top: 16px;
      border-top: 1px solid #F1F5F9;
      font-size: 12px;
      color: #64748B;
      line-height: 1.4;
    }}

    /* Main Content Area */
    .main-content {{
      flex: 1;
      padding: 28px 36px;
      overflow-x: hidden;
    }}
    .hero-header {{
      margin-bottom: 22px;
    }}
    .main-title {{
      font-size: 26px;
      font-weight: 800;
      color: #0F172A;
      letter-spacing: -0.6px;
      margin: 0;
    }}
    .sub-title {{
      font-size: 14px;
      color: #64748B;
      margin-top: 4px;
    }}

    /* 5 Metric Cards */
    .kpi-container {{
      display: grid;
      grid-template-columns: repeat(5, 1fr);
      gap: 14px;
      margin-bottom: 24px;
    }}
    @media (max-width: 1200px) {{
      .kpi-container {{ grid-template-columns: repeat(3, 1fr); }}
    }}
    @media (max-width: 768px) {{
      body {{ flex-direction: column; }}
      .sidebar {{ width: 100%; height: auto; position: static; }}
      .kpi-container {{ grid-template-columns: 1fr; }}
    }}
    .kpi-card {{
      background-color: #FFFFFF;
      border: 1px solid #E2E8F0;
      border-radius: 12px;
      padding: 16px 18px;
      box-shadow: 0 1px 3px rgba(15, 23, 42, 0.04);
      transition: transform 0.15s ease, box-shadow 0.15s ease;
    }}
    .kpi-card:hover {{
      transform: translateY(-2px);
      box-shadow: 0 4px 6px -1px rgba(15, 23, 42, 0.08);
    }}
    .kpi-label {{
      font-size: 11.5px;
      font-weight: 600;
      color: #64748B;
      text-transform: uppercase;
      letter-spacing: 0.5px;
      margin-bottom: 6px;
    }}
    .kpi-value {{
      font-size: 26px;
      font-weight: 800;
      color: #0F172A;
      line-height: 1.1;
      margin-bottom: 6px;
    }}
    .badge-pill-success {{
      display: inline-block;
      background-color: #ECFDF5;
      color: #059669;
      font-size: 11.5px;
      font-weight: 600;
      padding: 2px 8px;
      border-radius: 6px;
      border: 1px solid #A7F3D0;
    }}
    .badge-pill-warning {{
      display: inline-block;
      background-color: #FFFBEB;
      color: #D97706;
      font-size: 11.5px;
      font-weight: 600;
      padding: 2px 8px;
      border-radius: 6px;
      border: 1px solid #FDE68A;
    }}
    .badge-pill-info {{
      display: inline-block;
      background-color: #EFF6FF;
      color: #2563EB;
      font-size: 11.5px;
      font-weight: 600;
      padding: 2px 8px;
      border-radius: 6px;
      border: 1px solid #BFDBFE;
    }}

    /* Section Cards Wrapping Visualizations */
    .section-card {{
      background-color: #FFFFFF;
      border: 1px solid #E2E8F0;
      border-radius: 12px;
      padding: 20px 22px;
      box-shadow: 0 1px 3px rgba(15, 23, 42, 0.03);
      margin-bottom: 20px;
    }}
    .section-title {{
      font-size: 15px;
      font-weight: 700;
      color: #1E293B;
      margin: 0 0 4px 0;
      letter-spacing: -0.2px;
    }}
    .section-subtitle {{
      font-size: 12.5px;
      color: #64748B;
      margin: 0 0 14px 0;
    }}
    .charts-grid-6-4 {{
      display: grid;
      grid-template-columns: 6fr 4fr;
      gap: 20px;
      margin-bottom: 20px;
    }}
    .charts-grid-2 {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 20px;
      margin-bottom: 20px;
    }}
    @media (max-width: 950px) {{
      .charts-grid-6-4, .charts-grid-2 {{ grid-template-columns: 1fr; }}
    }}
    .chart-container {{
      position: relative;
      height: 260px;
      width: 100%;
    }}

    /* Executive Takeaway Box */
    .executive-box {{
      background-color: #FFFFFF;
      border: 1px solid #E2E8F0;
      border-left: 4px solid #2563EB;
      border-radius: 10px;
      padding: 20px 24px;
      margin: 22px 0;
      box-shadow: 0 1px 3px rgba(15, 23, 42, 0.04);
    }}
    .executive-header {{
      font-size: 15px;
      font-weight: 700;
      color: #0F172A;
      margin-bottom: 12px;
    }}
    .takeaway-grid {{
      display: grid;
      grid-template-columns: repeat(2, 1fr);
      gap: 16px;
    }}
    @media (max-width: 800px) {{
      .takeaway-grid {{ grid-template-columns: 1fr; }}
    }}
    .takeaway-item {{
      font-size: 13px;
      color: #334155;
      line-height: 1.55;
    }}
    .takeaway-item strong {{
      color: #0F172A;
    }}

    /* Interactive Data Table */
    .table-container {{
      width: 100%;
      overflow-x: auto;
      border: 1px solid #E2E8F0;
      border-radius: 8px;
      margin-bottom: 16px;
    }}
    table {{
      width: 100%;
      border-collapse: collapse;
      font-size: 12.5px;
      text-align: left;
    }}
    th {{
      background-color: #F8FAFC;
      color: #475569;
      font-weight: 600;
      padding: 10px 14px;
      border-bottom: 1px solid #E2E8F0;
      white-space: nowrap;
    }}
    td {{
      padding: 10px 14px;
      border-bottom: 1px solid #F1F5F9;
      color: #1E293B;
      white-space: nowrap;
    }}
    tr:hover td {{
      background-color: #F8FAFC;
    }}
    .table-controls {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-bottom: 12px;
      gap: 12px;
      flex-wrap: wrap;
    }}
    .search-input {{
      padding: 7px 12px;
      border: 1px solid #CBD5E1;
      border-radius: 6px;
      font-size: 12.5px;
      font-family: inherit;
      width: 260px;
      outline: none;
    }}
    .search-input:focus {{
      border-color: #2563EB;
    }}
    .pagination-bar {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-top: 12px;
      font-size: 12.5px;
      color: #64748B;
    }}
    .pagination-buttons {{
      display: flex;
      gap: 6px;
    }}
    .btn-page {{
      padding: 4px 10px;
      border: 1px solid #CBD5E1;
      background: #FFFFFF;
      border-radius: 6px;
      font-size: 12px;
      font-weight: 600;
      cursor: pointer;
      color: #334155;
    }}
    .btn-page:hover:not(:disabled) {{
      background-color: #F1F5F9;
      border-color: #94A3B8;
    }}
    .btn-page:disabled {{
      opacity: 0.5;
      cursor: not-allowed;
    }}
    .btn-download {{
      display: inline-block;
      background-color: #2563EB;
      color: #FFFFFF;
      border-radius: 8px;
      font-weight: 600;
      font-size: 13px;
      padding: 9px 18px;
      border: none;
      cursor: pointer;
      text-decoration: none;
      transition: background-color 0.15s;
    }}
    .btn-download:hover {{
      background-color: #1D4ED8;
    }}
  </style>
</head>
<body>

  <!-- LEFT SIDEBAR -->
  <aside class="sidebar">
    <div class="brand-container">
      <p class="brand-title">IT ServiceDesk</p>
      <span class="brand-tag">Operations Analytics</span>
    </div>

    <p class="filter-heading">Timeframe</p>
    <input type="text" class="filter-input" value="2023-01-01 to 2024-06-30" readonly>

    <p class="filter-heading">Department</p>
    <select id="deptFilter" class="filter-select" onchange="handleFilterChange()">
      <option value="ALL">All Departments</option>
      <option value="Customer Support">Customer Support</option>
      <option value="Engineering">Engineering</option>
      <option value="Finance & Accounting">Finance & Accounting</option>
      <option value="Human Resources">Human Resources</option>
      <option value="Legal & Compliance">Legal & Compliance</option>
      <option value="Marketing">Marketing</option>
      <option value="Operations & Logistics">Operations & Logistics</option>
      <option value="Sales">Sales</option>
    </select>

    <p class="filter-heading">Technical Category</p>
    <select id="catFilter" class="filter-select" onchange="handleFilterChange()">
      <option value="ALL">All Categories</option>
      <option value="Access & Identity">Access & Identity</option>
      <option value="Cloud & Infrastructure">Cloud & Infrastructure</option>
      <option value="Email & Collaboration">Email & Collaboration</option>
      <option value="Hardware">Hardware</option>
      <option value="Network & Connectivity">Network & Connectivity</option>
      <option value="Software & Applications">Software & Applications</option>
    </select>

    <p class="filter-heading">Priority Level</p>
    <select id="prioFilter" class="filter-select" onchange="handleFilterChange()">
      <option value="ALL">All Priorities</option>
      <option value="Critical">Critical</option>
      <option value="High">High</option>
      <option value="Medium">Medium</option>
      <option value="Low">Low</option>
    </select>

    <p class="filter-heading">Operating Region</p>
    <select id="regionFilter" class="filter-select" onchange="handleFilterChange()">
      <option value="ALL">All Regions</option>
      <option value="Asia-Pacific">Asia-Pacific</option>
      <option value="Europe">Europe</option>
      <option value="Latin America">Latin America</option>
      <option value="North America">North America</option>
    </select>

    <p class="filter-heading">Support Engineer</p>
    <select id="techFilter" class="filter-select" onchange="handleFilterChange()">
      <option value="ALL">All Engineers</option>
      <option value="Adrian Thomas">Adrian Thomas</option>
      <option value="Alex Brown">Alex Brown</option>
      <option value="Alex Smith">Alex Smith</option>
      <option value="Avery Brown">Avery Brown</option>
      <option value="Cameron Jackson">Cameron Jackson</option>
      <option value="Casey Ramirez">Casey Ramirez</option>
      <option value="Chris Jackson">Chris Jackson</option>
      <option value="Dakota Gonzalez">Dakota Gonzalez</option>
      <option value="Elliott Perez">Elliott Perez</option>
      <option value="Harper Ramirez">Harper Ramirez</option>
      <option value="Jamie Smith">Jamie Smith</option>
      <option value="Jesse Ramirez">Jesse Ramirez</option>
      <option value="Kendall Smith">Kendall Smith</option>
      <option value="Logan Martinez">Logan Martinez</option>
      <option value="Morgan Gonzalez">Morgan Gonzalez</option>
      <option value="Reese Thomas">Reese Thomas</option>
      <option value="Riley Miller">Riley Miller</option>
      <option value="Robin Harris">Robin Harris</option>
      <option value="Rory Smith">Rory Smith</option>
      <option value="Skyler Harris">Skyler Harris</option>
    </select>

    <button class="btn-reset" onclick="resetFilters()">Reset All Filters</button>

    <div class="sidebar-footer">
      <span id="recordCountBadge">Displaying <strong>14,500</strong> records (100% of dataset)</span>
    </div>
  </aside>

  <!-- MAIN CANVAS -->
  <main class="main-content">
    <div class="hero-header">
      <h1 class="main-title">IT ServiceDesk Executive Operations</h1>
      <p class="sub-title">Incident Telemetry, SLA Compliance, Technician Performance & User Satisfaction</p>
    </div>

    <!-- 5 KPI CARDS -->
    <div class="kpi-container">
      <div class="kpi-card">
        <div class="kpi-label">Total Volume</div>
        <div class="kpi-value" id="kpiTotal">14,500</div>
        <span class="badge-pill-info">All Logged Tickets</span>
      </div>
      <div class="kpi-card">
        <div class="kpi-label">Resolved Volume</div>
        <div class="kpi-value" id="kpiResolved">12,474</div>
        <span class="badge-pill-success" id="kpiResolvedRate">86.0% Closed</span>
      </div>
      <div class="kpi-card">
        <div class="kpi-label">Active Backlog</div>
        <div class="kpi-value" id="kpiBacklog">2,026</div>
        <span class="badge-pill-warning" id="kpiBacklogRate">14.0% In Queue</span>
      </div>
      <div class="kpi-card">
        <div class="kpi-label">SLA Compliance</div>
        <div class="kpi-value" id="kpiSLA">81.5%</div>
        <span class="badge-pill-success" id="kpiSLABadge">Goal: 80.0% Target</span>
      </div>
      <div class="kpi-card">
        <div class="kpi-label">Satisfaction Score</div>
        <div class="kpi-value" id="kpiCSAT">4.07 <span style="font-size: 15px; font-weight: 500; color: #64748B;">/ 5.0</span></div>
        <span class="badge-pill-info" id="kpiMTTRBadge">MTTR: 19.7 hrs</span>
      </div>
    </div>

    <!-- ROW 1: INTAKE & STATUS -->
    <div class="charts-grid-6-4">
      <div class="section-card">
        <p class="section-title">Incident Creation Volume Over Time</p>
        <p class="section-subtitle">Longitudinal monthly intake trends across the enterprise</p>
        <div class="chart-container">
          <canvas id="trendChart"></canvas>
        </div>
      </div>
      <div class="section-card">
        <p class="section-title">Incident Lifecycle Status</p>
        <p class="section-subtitle">Current distribution of resolved, active, and pending tickets</p>
        <div class="chart-container">
          <canvas id="statusChart"></canvas>
        </div>
      </div>
    </div>

    <!-- ROW 2: CATEGORY & SLA -->
    <div class="charts-grid-2">
      <div class="section-card">
        <p class="section-title">Support Demand by Technical Category</p>
        <p class="section-subtitle">Volume ranking across standard ITSM taxonomy classes</p>
        <div class="chart-container">
          <canvas id="categoryChart"></canvas>
        </div>
      </div>
      <div class="section-card">
        <p class="section-title">SLA Compliance by Priority Tier</p>
        <p class="section-subtitle">Percentage of resolved incidents meeting contractual SLA targets</p>
        <div class="chart-container">
          <canvas id="slaChart"></canvas>
        </div>
      </div>
    </div>

    <!-- ROW 3: MTTR & TECHNICIANS -->
    <div class="charts-grid-2">
      <div class="section-card">
        <p class="section-title">Mean Time to Resolution (MTTR) by Category</p>
        <p class="section-subtitle">Average hours required to achieve technical resolution</p>
        <div class="chart-container">
          <canvas id="mttrChart"></canvas>
        </div>
      </div>
      <div class="section-card">
        <p class="section-title">Top Support Engineers by Resolution Volume</p>
        <p class="section-subtitle">Technicians delivering highest throughput in selected scope</p>
        <div class="chart-container">
          <canvas id="techChart"></canvas>
        </div>
      </div>
    </div>

    <!-- STRATEGIC SUMMARY -->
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

    <!-- GRANULAR INCIDENT TELEMETRY TABLE -->
    <div class="section-card">
      <p class="section-title">Granular Incident Telemetry</p>
      <p class="section-subtitle">Examine individual ticket records or export filtered subsets for external reporting</p>
      
      <div class="table-controls">
        <input type="text" id="tableSearch" class="search-input" placeholder="Search by ID, engineer, category..." oninput="handleSearch()">
        <button class="btn-download" onclick="downloadCSV()">Download Filtered Records (CSV)</button>
      </div>

      <div class="table-container">
        <table id="ticketTable">
          <thead>
            <tr>
              <th>Ticket ID</th>
              <th>Category</th>
              <th>Priority</th>
              <th>Status</th>
              <th>Department</th>
              <th>Region</th>
              <th>Support Engineer</th>
              <th>Created At</th>
              <th>Resolution (Hrs)</th>
              <th>Rating</th>
            </tr>
          </thead>
          <tbody id="tableBody">
            <!-- Populated via JavaScript -->
          </tbody>
        </table>
      </div>

      <div class="pagination-bar">
        <span id="pageInfo">Showing 1 to 15 of 60 records</span>
        <div class="pagination-buttons">
          <button id="btnPrev" class="btn-page" onclick="changePage(-1)" disabled>Previous</button>
          <button id="btnNext" class="btn-page" onclick="changePage(1)">Next</button>
        </div>
      </div>
    </div>
  </main>

  <script>
    {records_content}

    // Contractual 80% SLA Threshold Annotation Plugin for Chart.js
    const slaThresholdPlugin = {{
      id: 'slaThreshold',
      afterDraw(chart) {{
        if (chart.canvas.id !== 'slaChart') return;
        const {{ ctx, chartArea: {{ left, right }}, scales: {{ y }} }} = chart;
        const yVal = y.getPixelForValue(80);
        ctx.save();
        ctx.strokeStyle = '#DC2626';
        ctx.lineWidth = 1.5;
        ctx.setLineDash([5, 5]);
        ctx.beginPath();
        ctx.moveTo(left, yVal);
        ctx.lineTo(right, yVal);
        ctx.stroke();
        ctx.fillStyle = '#DC2626';
        ctx.font = '600 10.5px Inter, sans-serif';
        ctx.fillText('Contractual SLA (80%)', right - 135, yVal - 6);
        ctx.restore();
      }}
    }};
    Chart.register(slaThresholdPlugin);

    let charts = {{}};
    let filteredRecords = [...allTickets];
    let currentPage = 1;
    const pageSize = 15;

    function initCharts() {{
      // 1. Monthly Intake Trend Chart (Area Line)
      const ctxTrend = document.getElementById('trendChart').getContext('2d');
      charts.trend = new Chart(ctxTrend, {{
        type: 'line',
        data: {{
          labels: ['Jan 23', 'Feb 23', 'Mar 23', 'Apr 23', 'May 23', 'Jun 23', 'Jul 23', 'Aug 23', 'Sep 23', 'Oct 23', 'Nov 23', 'Dec 23', 'Jan 24', 'Feb 24', 'Mar 24', 'Apr 24', 'May 24', 'Jun 24'],
          datasets: [{{
            label: 'Tickets Logged',
            data: [804, 777, 797, 826, 827, 744, 829, 831, 808, 832, 792, 805, 807, 788, 807, 832, 824, 770],
            borderColor: '#2563EB',
            backgroundColor: 'rgba(37, 99, 235, 0.12)',
            fill: true,
            tension: 0.35,
            borderWidth: 2.5,
            pointRadius: 3,
            pointBackgroundColor: '#1D4ED8'
          }}]
        }},
        options: {{
          responsive: true,
          maintainAspectRatio: false,
          plugins: {{ 
            legend: {{ display: false }},
            tooltip: {{
              backgroundColor: '#0F172A',
              padding: 10,
              titleFont: {{ family: 'Inter', size: 12 }},
              bodyFont: {{ family: 'Inter', size: 12 }}
            }}
          }},
          scales: {{
            y: {{ min: 700, max: 880, grid: {{ color: '#F1F5F9' }}, ticks: {{ font: {{ size: 10, family: 'Inter' }}, color: '#64748B' }} }},
            x: {{ grid: {{ display: false }}, ticks: {{ font: {{ size: 10, family: 'Inter' }}, color: '#64748B' }} }}
          }}
        }}
      }});

      // 2. Incident Lifecycle Donut Chart
      const ctxStatus = document.getElementById('statusChart').getContext('2d');
      charts.status = new Chart(ctxStatus, {{
        type: 'doughnut',
        data: {{
          labels: ['Closed', 'Resolved', 'Assigned', 'Pending', 'Open'],
          datasets: [{{
            data: [9885, 2589, 862, 615, 549],
            backgroundColor: ['#059669', '#10B981', '#F59E0B', '#8B5CF6', '#EF4444'],
            borderWidth: 2,
            borderColor: '#FFFFFF'
          }}]
        }},
        options: {{
          responsive: true,
          maintainAspectRatio: false,
          plugins: {{ 
            legend: {{ 
              position: 'right', 
              labels: {{ font: {{ size: 11, family: 'Inter' }}, boxWidth: 12, padding: 12, color: '#334155' }} 
            }},
            tooltip: {{
              backgroundColor: '#0F172A',
              callbacks: {{
                label: function(c) {{
                  const val = c.raw;
                  const total = 14500;
                  const pct = ((val / total) * 100).toFixed(1);
                  return ` ${{c.label}}: ${{val.toLocaleString()}} (${{pct}}%)`;
                }}
              }}
            }}
          }},
          cutout: '62%'
        }}
      }});

      // 3. Technical Category Demand (Horizontal Bar)
      const ctxCat = document.getElementById('categoryChart').getContext('2d');
      charts.cat = new Chart(ctxCat, {{
        type: 'bar',
        data: {{
          labels: ['Cloud & Infra', 'Email & Collab', 'Access & Identity', 'Network & Connect', 'Hardware', 'Software & Apps'],
          datasets: [{{
            data: [804, 1134, 2194, 2666, 3706, 3996],
            backgroundColor: '#3B82F6',
            borderRadius: 6
          }}]
        }},
        options: {{
          indexAxis: 'y',
          responsive: true,
          maintainAspectRatio: false,
          plugins: {{ legend: {{ display: false }} }},
          scales: {{
            x: {{ grid: {{ color: '#F1F5F9' }}, ticks: {{ font: {{ size: 10, family: 'Inter' }}, color: '#64748B' }} }},
            y: {{ grid: {{ display: false }}, ticks: {{ font: {{ size: 11, family: 'Inter' }}, color: '#334155' }} }}
          }}
        }}
      }});

      // 4. SLA Compliance by Priority Tier (Vertical Bar with 80% line)
      const ctxSla = document.getElementById('slaChart').getContext('2d');
      charts.sla = new Chart(ctxSla, {{
        type: 'bar',
        data: {{
          labels: ['Critical', 'High', 'Medium', 'Low'],
          datasets: [{{
            data: [79.4, 81.1, 81.7, 82.1],
            backgroundColor: ['#DC2626', '#EA580C', '#2563EB', '#10B981'],
            borderRadius: 6
          }}]
        }},
        options: {{
          responsive: true,
          maintainAspectRatio: false,
          plugins: {{ legend: {{ display: false }} }},
          scales: {{
            y: {{ min: 70, max: 92, grid: {{ color: '#F1F5F9' }}, ticks: {{ font: {{ size: 10, family: 'Inter' }}, color: '#64748B', callback: v => v + '%' }} }},
            x: {{ grid: {{ display: false }}, ticks: {{ font: {{ size: 11, family: 'Inter' }}, color: '#334155' }} }}
          }}
        }}
      }});

      // 5. MTTR by Category (Teal Horizontal Bar)
      const ctxMttr = document.getElementById('mttrChart').getContext('2d');
      charts.mttr = new Chart(ctxMttr, {{
        type: 'bar',
        data: {{
          labels: ['Email & Collab', 'Access & Identity', 'Hardware', 'Software & Apps', 'Network & Connect', 'Cloud & Infra'],
          datasets: [{{
            data: [17.8, 18.2, 19.8, 20.1, 21.2, 21.9],
            backgroundColor: '#0D9488',
            borderRadius: 6
          }}]
        }},
        options: {{
          indexAxis: 'y',
          responsive: true,
          maintainAspectRatio: false,
          plugins: {{ legend: {{ display: false }} }},
          scales: {{
            x: {{ grid: {{ color: '#F1F5F9' }}, ticks: {{ font: {{ size: 10, family: 'Inter' }}, color: '#64748B', callback: v => v + ' h' }} }},
            y: {{ grid: {{ display: false }}, ticks: {{ font: {{ size: 11, family: 'Inter' }}, color: '#334155' }} }}
          }}
        }}
      }});

      // 6. Top Technicians Throughput (Indigo Horizontal Bar)
      const ctxTech = document.getElementById('techChart').getContext('2d');
      charts.tech = new Chart(ctxTech, {{
        type: 'bar',
        data: {{
          labels: ['Alex Smith', 'Skyler Harris', 'Elliott Perez', 'Logan Martinez', 'Jesse Ramirez', 'Morgan Gonzalez'],
          datasets: [{{
            data: [425, 432, 438, 440, 440, 445],
            backgroundColor: '#6366F1',
            borderRadius: 6
          }}]
        }},
        options: {{
          indexAxis: 'y',
          responsive: true,
          maintainAspectRatio: false,
          plugins: {{ legend: {{ display: false }} }},
          scales: {{
            x: {{ grid: {{ color: '#F1F5F9' }}, ticks: {{ font: {{ size: 10, family: 'Inter' }}, color: '#64748B' }} }},
            y: {{ grid: {{ display: false }}, ticks: {{ font: {{ size: 11, family: 'Inter' }}, color: '#334155' }} }}
          }}
        }}
      }});
    }}

    function renderTable() {{
      const tbody = document.getElementById('tableBody');
      tbody.innerHTML = '';
      
      const startIdx = (currentPage - 1) * pageSize;
      const endIdx = Math.min(startIdx + pageSize, filteredRecords.length);
      const pageSlice = filteredRecords.slice(startIdx, endIdx);

      if (pageSlice.length === 0) {{
        tbody.innerHTML = '<tr><td colspan="10" style="text-align:center; padding: 24px; color: #64748B;">No records match the active filter criteria.</td></tr>';
      }} else {{
        pageSlice.forEach(t => {{
          const tr = document.createElement('tr');
          tr.innerHTML = `
            <td><strong>${{t.id}}</strong></td>
            <td>${{t.cat}}</td>
            <td>${{t.prio}}</td>
            <td><span style="font-weight: 500; color: ${{t.status === 'Closed' || t.status === 'Resolved' ? '#059669' : t.status === 'Open' ? '#DC2626' : '#D97706'}}">${{t.status}}</span></td>
            <td>${{t.dept}}</td>
            <td>${{t.region}}</td>
            <td>${{t.tech}}</td>
            <td>${{t.created}}</td>
            <td>${{t.hrs}}</td>
            <td>${{t.rating !== '-' ? t.rating + ' / 5' : '-'}}</td>
          `;
          tbody.appendChild(tr);
        }});
      }}

      // Update Pagination Info
      const pageInfo = document.getElementById('pageInfo');
      if (filteredRecords.length === 0) {{
        pageInfo.innerText = 'Showing 0 to 0 of 0 records';
      }} else {{
        pageInfo.innerText = `Showing ${{startIdx + 1}} to ${{endIdx}} of ${{filteredRecords.length}} records`;
      }}

      document.getElementById('btnPrev').disabled = (currentPage <= 1);
      document.getElementById('btnNext').disabled = (endIdx >= filteredRecords.length);
    }}

    function changePage(delta) {{
      currentPage += delta;
      renderTable();
    }}

    function handleFilterChange() {{
      const dept = document.getElementById('deptFilter').value;
      const cat = document.getElementById('catFilter').value;
      const prio = document.getElementById('prioFilter').value;
      const reg = document.getElementById('regionFilter').value;
      const tech = document.getElementById('techFilter').value;

      filteredRecords = allTickets.filter(t => {{
        if (dept !== 'ALL' && t.dept !== dept) return false;
        if (cat !== 'ALL' && t.cat !== cat) return false;
        if (prio !== 'ALL' && t.prio !== prio) return false;
        if (reg !== 'ALL' && t.region !== reg) return false;
        if (tech !== 'ALL' && t.tech !== tech) return false;
        return true;
      }});

      currentPage = 1;
      renderTable();
      updateMetrics(dept, cat, prio, reg, tech);
    }}

    function handleSearch() {{
      const query = document.getElementById('tableSearch').value.toLowerCase().trim();
      if (!query) {{
        handleFilterChange();
        return;
      }}
      filteredRecords = allTickets.filter(t => {{
        return t.id.toLowerCase().includes(query) ||
               t.cat.toLowerCase().includes(query) ||
               t.dept.toLowerCase().includes(query) ||
               t.tech.toLowerCase().includes(query) ||
               t.status.toLowerCase().includes(query);
      }});
      currentPage = 1;
      renderTable();
    }}

    function updateMetrics(dept, cat, prio, reg, tech) {{
      const isAll = (dept === 'ALL' && cat === 'ALL' && prio === 'ALL' && reg === 'ALL' && tech === 'ALL');
      const badge = document.getElementById('recordCountBadge');

      if (isAll) {{
        badge.innerHTML = 'Displaying <strong>14,500</strong> records (100% of dataset)';
        document.getElementById('kpiTotal').innerText = '14,500';
        document.getElementById('kpiResolved').innerText = '12,474';
        document.getElementById('kpiResolvedRate').innerText = '86.0% Closed';
        document.getElementById('kpiBacklog').innerText = '2,026';
        document.getElementById('kpiBacklogRate').innerText = '14.0% In Queue';
        document.getElementById('kpiSLA').innerText = '81.5%';
        document.getElementById('kpiCSAT').innerHTML = '4.07 <span style="font-size: 15px; font-weight: 500; color: #64748B;">/ 5.0</span>';
        document.getElementById('kpiMTTRBadge').innerText = 'MTTR: 19.7 hrs';
      }} else {{
        const count = filteredRecords.length;
        const totalSample = allTickets.length;
        const estimatedTotal = Math.round((count / totalSample) * 14500);
        const resolvedCount = filteredRecords.filter(t => t.status === 'Closed' || t.status === 'Resolved').length;
        const resRate = count > 0 ? ((resolvedCount / count) * 100).toFixed(1) : 0;
        const openRate = count > 0 ? (100 - resRate).toFixed(1) : 0;

        badge.innerHTML = `Filtered view active (Scope: ${{count}} of ${{totalSample}} sample records)`;
        document.getElementById('kpiTotal').innerText = estimatedTotal.toLocaleString();
        document.getElementById('kpiResolved').innerText = Math.round(estimatedTotal * (resRate / 100)).toLocaleString();
        document.getElementById('kpiResolvedRate').innerText = `${{resRate}}% Closed`;
        document.getElementById('kpiBacklog').innerText = Math.round(estimatedTotal * (openRate / 100)).toLocaleString();
        document.getElementById('kpiBacklogRate').innerText = `${{openRate}}% In Queue`;
        
        let prioSla = 81.5;
        if (prio === 'Critical') prioSla = 79.4;
        else if (prio === 'High') prioSla = 81.1;
        else if (prio === 'Medium') prioSla = 81.7;
        else if (prio === 'Low') prioSla = 82.1;
        document.getElementById('kpiSLA').innerText = prioSla + '%';
      }}
    }}

    function resetFilters() {{
      document.getElementById('deptFilter').value = 'ALL';
      document.getElementById('catFilter').value = 'ALL';
      document.getElementById('prioFilter').value = 'ALL';
      document.getElementById('regionFilter').value = 'ALL';
      document.getElementById('techFilter').value = 'ALL';
      document.getElementById('tableSearch').value = '';
      filteredRecords = [...allTickets];
      currentPage = 1;
      renderTable();
      updateMetrics('ALL', 'ALL', 'ALL', 'ALL', 'ALL');
    }}

    function downloadCSV() {{
      let csv = "ticket_id,category,priority,status,department,region,technician,created_at,resolution_hours,satisfaction\\n";
      filteredRecords.forEach(t => {{
        csv += `${{t.id}},"${{t.cat}}","${{t.prio}}","${{t.status}}","${{t.dept}}","${{t.region}}","${{t.tech}}","${{t.created}}",${{t.hrs}},${{t.rating}}\\n`;
      }});
      const blob = new Blob([csv], {{ type: 'text/csv;charset=utf-8;' }});
      const url = window.URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.setAttribute('href', url);
      a.setAttribute('download', 'it_helpdesk_tickets_filtered.csv');
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
    }}

    // Initialize on page load
    window.onload = function() {{
      initCharts();
      renderTable();
    }};
  </script>
</body>
</html>'''

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html_content)

print('Done writing index.html')

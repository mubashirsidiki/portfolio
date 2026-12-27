[← Back to Projects](../projects/index.md)

# Power BI Portfolio Projects

A collection of five interactive Power BI dashboards built across retail, coffee sales, real estate, HR, and hospitality datasets. Each project includes its own PBIX file, cleaned dataset, and custom report assets in a separate GitHub repository.

<div class="action-links" style="margin-left:0;">
  <a class="action-btn" href="https://github.com/mubashirsidiki/power-bi-projects" target="_blank">View Portfolio Repo</a>
</div>

---

## Dashboards

### 1. MarketMindz Research

Built for a small retail company working with its first sample of marketing data. Answers four questions: how the 6 recent campaigns performed, which products sell best, who the customers are, and what drives buyer decisions.

- **Report Pages:** Buyers & Purchasing, Campaign Performance, Purchase Drivers
- **What I Did:** Cleaned and transformed the dataset (`marketmindz_research_data.csv` with data dictionary) in Power Query, segmented buyers by education, marital status, and age, and highlighted top KPIs with card visuals, bar/column charts, and custom slide backgrounds.

<div class="action-links" style="margin-left:0;">
  <a class="action-btn" href="https://github.com/mubashirsidiki/marketmindz-research-powerbi" target="_blank">GitHub Repo</a>
  <a class="action-btn" href="https://github.com/user-attachments/assets/322d45e4-4f1b-4777-ae68-899aeec9ebd1" target="_blank">Preview</a>
</div>

### 2. Kraken Koffee Sales Infographics

A design-forward 2023 mid-year sales review comparing performance across Kraken Koffee's three Florida stores: **Orlando**, **Tampa**, and **Miami**.

- **Focus Areas:** Top product categories, best-selling items by store, peak sales times, and short-term sales projections
- **What I Did:** Cleaned the Excel sales workbook in Power Query, modeled dimension and fact tables, wrote DAX measures for total sales, average order size, and category revenue, and added slicers for location, category, and time.

<div class="action-links" style="margin-left:0;">
  <a class="action-btn" href="https://github.com/mubashirsidiki/kraken-koffee-sales-powerbi" target="_blank">GitHub Repo</a>
  <a class="action-btn" href="https://github.com/user-attachments/assets/e38c8966-f669-468d-abbd-335b6a827f7e" target="_blank">Preview</a>
</div>

### 3. Austin Housing Insights

An interactive real estate dashboard exploring what drives home prices across Austin, Texas, built for buyers, agents, and policymakers.

- **Report Views:** Cover Page, Summary, Location (maps + price distribution), School Ratings impact, and Property Features impact
- **What I Did:** Modeled property, location, feature, and school tables into a star schema; built custom icon navigation, bookmarks, and a collapsible filter panel; and wrote dynamic DAX measures for chart titles and feature impact comparisons.

<div class="action-links" style="margin-left:0;">
  <a class="action-btn" href="https://github.com/mubashirsidiki/austin-housing-insights-powerbi" target="_blank">GitHub Repo</a>
  <a class="action-btn" href="https://github.com/user-attachments/assets/f69bbfe6-9f1f-4141-99c7-3c74c615014d" target="_blank">Preview</a>
</div>

### 4. HR Headcount Report

A workforce analytics report tracking **Headcount**, **Employee Retention**, and **Employee Turnover** across time and demographics.

- **Report Pages:** Title Page, Headcount, Employee Retention, Employee Turnover (with active/inactive button states)
- **What I Did:** Merged `people_data.csv`, `people_employment_history.csv`, and a calendar dimension into a star schema, built custom DAX measures, and added tooltips, dynamic slicers, conditional formatting, and button-driven navigation.

<div class="action-links" style="margin-left:0;">
  <a class="action-btn" href="https://github.com/mubashirsidiki/hr-headcount-report-powerbi" target="_blank">GitHub Repo</a>
  <a class="action-btn" href="https://github.com/user-attachments/assets/49bea02f-7a32-4340-807d-3daa32f98c48" target="_blank">Preview</a>
</div>

### 5. Hotel Insights Dashboard

Analyzes Resort and City hotel performance from **2015 to 2017**, zooming in on **summer 2016 (July & August)** for Resort hotels.

- **Focus Areas:** Cancellation rates, average daily rates (ADR), transaction counts, and monthly revenue comparisons
- **What I Did:** Cleaned the raw Excel booking data in Power Query, generated a DAX calendar table linked to the bookings table, built revenue and cancellation KPIs, and designed interactive charts with drill-down slicers.

<div class="action-links" style="margin-left:0;">
  <a class="action-btn" href="https://github.com/mubashirsidiki/hotel-insights-dashboard-powerbi" target="_blank">GitHub Repo</a>
  <a class="action-btn" href="https://github.com/user-attachments/assets/11fcb110-a62f-4d6e-8c1c-2451a99549f3" target="_blank">Preview</a>
</div>

---

## Tech Stack

- **BI & Modeling:** Microsoft Power BI Desktop, Power Query Editor, DAX, Star Schema Design
- **Data Sources:** Microsoft Excel, CSV
- **UI & Design:** Custom PowerPoint backgrounds, icons, bookmarks, and collapsible filter panels

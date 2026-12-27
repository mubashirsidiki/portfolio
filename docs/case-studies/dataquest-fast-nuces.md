[← Back to Awards & Recognition](../about/awards.md)

# DataQuest-I: Market Securities EDA

<p style="text-align:center;">
  <img src="../../assets/images/awards/dataquest-fast-cover.jpg" alt="Market Securities Dataset cover" class="award-frame" style="width:600px; max-width:100%; height:auto; margin:8px auto;">
</p>

## What It Was About

An exploratory data analysis project on the **Market Securities Dataset (`MSD.csv`)** - **29,407 rows × 20 columns** of equity and security master data covering tickers, exchanges, countries, currencies, security types, industry classifications, and split history.

Built with **Ashar Nadeem** representing **UBIT** for **DataQuest-I** (FAST Data Science Society).

---

## What We Explored

- **Data quality & schema**: Inspected dimensions, types (only `MSD_INDUSTRY_SUBGROUP_NUM` came in as float), unique IDs (`MSD_AUTO_ID`), and properly treated `"N.A."` strings as nulls.
- **Distributions & normality**: Checked numeric features with histograms, KDE plots, and Q-Q plots, confirming non-Gaussian distributions with noticeable skew/outliers.
- **Categorical breakdowns**: Mapped concentration across currencies, security types, exchanges, countries, and industries.
- **Time-series check**: Discovered every record shared the exact same snapshot timestamp (`June 3, 2019 · 06:43:32 PM`), meaning time-series analysis wasn't applicable here.

---

## Key Findings

- **Currency concentration:** **USD** dominates at **25.15K (85.53%)**, followed by **CAD** at **4.26K (14.47%)** and MXN (1 record).
- **Top 5 security types:** **Common Stock** leads (**21.32K · 74.97%**), followed by **ETP** (3.45K · 12.13%), **ADR** (2.45K · 8.61%), **Closed-End Fund** (0.76K · 2.66%), and **REIT** (0.46K · 1.63%).
- **Geography:** **US** is largest overall (12.91K). Outside US & CH, **CA** leads at **7.21K (66.61%)**, followed by **JN** (1.10K), **GB** (0.99K), **AU** (0.85K), and **HK** (0.67K).
- **Other patterns:** Most common exchange is **OTC US** (`UV`), top sector is **Consumer Non-Cyclical**, top industry group is **Mining**, and most common stock split ratio is **2-for-1** (latest split date: `20190701`).

---

## Tools & Links

- **Tools:** Python, Pandas, Matplotlib / Seaborn, Jupyter Notebook, Power BI, Kaggle
- **Notebook:** <a href="https://www.kaggle.com/code/mubashirsidiki/notebook18c6ca9cee" target="_blank">View on Kaggle</a>

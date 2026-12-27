[← Back to Projects](../projects/index.md)

# Seasonal & Spatial Analysis of River Water Quality

A statistical study of **900 paired nitrate (`NO3-`) and dissolved oxygen (`O2`) measurements** across five ordered river sections (`A1_headwaters` through `A5_mouth`) and four seasons, built with balanced two-way factorial ANOVA, assumption diagnostics, sensitivity checks, and multiplicity control.

---

## What It Covers

- **Seasonal Shift (Spring vs. Autumn):** Tests whether mean nitrate or dissolved oxygen differs between spring and autumn, both across the whole river and within individual sections.
- **Spatial Gradient (River Sections):** Tests whether concentrations change downstream from headwaters to mouth, whether season alters that gradient (interaction), and which exact section pairs differ.
- **Confounding Check (Simpson's Paradox):** Compares the pooled nitrate-oxygen correlation (`r = -0.338`) against within-cell residuals (`r = +0.032`) to show that the apparent negative correlation vanishes once section and season are controlled for.

---

## How It Works

Pooling observations across either season or section broke normality and equal-variance assumptions. Fitting a balanced `5 × 4` two-way fixed-effects OLS model with interaction (`n = 45` per cell, `df = 880` residuals) solved both (Shapiro-Wilk `p >= 0.850`, 20-cell Brown-Forsythe / Levene `p >= 0.446`).

1. Checked data quality (zero missing values, zero negative readings, balanced `5 × 4` design) and assessed outliers using the `1.5 × IQR` rule, retaining all 900 rows.
2. Used a two-way planned linear contrast as the primary test for spring vs. autumn, paired with Welch and Mann-Whitney sensitivity checks.
3. Applied Holm-adjusted simple main effects and Tukey HSD pairwise comparisons (`df = 880`) to control family-wise error across section pairs and seasons.

---

## Key Findings

- **Nitrate rises in spring and downstream:** Spring nitrate beats autumn by **`+0.871 mg/L`** (`p < 0.0001`). Downstream, nitrate climbs monotonically across all 5 sections, separating **all 10 pairs** (`+6.116 mg/L` from A1 to A5, every Tukey `p < 0.0001`).
- **Oxygen depends on season (interaction `p < 0.0001`):** Overall spring-to-autumn oxygen (`+0.152 mg/L`) is **not** significant (`p = 0.0535`). Spring and winter stay flat downstream, autumn dips at A4 (`-0.499 mg/L` vs. A1), and in summer A4 and A5 drop sharply below A1 to A3 (`-0.558` to `-1.112 mg/L`, Tukey `p <= 0.0134`).
- **Confounding matters:** The pooled correlation (`r = -0.338`) disappears inside fixed `(section, season)` cells (`r = +0.032`), pointing to Simpson-type confounding.

<p style="text-align:center;">
  <img src="../../assets/images/projects/water-quality-overview.jpg" alt="River water quality seasonal and spatial overview" class="award-frame" style="width:600px; max-width:100%; height:auto; margin:8px auto;">
</p>

<p style="text-align:center;">
  <img src="../../assets/images/projects/water-quality-tukey.jpg" alt="Tukey HSD pairwise section differences heatmap" class="award-frame" style="width:600px; max-width:100%; height:auto; margin:8px auto;">
</p>

---

## Tech Stack

- **Language & Analysis:** Python 3.11, NumPy, pandas, SciPy, statsmodels
- **Visualization & Report:** Matplotlib, Jupyter Notebook, Typst
- **Dataset:** `waterquality.csv` (TU Dortmund Department of Statistics, 900 rows × 5 columns)

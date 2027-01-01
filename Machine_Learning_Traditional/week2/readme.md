# Week 2 — Pandas Fundamentals & Real-World Data Cleaning

## 1. Raw Dataset Description
The main project uses `data/dirty_cafe_sales.csv`, a real-world-style transactional dataset representing cafe sales throughout **2023**.
- **Initial Dimensions:** `10,000` rows × `8` columns (`Transaction ID`, `Item`, `Quantity`, `Price Per Unit`, `Total Spent`, `Payment Method`, `Location`, `Transaction Date`).
- **Data Quality Issues:** All columns are initially stored as strings (`str`) due to dirty sentinel values (`"ERROR"`, `"UNKNOWN"`) mixed with standard missing values (`NaN`). Several numerical and categorical fields contain high proportions of missing data (e.g., `Location` at ~39.6% and `Payment Method` at ~31.8%).

---

## 2. Data Cleaning Pipeline Summary
The cleaning workflow in `02_real_data_cleaning.ipynb` transforms the raw dataset from **10,000 rows → 9,514 clean rows with zero `NaN` values** and verified mathematical consistency (`Total Spent == Quantity * Price Per Unit`):

1. **Standardization & Type Casting:** Replaced `"ERROR"` and `"UNKNOWN"` with `np.nan`, then cast `Quantity`, `Price Per Unit`, and `Total Spent` to numeric (`float64`) and `Transaction Date` to `datetime64`.
2. **Deterministic Imputation (Menu & Formula Reconstruction):**
   - Imputed missing `Price Per Unit` using a fixed menu price dictionary (`Item -> Price`).
   - Reconstructed missing `Total Spent`, `Quantity`, and `Price Per Unit` using the exact identity $\text{Total Spent} = \text{Quantity} \times \text{Price Per Unit}$.
   - Reverse-imputed missing `Item` names for uniquely priced menu items (`Cookie` = $1.00, `Tea` = $1.50, `Coffee` = $2.00, `Salad` = $5.00).
3. **Handling Unrecoverable Values:**
   - Dropped rows where core numerical fields (`Quantity`, `Price Per Unit`, `Total Spent`) remained `NaN` after reconstruction.
   - Filled remaining missing categorical values (`Payment Method`, `Location`, and ambiguous `Item` entries) with `"Unknown"`.
   - Dropped rows with missing `Transaction Date` (`NaT`) to ensure 100% consistency across time-series and overall revenue aggregations.
4. **Validation & Feature Engineering:** Verified zero `NaN` values, zero arithmetic discrepancies, extracted `month` and `day_of_week`, and exported the final dataset to `data/cleaned_dataset.csv`.

---

## 3. Top 5 Business Findings
1. **Revenue vs. Volume Leaders Differ (Menu Performance):** `Salad` is the #1 revenue driver (**$18,220.00** from 3,644 units), while `Coffee` leads in unit volume (**3,766 units**, generating $7,532.00). Unit pricing ($5.00 vs. $2.00) drives this gap.
2. **Severe POS Logging Gaps in Location:** `Unknown` accounts for **39.63%** of all transactions (3,770 orders; $33,630.50). Among recorded orders, volume is nearly split 50/50 between `Takeaway` (30.30%) and `In-store` (30.07%), with `In-store` showing a slightly higher average spend ($9.04 vs. $8.81).
3. **Evenly Distributed Payment Preferences:** Nearly one-third (**31.59%**) of transactions lack a recorded payment method. Among known methods, `Digital Wallet` ($19,534.00), `Cash` ($19,531.00), and `Credit Card` ($19,475.50) perform almost identically (within ~0.3% of each other).
4. **Steady Year-Round Monthly Revenue:** **June** recorded the highest revenue ($7,353.00) and **February** the lowest ($6,644.00). However, February's dip is purely a 28-day calendar effect—its daily average (~$237.29/day) actually outperforms October (~$235.94/day).
5. **Flat Weekly Demand:** **Friday** leads in transaction volume (1,383 orders), while **Tuesday** achieves the highest average order value ($9.20) despite the lowest volume (1,308 orders). Overall, there is no significant weekend surge.

---

## 4. Folder Structure (`week2/`)
- `01_pandas_basics.ipynb` — Core Pandas drills: DataFrame/Series creation, inspection, `.loc`/`.iloc` indexing, boolean filtering, feature creation, and single/multi-column sorting.
- `01b_pandas_cleaning_groupby.ipynb` — Guided mini-project on synthetic sales data: deduplication, string normalization, currency parsing, missing value handling, and `groupby().agg()` summaries.
- `02_real_data_cleaning.ipynb` — End-to-end real-world data cleaning, validation, and exploratory business analysis (Q1–Q5) on `dirty_cafe_sales.csv`.
- `data/dirty_cafe_sales.csv` — Raw input dataset (10,000 rows).
- `data/cleaned_dataset.csv` — Final cleaned dataset (9,514 rows, zero `NaN`).
- `README.md` — Project overview, pipeline summary, and key business insights.
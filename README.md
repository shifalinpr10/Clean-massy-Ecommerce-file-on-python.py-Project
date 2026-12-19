# 🛒 Automated E-Commerce Sales Data Cleaning Project

## 📌 Project Overview
In this project, a raw e-commerce sales dataset was cleaned and standardized using a **reusable, automated Python (Pandas) cleaning pipeline**. Instead of writing manual, one-off scripts, this workflow is designed as a dynamic template where only the file path and column configurations need to be updated to clean any messy dataset efficiently.

---

## 📊 Dataset Summary (Before Cleaning)
* **Total Rows:** 103
* **Total Columns:** 11
* **Initial Data Types:** All 11 columns were initially stored as `object` (text) data types.
* **Duplicate Rows Found:** 1 duplicate row

### 🔍 Missing Values Breakdown
Before cleaning, missing values (null/blank cells) were identified in the following columns:

| Column Name | Missing Values Count |
| :--- | :---: |
| **Category** | 8 |
| **Quantity** | 5 |
| **Price** | 5 |
| **Total** | 4 |

---

## ⚙️ Automated Data Cleaning Pipeline
The reusable Python script automatically executes the following steps:
1. **Duplicate Removal:** Detected and removed 1 duplicate row from the dataset.
2. **Missing Value Handling:** Cleaned and resolved missing entries across `Category`, `Quantity`, `Price`, and `Total`.
3. **Text Standardization:** Trimmed leading/trailing whitespaces and applied consistent Title Case formatting across text columns.
4. **Dynamic Data Type Conversion:** Converted columns from `object` to their proper data types (`int` and `float` for numeric fields) based on configuration lists.
5. **Automated Export:** Saved the final cleaned dataset into a ready-to-use CSV file for Excel/BI reporting.

---

## 💻 Tools & Technologies Used
* **Python**
* **Pandas**
* **VS Code**

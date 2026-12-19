import os
import numpy as np
import pandas as pd

# =====================================================================
# 1. SETTINGS: HAR BAAR SIRF YAHAN APNI FILE AUR COLUMNS KI DETAILS BADLEIN
# =====================================================================

# Aapki messy file ka path (CSV ya Excel dono chalega)
input_file = ("messy_ecommerce_sales_data.csv")

# Clean file kis folder mein save karni hai (khali chhodne par purane folder mein hi save hogi)
output_folder = ("")

# Jin columns ko Title Case ('rahul sharma' -> 'Rahul Sharma') karna hai:
title_case_cols = [ "Customer_Name",  "Product", "Category",  "Payment_Method", "Status", ]

# Jin columns ko lowercase (chhote aksharon) mein rakhna hai (jaise Email):
lowercase_cols = []

# Jin columns ko Whole Number (Integer) banana hai (jaise Age, Quantity):
int_cols = ["Quantity"]

# Jin columns ko Decimal Number (Float) banana hai (jaise Price, Sales):
float_cols = ["Price","Total"]

# Jin columns mein khali (missing) jagah par 'Unknown' ya 'N/A' bharna hai:
fill_text_cols = {"ID": "N/A", "Customer_Name": "Unknown", "Order_ID": "N/A", "Order_Date": "N/A", "Product": "Unknown", "Category": "Unknown", "Quantity": "N/A", "Price": "N/A", "Payment_Method": "Unknown", "Status": "Unknown", "Total": "N/A"}

# =====================================================================
# 2. MAIN CLEANING & EXPORT ENGINE (IS CODE KO BADALNE KI ZAROORAT NAHI HAI)
# =====================================================================


def clean_and_export_data():
    try:
        # Step 1: Input file ka format check karke read karna (CSV ya Excel)
        if input_file.lower().endswith((".xlsx", ".xls")):
            df = pd.read_excel(input_file)
        else:
            try:
                df = pd.read_csv(input_file, encoding="utf-8")
            except UnicodeDecodeError:
                df = pd.read_csv(input_file, encoding="latin1")

        print(
            f"\n📥 Original Data Loaded: {df.shape[0]} rows, {df.shape[1]} columns"
        )

        # Step 2: Column ke naamon se extra spaces hatana
        df.columns = df.columns.str.strip()

        # Step 3: Puri tarah khali (Blank) rows aur columns hatana
        df.dropna(how="all", inplace=True)
        df.dropna(axis=1, how="all", inplace=True)

        # Step 4: Saare text columns se extra spaces (strip) hatana
        for col in df.select_dtypes(include="object").columns:
            df[col] = df[col].astype(str).str.strip()
            # Beech ke double spaces ko single space banana (e.g. "Rahul   Kumar" -> "Rahul Kumar")
            df[col] = df[col].str.replace(r"\s+", " ", regex=True)
            # Galat missing text ko asli NaN banana
            df[col] = df[col].replace(
                ["nan", "None", "NULL", "null", ""], np.nan
            )

        # Step 5: Duplicate rows hatana
        before_dup = len(df)
        df.drop_duplicates(inplace=True)
        print(f"🧹 Duplicates Removed: {before_dup - len(df)} rows")

        # Step 6: Missing text values ko fill karna
        for col, default_val in fill_text_cols.items():
            if col in df.columns:
                df[col] = df[col].fillna(default_val)

        # Step 7: Title Case lagana
        for col in title_case_cols:
            if col in df.columns:
                df[col] = df[col].astype(str).str.title()

        # Step 8: Lowercase lagana
        for col in lowercase_cols:
            if col in df.columns:
                df[col] = df[col].astype(str).str.lower()

        # Step 9: Integer (int) columns ko clean aur convert karna
        for col in int_cols:
            if col in df.columns:
                df[col] = (
                    pd.to_numeric(df[col], errors="coerce").fillna(0).astype(int)
                )

        # Step 10: Float (decimal) columns ko clean aur convert karna
        for col in float_cols:
            if col in df.columns:
                df[col] = (
                    df[col].astype(str).str.replace(r"[₹$,]", "", regex=True)
                )
                df[col] = (
                    pd.to_numeric(df[col], errors="coerce")
                    .fillna(0.0)
                    .round(2)
                )

        # Step 11: Index ko reset karna
        df.reset_index(drop=True, inplace=True)

        print(
            f"✅ Cleaning Complete! Final Clean Data: {df.shape[0]} rows, {df.shape[1]} columns\n"
        )
        print("👀 Clean Data Preview (Top 5 Rows):")
        print(df.head())
        print("-" * 60)

        # =====================================================================
        # 3. USER SE NAYI FILE KA NAAM AUR FORMAT POOCHNA
        # =====================================================================
        new_name = input(
            "\n📝 Nayi clean file ka naam likhein (bina .csv/.xlsx ke): "
        ).strip()
        if not new_name:
            new_name = "cleaned_data"

        print("\nKis format mein file save karni hai?")
        print("1. CSV (.csv)")
        print("2. Excel (.xlsx)")
        print("3. Text / TSV (.txt)")
        choice = input("Apna option chunein (1, 2, ya 3): ").strip()

        # Folder path set karna
        save_dir = (
            output_folder if output_folder else os.path.dirname(input_file)
        )

        if choice == "2":
            final_path = os.path.join(save_dir, f"{new_name}.xlsx")
            df.to_excel(final_path, index=False)
        elif choice == "3":
            final_path = os.path.join(save_dir, f"{new_name}.txt")
            df.to_csv(final_path, sep="\t", index=False)
        else:
            final_path = os.path.join(save_dir, f"{new_name}.csv")
            df.to_csv(final_path, index=False)

        print(f"\n🎉 Badhai ho! Aapki clean file yahan save ho gayi hai:")
        print(f"📂 {final_path}")

    except FileNotFoundError:
        print(
            "\n❌ Error: Input file nahi mili! Kripya apna 'input_file' path check karein."
        )
    except Exception as e:
        print(f"\n❌ Koi error aaya hai: {e}")


# Code ko run karein
clean_and_export_data()

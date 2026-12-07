
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Inventory Reorder Advisor",
    page_icon="📦",
    layout="wide"
)

st.title("📦 AI Inventory Reorder Advisor")

st.write("Upload your inventory CSV file.")

required_columns = [
    "sku",
    "product_name",
    "supplier",
    "stock_on_hand",
    "avg_daily_sales",
    "lead_time_days",
    "unit_cost"
]

uploaded_file = st.file_uploader(
    "Upload Inventory CSV",
    type=["csv"]
)

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    missing_columns = [
        col for col in required_columns
        if col not in df.columns
    ]

    if missing_columns:
        st.error(f"Missing columns: {missing_columns}")

    else:
        st.success("CSV validation successful!")

        numeric_columns = [
            "stock_on_hand",
            "avg_daily_sales",
            "lead_time_days",
            "unit_cost"
        ]

        for col in numeric_columns:
            df[col] = pd.to_numeric(
                df[col], errors="coerce"
            )

        if df[numeric_columns].isna().any().any():
            st.error("Please check invalid numeric values.")
        elif (df["avg_daily_sales"] < 0).any():
            st.error("Average daily sales cannot be negative.")
        else:
            df["days_of_stock_left"] = (
                df["stock_on_hand"] /
                df["avg_daily_sales"].replace(0, float("nan"))
            )

            df.loc[
                df["avg_daily_sales"] == 0,
                "days_of_stock_left"
            ] = float("inf")

            st.subheader("Inventory Analysis")
            st.dataframe(df, use_container_width=True)

            st.success("Days of stock calculated successfully!")

import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

import date_filter
import all_cat
import select_cat

st.title("BudgNExp")

monthly_budget = st.number_input(
    "Enter your monthly budget: ",
    min_value=0
)

if monthly_budget == 0:
    st.info("Enter valid Monthly budget")
    st.stop()

file = st.file_uploader(
    "Upload your expenses CSV file with mandatory columns: date, category, amount",
    type=["csv"]
)

if file is not None:
    if file.size == 0:
        st.error("Uploaded file is empty")
        st.stop()

    df = pd.read_csv(file)

    if "date" in df.columns and "category" in df.columns and "amount" in df.columns:
        df["date"] = pd.to_datetime(df["date"], errors="coerce")
        df["amount"] = pd.to_numeric(df["amount"], errors="coerce")
        df = df.dropna(subset=["category", "amount", "date"])

        if "view" not in st.session_state:
            st.session_state["view"] = None

        col1, col2 = st.columns(2)

        with col1:
            if st.button("Track Expenses by Category"):
                st.session_state["view"] = "category"

        with col2:
            if st.button("Track Expenses by Date"):
                st.session_state["view"] = "date"

        if st.session_state["view"] == "category":
            st.subheader("Category-wise Expense Tracking")

            categories = ["All"] + sorted(df["category"].unique().tolist())
            selected_category = st.selectbox(
                "Select a category",
                categories
            )

            spent = df["amount"].sum()

            if selected_category == "All":
                all_cat.allCategory(df, monthly_budget, spent)
            else:
                select_cat.selectedCategory(
                    df,
                    monthly_budget,
                    spent,
                    selected_category
                )

            if not df.empty:
                highest_spending_date = df.loc[df["amount"].idxmax(), "date"]
                highest_spending_amount = df["amount"].max()

                st.write(
                    "Your highest spending was on date",
                    highest_spending_date.date(),
                    "with an amount of",
                    highest_spending_amount
                )

        elif st.session_state["view"] == "date":
            st.subheader("Date-wise Expense Tracking")
            date_filter.date_filtering(df)

        else:
            st.info("Choose how you want to track your expenses.")

    else:
        st.error("Missing required columns")
        st.stop()
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
def allCategory(df2, month_budg, spending):
    if df2.empty:
        st.info("No valid expense data available.")
        return
    total_spending=df2["amount"].sum()
    remaining_budget=month_budg-spending
    remaining_budget_percentage=(remaining_budget/month_budg)*100
    budget_used_percentage=(spending/month_budg)*100
    highest_spending_category=df2.groupby("category")["amount"].sum().idxmax()
    st.metric("Total spending in all categories", total_spending)
    st.metric("Remaining Budget", remaining_budget)
    st.metric("Remaining Budget (%)", remaining_budget_percentage)
    st.metric("Budget Used (%)", budget_used_percentage)
    st.metric("Highest Spending Category", highest_spending_category)
    plt.figure()
    plt.barh(df2.groupby("category")["amount"].sum().index, df2.groupby("category")["amount"].sum()) #horizontal bar chart
    plt.xlabel("Amount")
    plt.ylabel("Category")
    plt.title("Expenses by Category")
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    st.pyplot(plt)
    plt.figure()
    plt.pie(df2.groupby("category")["amount"].sum(), labels=df2.groupby("category")["amount"].sum().index, autopct='%1.1f%%')
    plt.title("Expense Percentage by Category")
    st.pyplot(plt)
    plt.figure()
    plt.plot(df2["date"], df2["amount"])
    plt.xlabel("Date")  
    plt.ylabel("Amount")
    plt.title("Expenses Over Time") 
    st.pyplot(plt)
    plt.close()
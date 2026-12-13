import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
def selectedCategory(df3,month_budg, spending, selected_cat):
    df_filtered=df3[df3["category"].astype(str).str.strip()==selected_cat]
    df_filtered=df_filtered.dropna(subset=["category"])
    if df_filtered.empty:
        st.info("No valid expense data available.")
        return
    spend1=df_filtered["amount"].sum()
    df3["date"]=pd.to_datetime(df3["date"], errors="coerce")
    remaining_budget=month_budg-spending
    remaining_budget_percentage=(remaining_budget/month_budg)*100
    budget_used_percentage=(spend1/month_budg)*100
    st.metric("Spending in selected category", spend1)
    st.metric("Remaining Budget", remaining_budget)
    st.metric("Remaining Budget (%)", remaining_budget_percentage)
    st.metric(f"Budget Used in {selected_cat} (%)", budget_used_percentage)
    plt.figure()
    plt.plot(df_filtered["date"], df_filtered["amount"])
    plt.xlabel("Date")  
    plt.ylabel("Amount")
    plt.title("Expenses Over Time") 
    plt.xticks(rotation=45, ha="right")
    plt.tight_layout()
    st.pyplot(plt)
    plt.close()
    
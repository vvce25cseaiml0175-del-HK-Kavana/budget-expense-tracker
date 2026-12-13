import streamlit as st
import pandas as pd
def date_filtering(df1):
    df1["date"]=pd.to_datetime(df1["date"], errors="coerce")
    df1=df1.dropna(subset=["date"])
    final_df1=df1.copy()
    spending_date=st.date_input("Select a date to check your spending: ")
    spending_date=pd.to_datetime(spending_date)
    
    if not final_df1.empty:
        st.write("Do you want to check spending only on this date? Select Yes\n" 
                "Do you want to check spending upto this date? Select A  \n" \
                "Do you want to check spending from this date? Select B  \n" \
                "Otherwise Select no")
        choice=st.selectbox("Select your choice", ["yes", "A", "B", "no"])
        if choice.lower()=="yes":
            final_df1=df1[df1["date"]==spending_date]
            st.write("your spending on", spending_date, "is", final_df1["amount"].sum())
        elif choice.lower()=="a":
            final_df1=df1[df1["date"]<=spending_date]
            st.write("your spending upto", spending_date, "is", final_df1["amount"].sum())
        elif choice.lower()=="b":
            final_df1=df1[df1["date"]>=spending_date]
            st.write("your spending from", spending_date, "is", final_df1["amount"].sum())
        elif choice.lower()=="no":
            st.write("No spending check requested")
    else:
        st.info("No valid expense data available for the selected date.")   
    return final_df1
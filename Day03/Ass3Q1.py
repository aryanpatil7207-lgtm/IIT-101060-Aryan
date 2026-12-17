
import streamlit as st
import pandas as pd
from pandasql import sqldf

st.title("Welcome to My Streamlit")
st.subheader("In this Streamlit, we can upload CSV files and retrieve data using SQL queries.")

file = st.file_uploader("Upload CSV File", type=["csv"])

if file:
    df = pd.read_csv(file)
    st.success("CSV file uploaded successfully!")

    st.subheader("CSV Data")
    st.dataframe(df)

    sql = st.chat_input("Enter the SQL Query")

    if sql:
        try:
            result = sqldf(sql, {"df": df})

            st.subheader("SQL Query Result")
            st.dataframe(result)

        except Exception as e:
            st.error(f"SQL ERROR: {e}")

else:
    st.info("Please upload a CSV file to continue.")

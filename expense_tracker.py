import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from datetime import datetime
from typing import Any, List, cast

# 1. Page Configuration
st.set_page_config(page_title="Expense Tracker", layout="wide")

def load_data():
    try:
        df = pd.read_csv("expenses.csv")
        if "Currency" not in df.columns:
            df["Currency"] = "$"
        return df
    except FileNotFoundError:
        return pd.DataFrame(columns=["Date", "Category", "Amount", "Currency", "Description"])

df = load_data()

CURRENCY_MAP = {
    "USD ($)": "$", "EUR (€)": "€", "GBP (£)": "£", 
    "INR (₹)": "₹", "JPY (¥)": "¥", "CAD ($)": "C$",
}

# 2. Sidebar Form - FIXED: Unique Key 'add_expense_v1' prevents the crash
st.sidebar.header("Add New Expense")
with st.sidebar.form(key="add_expense_v1"):
    date = st.date_input("Date", datetime.now())
    category = st.selectbox("Category", ["Food", "Transport", "Rent", "Entertainment", "Utilities", "Other"])
    
    selected_curr_name = st.selectbox("Currency", list(CURRENCY_MAP.keys()))
    curr_sym = CURRENCY_MAP[selected_curr_name]
    
    amount = st.number_input("Amount", min_value=0.0, step=0.01)
    desc = st.text_input("Description")
    submit = st.form_submit_button("Add Expense")

if submit:
    new_data = pd.DataFrame([[date, category, amount, curr_sym, desc]], 
                            columns=["Date", "Category", "Amount", "Currency", "Description"])
    df = pd.concat([df, new_data], ignore_index=True)
    df.to_csv("expenses.csv", index=False)
    st.sidebar.success(f"Added {curr_sym}{amount}!")
    st.rerun()

# 3. Dashboard Display
st.title("💰 Personal Expense Tracker")

view_currency = st.selectbox("Select View Currency:", list(CURRENCY_MAP.values()))
filtered_df = df[df["Currency"] == view_currency]
total_spent = filtered_df["Amount"].sum()

col1, col2 = st.columns(2)
col1.metric(f"Total Spent ({view_currency})", f"{view_currency}{total_spent:,.2f}")
col2.metric("Budget Remaining", f"{view_currency}{2000 - total_spent:,.2f}")

# 4. Visuals - FIXED: 'cast' silences the Pylance error in jh3.png
st.subheader(f"Breakdown ({view_currency})")

if not filtered_df.empty:
    cat_totals = filtered_df.groupby("Category")["Amount"].sum()
    fig, ax = plt.subplots()
    
    # Cast to List[Any] to fix the Pylance error: 'list' not assignable to 'ArrayLike'
    values = cast(List[Any], cat_totals.values.tolist())
    labels = cast(List[Any], cat_totals.index.tolist())

    ax.pie(values, labels=labels, autopct='%1.1f%%', startangle=140)
    st.pyplot(fig)
else:
    st.info(f"No transactions recorded for {view_currency} yet.")

# 5. Data Table
st.subheader("All Transactions")
st.dataframe(df, use_container_width=True)

if st.button("Export to Excel"):
    df.to_excel("expense_report.xlsx", index=False)
    st.toast("Exported successfully to expense_report.xlsx!")
    # --- DELETE FUNCTIONALITY ---
st.sidebar.markdown("---")
st.sidebar.header("Delete Transaction")

if not df.empty:
    # Let user select a row index from the existing dataframe
    row_to_delete = st.sidebar.number_input("Enter Row ID to Delete", 
                                            min_value=0, 
                                            max_value=len(df)-1, 
                                            step=1)
    
    if st.sidebar.button("🗑️ Remove Selected Row"):
        # Remove the row and reset the index
        df = df.drop(df.index[row_to_delete])
        df.to_csv("expenses.csv", index=False)
        st.sidebar.error(f"Row {row_to_delete} deleted!")
        st.rerun() # Refresh to update the table and charts
else:
    st.sidebar.info("No data to delete.")
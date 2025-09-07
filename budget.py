import seaborn as sns
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import streamlit as st
import pandas as pd

if "expenses" not in st.session_state:
    try:
        st.session_state.expenses = pd.read_csv("expenses.csv")
    except FileNotFoundError:
        st.session_state.expenses = pd.DataFrame(columns=["Date", "Category", "Amount", "Description"]) 

def add_expense(date, category, amount, description):
    new_expense = pd.DataFrame([[date, category, amount, description]], 
                                columns=["Date", "Category", "Amount", "Description"])
    st.session_state.expenses = pd.concat([st.session_state.expenses, new_expense], ignore_index=True)

def load_expenses():
    try:
        st.session_state.expenses = pd.read_csv("expenses.csv")
        st.success("Expenses loaded successfully!")
    except FileNotFoundError:
        st.error("No saved expenses found.")

def save_expenses():
    st.session_state.expenses.to_csv("expenses.csv", index=False)
    st.success("Expenses saved successfully!")

def visualize_expenses():
    if not st.session_state.expenses.empty:
        fig, ax = plt.subplots(figsize=(10, 6))
        sns.barplot(data=st.session_state.expenses, x='Category', y='Amount', ax=ax,palette='viridis',legend=False)
        plt.xticks(rotation=45)
        ax.set_title("Expenses by Category")
        ax.set_ylabel("Amount",fontsize=12)
        ax.set_xlabel("Category",fontsize=12)
        for p in ax.patches:
            if isinstance(p, mpatches.Rectangle) and p.get_height() > 0:
                ax.annotate(f'{p.get_height():.2f}', 
                            (p.get_x() + p.get_width() / 2., p.get_height()), 
                            ha='center', va='bottom', fontsize=10, color='black')
        st.pyplot(fig)
    else:
        st.info("No expenses to visualize.")
    
st.title("💸Expense Tracker")
with st.sidebar:
    st.header("Add Expense")
    date = st.date_input("Date", pd.to_datetime("today"))
    category = st.selectbox("Category", ["Food", "Transport", "Rent", "Utilities", "Entertainment", "Others"])
    amount = st.number_input("Amount", min_value=0,step=10)
    description = st.text_input("Description")
    if st.button("Add Expense"):
        add_expense(date, category, amount, description)
        st.success("Expense added successfully!")
    st.header("Delete Expense")
    if not st.session_state.expenses.empty:
        delete_index = st.selectbox("Select Expense to Delete", st.session_state.expenses.index)
        if st.button("Delete Expense"):
            st.session_state.expenses = st.session_state.expenses.drop(delete_index).reset_index(drop=True)
            st.success("Expense deleted successfully!")
    st.header("File Upload")
    if st.button("Save Expenses"):
        save_expenses()
    if st.button("Load Expenses"):
        load_expenses()
st.header("Current Expenses")
expenses_display = st.session_state.expenses.copy()
expenses_display.index = expenses_display.index + 1  # Start index from 1
st.write(expenses_display)
st.header("visualization")
visualize_expenses()
    










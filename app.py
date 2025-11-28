import streamlit as st

st.set_page_config(page_title="Simple Interest Calculator", page_icon="💰")

st.title("💰 Simple Interest Calculator")

st.write("Calculate Simple Interest using the formula: **SI = (P × R × T) / 100**")

# User Inputs
principal = st.number_input("Enter Principal Amount (P)", min_value=0.0, step=100.0)
rate = st.number_input("Enter Annual Interest Rate (%) (R)", min_value=0.0, step=0.1)
time = st.number_input("Enter Time (T) in years", min_value=0.0, step=0.5)

# Calculation
if st.button("Calculate Interest"):
    simple_interest = (principal * rate * time) / 100
    total_amount = principal + simple_interest

    st.success(f"Simple Interest: ₹ {simple_interest:,.2f}")
    st.info(f"Total Amount (Principal + Interest): ₹ {total_amount:,.2f}")

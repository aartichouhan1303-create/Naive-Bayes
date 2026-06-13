import streamlit as st
import pandas as pd
import joblib

# Load Model
model = joblib.load("best_gaussian_nb_model.pkl")

st.set_page_config(page_title="Bank Churn Prediction", layout="centered")

st.title("🏦 Bank Customer Churn Prediction")
st.write("Enter customer details to predict whether the customer will churn or not.")

# Input Fields
customer_age = st.number_input("Customer Age", 18, 100, 35)
gender = st.selectbox("Gender", ["Male", "Female"])
dependent_count = st.number_input("Dependent Count", 0, 10, 2)
education_level = st.number_input("Education Level (Encoded)", 0, 6, 2)
marital_status = st.number_input("Marital Status (Encoded)", 0, 3, 1)
income_category = st.number_input("Income Category (Encoded)", 0, 5, 2)
card_category = st.number_input("Card Category (Encoded)", 0, 3, 1)
months_on_book = st.number_input("Months on Book", 1, 100, 36)

total_relationship_count = st.number_input("Total Relationship Count", 1, 10, 4)
months_inactive = st.number_input("Months Inactive (12 Months)", 0, 12, 2)
contacts_count = st.number_input("Contacts Count (12 Months)", 0, 10, 2)

credit_limit = st.number_input("Credit Limit", 0.0, 50000.0, 5000.0)
total_revolving_bal = st.number_input("Total Revolving Balance", 0.0, 50000.0, 1000.0)
avg_open_to_buy = st.number_input("Average Open To Buy", 0.0, 50000.0, 4000.0)

total_amt_chng = st.number_input("Total Amount Change Q4-Q1", 0.0, 10.0, 1.0)
total_trans_amt = st.number_input("Total Transaction Amount", 0.0, 20000.0, 3000.0)
total_trans_ct = st.number_input("Total Transaction Count", 0, 200, 50)
total_ct_chng = st.number_input("Total Count Change Q4-Q1", 0.0, 10.0, 1.0)
avg_utilization_ratio = st.number_input("Average Utilization Ratio", 0.0, 1.0, 0.3)

# Encode Gender
gender = 1 if gender == "Male" else 0

# Prediction
if st.button("Predict Churn"):

    input_data = pd.DataFrame([[
        customer_age,
        gender,
        dependent_count,
        education_level,
        marital_status,
        income_category,
        card_category,
        months_on_book,
        total_relationship_count,
        months_inactive,
        contacts_count,
        credit_limit,
        total_revolving_bal,
        avg_open_to_buy,
        total_amt_chng,
        total_trans_amt,
        total_trans_ct,
        total_ct_chng,
        avg_utilization_ratio
    ]], columns=[
        'Customer_Age', 'Gender', 'Dependent_count',
        'Education_Level', 'Marital_Status',
        'Income_Category', 'Card_Category',
        'Months_on_book', 'Total_Relationship_Count',
        'Months_Inactive_12_mon', 'Contacts_Count_12_mon',
        'Credit_Limit', 'Total_Revolving_Bal',
        'Avg_Open_To_Buy', 'Total_Amt_Chng_Q4_Q1',
        'Total_Trans_Amt', 'Total_Trans_Ct',
        'Total_Ct_Chng_Q4_Q1', 'Avg_Utilization_Ratio'
    ])

    prediction = model.predict(input_data)

    if prediction[0] == 1:
        st.error("⚠️ Customer is likely to Churn")
    else:
        st.success("✅ Customer is likely to Stay")
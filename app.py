import streamlit as st
import pandas as pd
import pickle

model = pickle.load(open('home_loan_model.pkl', 'rb'))

st.title("🏠 Home Loan Default Prediction")

st.write("Enter customer details")

income = st.number_input("Customer Income", min_value=0)

credit = st.number_input("Credit Amount", min_value=0)

employment = st.number_input("Days Employed")

if st.button("Predict"):

    input_data = pd.DataFrame({
        'AMT_INCOME_TOTAL':[income],
        'AMT_CREDIT':[credit],
        'DAYS_EMPLOYED':[employment]
    })

    prediction = model.predict(input_data)

    if prediction[0] == 1:
        st.error("High Risk Customer (Potential Defaulter)")
    else:
        st.success("Low Risk Customer")
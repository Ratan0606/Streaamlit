import streamlit as st
# x=st.radio('Are you a student',
#             options=['yes','no'])
# if x=='yes':
#     st.write("Student")
# else:
#     st.write('Not student')


import streamlit as st
import pandas as pd

st.set_page_config(page_title="Loan Approval System",
                   page_icon="🏦", layout="wide")

st.title(" Loan Approval & Credit Risk Dashboard")
st.write("Smart Loan Eligibility and Financial Analysis System")

if "data" not in st.session_state:
    st.session_state.data = []

st.sidebar.title("Loan Application")
name = st.sidebar.text_input("Customer Name")
age = st.sidebar.number_input("Age", 18, 70, 25)
salary = st.sidebar.number_input("Monthly Salary (₹)", 0, 1000000, 60000)
loan = st.sidebar.number_input("Loan Amount (₹)", 10000, 5000000, 500000)
credit = st.sidebar.slider("Credit Score", 300, 900, 750)
months = st.sidebar.selectbox("Loan Duration (Years)", [1, 2, 3, 5, 10, 15, 20])
rate = st.sidebar.slider("Interest Rate (%)", 5.0, 20.0, 10.0)

if st.sidebar.button("Check Loan Approval"):

    if name == "":
        st.sidebar.warning("Enter customer name")
    else:
        emi_rate = rate / 12 / 100
        total_months = months * 12

        emi = loan * emi_rate * (1 + emi_rate)**total_months / (
            (1 + emi_rate)**total_months - 1
        )

        if credit >= 700 and salary >= 60000 and emi <= salary * 0.4:
            status = "Approved"
            risk = "Low"
        elif credit >= 600 and salary >= 30000 and emi <= salary * 0.5:
            status = "Review"
            risk = "Medium"
        else:
            status = "Rejected"
            risk = "High"

        st.session_state.data.append({
            "Name": name,
            "Age": age,
            "Salary": salary,
            "Loan": loan,
            "Credit Score": credit,
            "EMI": round(emi, 2),
            "Status": status,
            "Risk": risk
        })

        st.success("Application Processed!")

st.subheader("📊 Loan Dashboard")

df = pd.DataFrame(st.session_state.data)

if not df.empty:

    c1, c2, c3, c4 = st.columns(4)

    c1.metric("Total Applications", len(df))
    c2.metric("Approved", (df["Status"] == "Approved").sum())
    c3.metric("Rejected", (df["Status"] == "Rejected").sum())
    c4.metric("Total Loan Amount", "₹" + str(df["Loan"].sum()))

    st.subheader("📈 Application Analysis")

    col1, col2 = st.columns(2)

    with col1:
        st.write("Loan Approval Status")
        st.bar_chart(df["Status"].value_counts())

    with col2:
        st.write("Risk Analysis")
        st.bar_chart(df["Risk"].value_counts())

    st.subheader("👥 Customer Application Records")
    st.dataframe(df, use_container_width=True)

    st.subheader("🔍 Search Customer")
    search = st.text_input("Enter customer name")

    if search:
        st.dataframe(
            df[df["Name"].str.contains(search, case=False)],
            use_container_width=True
        )

    csv = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        "Download Loan Report",
        csv,
        "loan_report.csv",
        "text/csv"
    )

else:
    st.info("Submit a loan application to view dashboard statistics.")

st.caption("Educational Loan Risk Analysis Project | Python & Streamlit")

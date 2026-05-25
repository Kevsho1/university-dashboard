import streamlit as st
import pandas as pd
import plotly.express as px

# LOAD DATA
df = pd.read_csv("university_student_data.csv")

# Clean only spaces (NO romper nombres)
df.columns = df.columns.str.strip()

# TITLE
st.title("University Student Analytics Dashboard")

# FILTERS
year = st.selectbox("Select Year", sorted(df["Year"].unique()))
term = st.selectbox("Select Term", df["Term"].unique())

filtered = df[(df["Year"] == year) & (df["Term"] == term)]

# KPI METRICS
st.subheader("Key Metrics")

col1, col2, col3 = st.columns(3)

col1.metric("Applications", int(filtered["Applications"].values[0]))
col2.metric("Admitted", int(filtered["Admitted"].values[0]))
col3.metric("Enrolled", int(filtered["Enrolled"].values[0]))

st.metric("Retention Rate (%)", float(filtered["Retention Rate (%)"].values[0]))
st.metric("Student Satisfaction (%)", float(filtered["Student Satisfaction (%)"].values[0]))

# CHART 1: Applications trend
fig1 = px.line(df, x="Year", y="Applications", color="Term")
st.plotly_chart(fig1, use_container_width=True)

# CHART 2: Retention trend
fig2 = px.line(df, x="Year", y="Retention Rate (%)", color="Term")
st.plotly_chart(fig2, use_container_width=True)

# CHART 3: Satisfaction trend
fig3 = px.line(df, x="Year", y="Student Satisfaction (%)", color="Term")
st.plotly_chart(fig3, use_container_width=True)

# CHART 4: Faculty enrollment
faculty_cols = [
    "Engineering Enrolled",
    "Business Enrolled",
    "Arts Enrolled",
    "Science Enrolled"
]

faculty_sum = df[faculty_cols].sum().reset_index()
faculty_sum.columns = ["Faculty", "Students"]

fig4 = px.bar(faculty_sum, x="Faculty", y="Students")
st.plotly_chart(fig4, use_container_width=True)
import pandas as pd
import streamlit as st
import plotly.express as px

# Page config
st.set_page_config(page_title="University Student Analytics", layout="wide")

st.title("🎓 University Student Performance Dashboard")

# Upload file
uploaded_file = st.file_uploader("Upload Student Dataset (CSV)", type=["csv"])

if uploaded_file is not None:

    df = pd.read_csv(uploaded_file)

    # Clean column names (remove accidental spaces)
    df.columns = df.columns.str.strip()

    st.subheader("📋 Raw Dataset")
    st.dataframe(df)

    # Sidebar Filters
    st.sidebar.header("🔍 Filter Options")

    department_filter = st.sidebar.multiselect(
        "Select Department",
        options=df["Department"].unique(),
        default=df["Department"].unique()
    )

    graduation_filter = st.sidebar.multiselect(
        "Select Graduation Year",
        options=sorted(df["GraduationYear"].unique()),
        default=sorted(df["GraduationYear"].unique())
    )

    filtered_df = df[
        (df["Department"].isin(department_filter)) &
        (df["GraduationYear"].isin(graduation_filter))
    ]

    st.subheader("📊 Key Metrics")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("👨‍🎓 Total Students", len(filtered_df))
    col2.metric("📈 Average GPA", round(filtered_df["GPA"].mean(), 2))
    col3.metric("🏆 Highest GPA", filtered_df["GPA"].max())
    col4.metric("⚠ Lowest GPA", filtered_df["GPA"].min())

    # Department-wise Average GPA
    st.subheader("🏫 Department-wise Average GPA")
    dept_gpa = filtered_df.groupby("Department")["GPA"].mean().reset_index()

    fig_dept = px.bar(
        dept_gpa,
        x="Department",
        y="GPA",
        color="GPA",
        title="Average GPA by Department"
    )
    st.plotly_chart(fig_dept, use_container_width=True)

    # GPA Distribution
    st.subheader("📊 GPA Distribution")
    fig_hist = px.histogram(
        filtered_df,
        x="GPA",
        nbins=20,
        title="GPA Distribution of Students"
    )
    st.plotly_chart(fig_hist, use_container_width=True)

    # Graduation Year Distribution
    st.subheader("🎓 Graduation Year Distribution")
    fig_grad = px.pie(
        filtered_df,
        names="GraduationYear",
        title="Students by Graduation Year"
    )
    st.plotly_chart(fig_grad, use_container_width=True)

    # Age vs GPA Correlation
    st.subheader("📈 Age vs GPA Analysis")
    fig_scatter = px.scatter(
        filtered_df,
        x="Age",
        y="GPA",
        color="Department",
        size="GPA",
        hover_data=["Name"],
        title="Age vs GPA by Department"
    )
    st.plotly_chart(fig_scatter, use_container_width=True)

    # Top 10 Students
    st.subheader("🏆 Top 10 Students by GPA")
    top_students = filtered_df.sort_values(by="GPA", ascending=False).head(10)
    st.dataframe(top_students)

    # AI Insight Section
    st.subheader("🧠 Smart Academic Insights")

    avg_gpa = filtered_df["GPA"].mean()

    if avg_gpa >= 3.5:
        st.success("Overall academic performance is excellent 🎉")
    elif avg_gpa >= 3.0:
        st.info("Overall performance is good 👍")
    else:
        st.warning("Overall performance needs improvement ⚠")

else:
    st.info("Please upload your CSV file to view the dashboard.")
import pandas as pd
import streamlit as st
import plotly.express as px
import plotly.figure_factory as ff

# Page Configuration
st.set_page_config(page_title="Smart Student Analytics Dashboard", layout="wide")

st.title("🎓 Smart University Student Analytics Dashboard")
st.markdown("Advanced Insights on Student Performance, Risk & Academic Trends")

# File Upload
uploaded_file = st.file_uploader("📂 Upload Student Dataset (CSV)", type=["csv"])

if uploaded_file is not None:

    # Load Data
    df = pd.read_csv(uploaded_file)
    df.columns = df.columns.str.strip()

    # Create GPA Category (NEW INSIGHT)
    def categorize_gpa(gpa):
        if gpa >= 3.5:
            return "Excellent"
        elif gpa >= 3.0:
            return "Good"
        elif gpa >= 2.5:
            return "Average"
        else:
            return "At Risk"

    df["Performance_Level"] = df["GPA"].apply(categorize_gpa)

    # Sidebar Filters
    st.sidebar.header("🔍 Dashboard Filters")

    dept = st.sidebar.multiselect(
        "Select Department",
        df["Department"].unique(),
        default=df["Department"].unique()
    )

    year = st.sidebar.multiselect(
        "Select Graduation Year",
        sorted(df["GraduationYear"].unique()),
        default=sorted(df["GraduationYear"].unique())
    )

    search_student = st.sidebar.text_input("🔎 Search Student Name")

    filtered_df = df[
        (df["Department"].isin(dept)) &
        (df["GraduationYear"].isin(year))
    ]

    if search_student:
        filtered_df = filtered_df[
            filtered_df["Name"].str.contains(search_student, case=False)
        ]

    # ================= KPI METRICS =================
    st.subheader("📊 Key Performance Indicators")

    col1, col2, col3, col4, col5 = st.columns(5)

    col1.metric("👨‍🎓 Total Students", len(filtered_df))
    col2.metric("📈 Average GPA", round(filtered_df["GPA"].mean(), 2))
    col3.metric("🏆 Highest GPA", filtered_df["GPA"].max())
    col4.metric("⚠ Low GPA Students", len(filtered_df[filtered_df["GPA"] < 2.5]))
    col5.metric("🎯 Excellent Students", len(filtered_df[filtered_df["GPA"] >= 3.5]))

    # ================= DEPARTMENT ANALYSIS =================
    st.subheader("🏫 Department Performance Ranking")
    dept_gpa = filtered_df.groupby("Department")["GPA"].mean().reset_index().sort_values(by="GPA", ascending=False)

    fig_dept = px.bar(
        dept_gpa,
        x="Department",
        y="GPA",
        color="GPA",
        title="Average GPA by Department (Ranking)"
    )
    st.plotly_chart(fig_dept, use_container_width=True)

    # ================= PERFORMANCE DISTRIBUTION =================
    st.subheader("📊 Student Performance Category Distribution")
    perf_count = filtered_df["Performance_Level"].value_counts().reset_index()
    perf_count.columns = ["Performance_Level", "Count"]

    fig_perf = px.pie(
        perf_count,
        names="Performance_Level",
        values="Count",
        title="Performance Level Breakdown"
    )
    st.plotly_chart(fig_perf, use_container_width=True)

    # ================= AGE VS GPA =================
    st.subheader("📈 Age vs GPA Correlation Analysis")
    fig_scatter = px.scatter(
        filtered_df,
        x="Age",
        y="GPA",
        color="Department",
        size="GPA",
        hover_data=["Name", "GraduationYear"],
        title="Age Impact on GPA by Department"
    )
    st.plotly_chart(fig_scatter, use_container_width=True)

    # ================= GRADUATION RISK ANALYSIS =================
    st.subheader("⚠ Graduation Risk Analysis (Low GPA < 2.5)")
    risk_students = filtered_df[filtered_df["GPA"] < 2.5]

    if len(risk_students) > 0:
        st.warning(f"{len(risk_students)} students are academically at risk!")
        st.dataframe(risk_students[["Name", "Department", "GPA", "GraduationYear"]])
    else:
        st.success("No students at academic risk 🎉")

    # ================= TOP & BOTTOM PERFORMERS =================
    colA, colB = st.columns(2)

    with colA:
        st.subheader("🏆 Top 10 Students (Highest GPA)")
        top_students = filtered_df.sort_values(by="GPA", ascending=False).head(10)
        st.dataframe(top_students[["Name", "Department", "GPA"]])

    with colB:
        st.subheader("📉 Bottom 10 Students (Lowest GPA)")
        low_students = filtered_df.sort_values(by="GPA", ascending=True).head(10)
        st.dataframe(low_students[["Name", "Department", "GPA"]])

    # ================= GRADUATION YEAR TREND =================
    st.subheader("🎓 Students Distribution by Graduation Year")
    grad_fig = px.histogram(
        filtered_df,
        x="GraduationYear",
        color="Department",
        title="Graduation Year vs Department Distribution"
    )
    st.plotly_chart(grad_fig, use_container_width=True)

    # ================= CORRELATION HEATMAP =================
    st.subheader("🧠 Correlation Heatmap (Deep Insight)")
    corr = filtered_df[["Age", "GPA", "GraduationYear"]].corr()

    heatmap = ff.create_annotated_heatmap(
        z=corr.values,
        x=list(corr.columns),
        y=list(corr.columns),
        annotation_text=corr.round(2).values,
        showscale=True
    )
    st.plotly_chart(heatmap, use_container_width=True)

    # ================= DOWNLOAD DATA =================
    st.subheader("📥 Download Filtered Dataset")
    csv = filtered_df.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="Download Filtered Data as CSV",
        data=csv,
        file_name="filtered_students.csv",
        mime="text/csv",
    )

else:
    st.info("👆 Upload your student CSV dataset to generate the smart dashboard.")
import pandas as pd
import streamlit as st
import plotly.express as px
import numpy as np
import plotly.figure_factory as ff

# Page Config
st.set_page_config(page_title="AI University Analytics System", layout="wide")

st.title("🎓 AI-Powered University Multi-Course Analytics Dashboard")
st.markdown("Advanced Insights for BCA | BTech | MCA | BBA | BCom | Data Science")

# Upload Dataset
uploaded_file = st.file_uploader("📂 Upload Student Dataset (CSV)", type=["csv"])

if uploaded_file is not None:

    df = pd.read_csv(uploaded_file)
    df.columns = df.columns.str.strip()

    # ===================== GENERATE ADVANCED ACADEMIC FIELDS =====================
    np.random.seed(42)

    courses = ["BCA", "BTech", "MCA", "BBA", "BCom", "Data Science"]
    semesters = list(range(1, 9))

    df["Course"] = np.random.choice(courses, len(df))
    df["Semester"] = np.random.choice(semesters, len(df))
    df["Attendance (%)"] = np.random.randint(60, 100, len(df))
    df["Internal Marks"] = np.random.randint(20, 40, len(df))
    df["External Marks"] = np.random.randint(40, 100, len(df))
    df["Total Marks"] = df["Internal Marks"] + df["External Marks"]
    df["Backlogs"] = np.random.randint(0, 5, len(df))
    df["Placement Score"] = (df["GPA"] * 25) + (df["Attendance (%)"] * 0.5) - (df["Backlogs"] * 5)

    # Performance Category
    def performance(gpa):
        if gpa >= 3.7:
            return "Excellent"
        elif gpa >= 3.0:
            return "Good"
        elif gpa >= 2.5:
            return "Average"
        else:
            return "At Risk"

    df["Performance Level"] = df["GPA"].apply(performance)

    # ===================== SIDEBAR FILTERS =====================
    st.sidebar.header("🎛 Advanced Filters")

    course_filter = st.sidebar.multiselect("Select Course", df["Course"].unique(), default=df["Course"].unique())
    dept_filter = st.sidebar.multiselect("Select Department", df["Department"].unique(), default=df["Department"].unique())
    semester_filter = st.sidebar.multiselect("Select Semester", sorted(df["Semester"].unique()), default=sorted(df["Semester"].unique()))

    filtered_df = df[
        (df["Course"].isin(course_filter)) &
        (df["Department"].isin(dept_filter)) &
        (df["Semester"].isin(semester_filter))
    ]

    # ===================== ADVANCED KPI METRICS =====================
    st.subheader("📊 AI Academic KPI Dashboard")

    col1, col2, col3, col4, col5, col6 = st.columns(6)

    col1.metric("👨‍🎓 Total Students", len(filtered_df))
    col2.metric("🎓 Avg GPA", round(filtered_df["GPA"].mean(), 2))
    col3.metric("📚 Avg Attendance", round(filtered_df["Attendance (%)"].mean(), 1))
    col4.metric("⚠ At Risk Students", len(filtered_df[filtered_df["GPA"] < 2.5]))
    col5.metric("🏆 Placement Eligible", len(filtered_df[filtered_df["Placement Score"] > 120]))
    col6.metric("📉 Students with Backlogs", filtered_df["Backlogs"].sum())

    # ===================== COURSE-WISE PERFORMANCE =====================
    st.subheader("🎯 Course-wise Performance Analytics")
    course_perf = filtered_df.groupby("Course")["GPA"].mean().reset_index()

    fig_course = px.bar(course_perf, x="Course", y="GPA", color="GPA", title="Average GPA by Course")
    st.plotly_chart(fig_course, use_container_width=True)

    # ===================== SEMESTER TREND ANALYSIS =====================
    st.subheader("📈 Semester Performance Trend")
    sem_trend = filtered_df.groupby("Semester")["GPA"].mean().reset_index()
    fig_sem = px.line(sem_trend, x="Semester", y="GPA", markers=True, title="GPA Trend Across Semesters")
    st.plotly_chart(fig_sem, use_container_width=True)

    # ===================== ATTENDANCE VS GPA (DEEP INSIGHT) =====================
    st.subheader("🧠 Attendance Impact on GPA")
    fig_att = px.scatter(
        filtered_df,
        x="Attendance (%)",
        y="GPA",
        color="Course",
        size="Placement Score",
        hover_data=["Name"],
        title="Attendance vs GPA Correlation"
    )
    st.plotly_chart(fig_att, use_container_width=True)

    # ===================== RISK ANALYSIS =====================
    st.subheader("⚠ Academic Risk & Backlog Analysis")
    risk_df = filtered_df[(filtered_df["GPA"] < 2.5) | (filtered_df["Backlogs"] >= 3)]
    st.dataframe(risk_df[["Name", "Course", "GPA", "Backlogs", "Attendance (%)"]])

    # ===================== TOP PERFORMERS =====================
    st.subheader("🏆 Top 15 University Rankers")
    top_rankers = filtered_df.sort_values(by="GPA", ascending=False).head(15)
    st.dataframe(top_rankers[["Name", "Course", "Department", "GPA", "Placement Score"]])

    # ===================== HEATMAP =====================
    st.subheader("📊 Advanced Correlation Heatmap")
    corr = filtered_df[["GPA", "Attendance (%)", "Internal Marks", "External Marks", "Backlogs", "Placement Score"]].corr()
    heatmap = ff.create_annotated_heatmap(
        z=corr.values,
        x=list(corr.columns),
        y=list(corr.columns),
        annotation_text=corr.round(2).values,
        showscale=True
    )
    st.plotly_chart(heatmap, use_container_width=True)

    # ===================== AI SMART INSIGHTS =====================
    st.subheader("🤖 AI Smart Insights Engine")

    avg_gpa = filtered_df["GPA"].mean()
    avg_att = filtered_df["Attendance (%)"].mean()

    if avg_gpa > 3.5 and avg_att > 85:
        st.success("University performance is outstanding with high academic consistency 🎉")
    elif avg_gpa > 3.0:
        st.info("Overall academic performance is stable and above average 📘")
    else:
        st.warning("Academic performance needs improvement. Risk of low placements ⚠")

    # Download Enhanced Dataset
    st.subheader("📥 Download Enhanced AI Dataset")
    st.download_button(
        "Download Full Enhanced Dataset",
        filtered_df.to_csv(index=False),
        file_name="enhanced_university_data.csv",
        mime="text/csv"
    )

else:
    st.info("👆 Upload your dataset to launch the AI University Analytics System")
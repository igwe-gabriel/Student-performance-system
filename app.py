import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from database import (
    initialize_database,
    add_student,
    add_result,
    get_students,
    get_results
)

from analytics import (
    analyse_results,
    subject_performance,
    class_performance,
    top_students
)


# PAGE CONFIGURATION
st.set_page_config(
    page_title="Student Performance Analytics",
    page_icon="🎓",
    layout="wide"
)

# INITIALIZE DATABASE
initialize_database()

# LOAD DATA
students = get_students()
results = get_results()
data = analyse_results(results)


# SIDEBAR
st.sidebar.title("🎓 EduAnalytics")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Students",
        "Record Results",
        "Analytics",
        "Reports"
    ]
)


# DASHBOARD
if page == "Dashboard":

    st.title("Student Performance Dashboard")

    st.write(
        "Monitor academic performance and student progress."
    )

    students = get_students()
    results = get_results()
    data = analyse_results(results)

    col1, col2, col3, col4 = st.columns(4)

    total_students = len(students)

    total_results = len(results)

    average_score = (
        results["score"].mean()
        if not results.empty else 0
    )

    pass_rate = (
        (results["score"] >= 40).mean() * 100
        if not results.empty else 0
    )

    col1.metric("Total Students", total_students)
    col2.metric("Results Recorded", total_results)
    col3.metric("Average Score", f"{average_score:.1f}%")
    col4.metric("Pass Rate", f"{pass_rate:.1f}%")

    st.divider()

    if not data.empty:

        st.subheader("Subject Performance")

        subject_data = subject_performance(data)

        st.bar_chart(
            subject_data.set_index("subject")[
                "average_score"
            ]
        )

        st.subheader("Grade Distribution")

        grade_counts = (
            data["grade"]
            .value_counts()
            .reindex(
                ["A", "B", "C", "D", "E", "F"],
                fill_value=0
            )
        )

        fig, ax = plt.subplots()

        ax.pie(
            grade_counts,
            labels=grade_counts.index,
            autopct="%1.1f%%",
            startangle=90
        )

        ax.set_title("Student Grade Distribution")

        st.pyplot(fig)

        plt.close(fig)

    else:

        st.info(
            "No examination results available yet. "
            "Register students and record their results."
        )


# STUDENT MANAGEMENT
elif page == "Students":

    st.title("Student Management")

    st.subheader("Register New Student")

    with st.form("student_form"):

        name = st.text_input("Full Name")

        email = st.text_input("Email Address")

        class_name = st.selectbox(
            "Class",
            ["JSS1", "JSS2", "JSS3",
             "SS1", "SS2", "SS3"]
        )

        submitted = st.form_submit_button(
            "Register Student"
        )

        if submitted:

            if name.strip() and email.strip():

                success = add_student(
                    name.strip(),
                    class_name,
                    email.strip().lower()
                )

                if success:
                    st.success(
                        "Student registered successfully!"
                    )
                    st.rerun()

                else:
                    st.error(
                        "This email is already registered."
                    )

            else:
                st.warning(
                    "Please complete all the fields."
                )

    st.divider()

    st.subheader("Registered Students")

    students = get_students()

    st.dataframe(
        students,
        use_container_width=True,
        hide_index=True
    )


# RECORD RESULTS
elif page == "Record Results":

    st.title("Examination Result Management")

    students = get_students()

    if students.empty:
        st.warning(
            "Please register a student before recording results."
        )

    else:

        with st.form("result_form"):

            student_options = {
                f"{row.full_name} ({row.class_name})": row.id
                for row in students.itertuples()
            }

            selected_student = st.selectbox(
                "Select Student",
                list(student_options.keys())
            )

            subject = st.selectbox(
                "Subject",
                [
                    "Mathematics",
                    "English Language",
                    "Physics",
                    "Chemistry",
                    "Biology",
                    "Computer Science",
                    "Economics"
                ]
            )

            score = st.number_input(
                "Examination Score",
                min_value=0.0,
                max_value=100.0,
                value=50.0,
                step=1.0
            )

            term = st.selectbox(
                "Academic Term",
                [
                    "First Term",
                    "Second Term",
                    "Third Term"
                ]
            )

            submitted = st.form_submit_button(
                "Save Result"
            )

            if submitted:

                success = add_result(
                    student_options[selected_student],
                    subject,
                    score,
                    term
                )

                if success:

                    st.success(
                        "Examination result saved successfully!"
                    )

                    st.rerun()

                else:

                    st.error(
                        "A result for this subject and term "
                        "already exists for this student."
                    )


# ANALYTICS
elif page == "Analytics":

    st.title("Academic Performance Analytics")

    results = get_results()
    data = analyse_results(results)

    if data.empty:

        st.info("No results available for analysis.")

    else:

        st.subheader("Top Performing Students")

        ranking = top_students(data)

        st.dataframe(
            ranking,
            use_container_width=True,
            hide_index=True
        )

        st.subheader("Class Performance")

        classes = class_performance(data)

        st.bar_chart(
            classes.set_index("class_name")[
                "average_score"
            ]
        )

        st.subheader("Subject Performance")

        subjects = subject_performance(data)

        st.dataframe(
            subjects,
            use_container_width=True,
            hide_index=True
        )


# REPORTS
elif page == "Reports":

    st.title("Academic Reports")

    results = get_results()
    data = analyse_results(results)

    if data.empty:

        st.info("There are no reports to download yet.")

    else:

        st.subheader("Student Examination Reports")

        st.dataframe(
            data,
            use_container_width=True,
            hide_index=True
        )

        csv = data.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="Download CSV Report",
            data=csv,
            file_name="student_performance_report.csv",
            mime="text/csv"
        )

st.sidebar.divider()

st.sidebar.caption(
    "Student Performance Analytics System | Python Project"
)
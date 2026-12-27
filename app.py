import streamlit as st

from database import (
    create_table,
    add_subject,
    get_subjects,
    create_attendance_table,
    mark_attendance,
    get_attendance,
    get_attendance_summary,
    update_subject,
    delete_subject
)


# Application Configuration

st.set_page_config(
    page_title="Student Life OS",
    page_icon="📚",
    layout="wide"
)


# Initialize Database

create_table()
create_attendance_table()


# Sidebar Navigation

st.sidebar.title("📚 Student Life OS")
st.sidebar.caption(
    "Your personal academic companion. Navigate and Conquer!"
)

st.sidebar.divider()

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "🏠 Dashboard",
        "📚 Subjects",
        "📊 Attendance",
        "📝 Assignments",
        "📅 Study Planner",
        "⚙️ Settings",
        "ℹ️ About"
    ]
)

st.sidebar.divider()
st.sidebar.caption("Study. Organize. Excel. ✨")



# Dashboard Page

if page == "🏠 Dashboard":

    st.title("Student Life OS 📚")
    st.subheader("Study. Organize. Excel.")

    st.write(
        "Your personal space to organize your academic life."
    )

    # Personal Welcome

    name = st.text_input(
        "What should we call you?",
        key="dashboard_name"
    )

    if name.strip():
        st.success(f"Welcome back, {name}! ✨")
    else:
        st.info("Welcome! Your Academic Quest starts here.")

    st.divider()

    # Academic Overview

    st.header("Your Academic Overview")

    subjects = get_subjects()
    summary = get_attendance_summary()

    total_subjects = len(subjects)

    total_lectures = sum(
        subject[1] for subject in summary
    )

    total_present = sum(
        subject[2] or 0 for subject in summary
    )

    if total_lectures > 0:
        overall_percentage = (
            total_present / total_lectures
        ) * 100
    else:
        overall_percentage = 0

    # Metric Cards

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Subjects",
        total_subjects
    )

    col2.metric(
        "Total Lectures",
        total_lectures
    )

    col3.metric(
        "Overall Attendance",
        f"{overall_percentage:.1f}%"
    )

    st.divider()

    # Your Subjects

    st.header("Your Subjects")

    if subjects:

        for subject in subjects:
            st.write(f"📚 {subject[1]}")

    else:
        st.info(
            "You haven't added any subjects yet. "
            "Visit the Subjects page to get started!"
        )

    st.divider()

    # Daily Motivation

    st.header("A Little Motivation")

    st.info(
        "Small progress is still progress. "
        "Keep showing up for your goals. 💜"
    )



# Subjects Page

elif page == "📚 Subjects":

    st.title("📚 Manage Your Subjects")

    # Add New Subject

    st.subheader("Add a New Subject")

    new_subject = st.text_input("Enter a new subject:")

    if st.button("Add Subject", key="add_subject"):

        if new_subject.strip():

            result = add_subject(new_subject.strip())

            if result:
                st.success("Subject added successfully!")
                st.rerun()

            else:
                st.warning("This subject already exists.")

        else:
            st.warning("Please enter a subject name.")

    st.divider()

    # Edit Existing Subject

    st.subheader("Edit a Subject")

    subjects = get_subjects()

    if subjects:

        subject_options = {
            f"{subject[1]} (ID: {subject[0]})": subject[0]
            for subject in subjects
        }

        selected_subject = st.selectbox(
            "Select subject to edit:",
            list(subject_options.keys()),
            key="edit_subject"
        )

        new_name = st.text_input(
            "Enter new subject name:",
            key="new_subject_name"
        )

        if st.button("Update Subject", key="update_subject"):

            if new_name.strip():

                result = update_subject(
                    subject_options[selected_subject],
                    new_name.strip()
                )

                if result:
                    st.success("Subject updated successfully!")
                    st.rerun()

                else:
                    st.warning(
                        "A subject with this name already exists."
                    )

            else:
                st.warning("Please enter a subject name.")

    else:
        st.info("No subjects available to edit.")

    st.divider()

    # Display Saved Subjects

    st.subheader("Your Saved Subjects")

    subjects = get_subjects()

    if subjects:

        for subject in subjects:
            st.write(
                f"📚 ID: {subject[0]} | Name: {subject[1]}"
            )

    else:
        st.info("No subjects added yet. Start by adding one!")

    st.divider()

    # Delete Existing Subject

    st.subheader("Delete a Subject")

    subjects = get_subjects()

    if subjects:

        delete_options = {
            f"{subject[1]} (ID: {subject[0]})": subject[0]
            for subject in subjects
        }

        selected_to_delete = st.selectbox(
            "Select subject to delete:",
            list(delete_options.keys()),
            key="delete_subject"
        )

        confirm_delete = st.checkbox(
            "I understand that deleting this subject "
            "will also delete its attendance history."
        )

        if st.button("Delete Subject", key="delete_subject_button"):

            if confirm_delete:

                delete_subject(
                    delete_options[selected_to_delete]
                )

                st.success(
                    "Subject and its attendance history deleted."
                )
                st.rerun()

            else:
                st.warning("Please confirm before deleting.")

    else:
        st.info("No subjects available to delete.")


# Attendance Page

elif page == "📊 Attendance":

    st.title("📊 Attendance Tracker")

    st.write(
        "Track your lectures and monitor your attendance."
    )

    st.divider()

    # Mark Attendance

    st.header("Mark Your Attendance")

    subjects = get_subjects()

    if subjects:

        subject_options = {
            subject[1]: subject[0]
            for subject in subjects
        }

        selected_subject = st.selectbox(
            "Select Subject:",
            list(subject_options.keys()),
            key="attendance_subject"
        )

        lecture_date = st.date_input(
            "Lecture Date:",
            key="lecture_date"
        )

        status = st.radio(
            "Attendance Status:",
            ["Present", "Absent"],
            horizontal=True
        )

        if st.button(
            "Save Attendance",
            key="save_attendance"
        ):

            mark_attendance(
                subject_options[selected_subject],
                str(lecture_date),
                status
            )

            st.success("Attendance recorded successfully!")
            st.rerun()

    else:
        st.info(
            "Please add a subject before recording attendance."
        )

    st.divider()

    # Attendance Summary

    st.header("Your Attendance Overview")

    summary = get_attendance_summary()

    total_lectures = sum(
        subject[1] for subject in summary
    )

    total_present = sum(
        subject[2] or 0 for subject in summary
    )

    if total_lectures > 0:

        overall_percentage = (
            total_present / total_lectures
        ) * 100

    else:
        overall_percentage = 0

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Overall Attendance",
        f"{overall_percentage:.1f}%"
    )

    col2.metric(
        "Total Lectures",
        total_lectures
    )

    col3.metric(
        "Lectures Attended",
        total_present
    )

    st.divider()

    # Subject-wise Attendance

    st.header("Subject-wise Attendance")

    for subject in summary:

        subject_name = subject[0]
        total_lectures = subject[1]
        present_lectures = subject[2] or 0

        st.subheader(subject_name)

        if total_lectures > 0:

            percentage = (
                present_lectures / total_lectures
            ) * 100

            st.progress(percentage / 100)

            st.write(
                f"**{percentage:.2f}%** attendance"
            )

            st.caption(
                f"{present_lectures} Present out of "
                f"{total_lectures} lectures"
            )

        else:
            st.info("No lectures recorded yet.")

    st.divider()

    # Attendance History

    st.header("Your Attendance History")

    records = get_attendance()

    if records:

        attendance_data = []

        for record in records:

            attendance_data.append({
                "Lecture ID": record[0],
                "Subject": record[1],
                "Date": record[2],
                "Status": record[3]
            })

        st.dataframe(
            attendance_data,
            use_container_width=True,
            hide_index=True
        )

    else:
        st.info("No attendance records yet.")


# Assignments Page

elif page == "📝 Assignments":

    st.title("Assignment Manager")

    st.info("Assignment management is coming soon!")


# Study Planner Page

elif page == "📅 Study Planner":

    st.title("Study Planner")

    st.info("Your study planner is coming soon!")


# Settings Page

elif page == "⚙️ Settings":

    st.title("Settings")

    st.info(
        "Application settings will be available here soon."
    )


# About Page

elif page == "ℹ️ About":

    st.title("About Student Life OS")

    st.write(
        "A student-focused academic management application "
        "built with Python, designed to simplify attendance tracking, "
        "assignment management, and study planning."
    )

    st.caption("Built by a student, for students. 💜")
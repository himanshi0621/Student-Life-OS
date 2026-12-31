import streamlit as st
import calendar
from datetime import date
from database import (
    create_table,
    add_subject,
    get_subjects,
    create_attendance_table,
    mark_attendance,
    get_attendance,
    get_attendance_summary,
    update_subject,
    delete_subject,
    create_assignments_table,
    add_assignment,
    get_assignments,
    update_assignment_status,
    delete_assignment,
    create_study_tasks_table,
    add_study_task,
    get_study_tasks,
    update_study_task_status,
    delete_study_task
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
create_assignments_table()
create_study_tasks_table()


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
        "🗓️ Calendar",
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
    assignments = get_assignments()
    tasks = get_study_tasks()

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

    # Upcoming Assignment Deadlines

    st.header("⏰ Upcoming Assignment Deadlines")

    today = date.today()

    upcoming_assignments = [
        assignment
        for assignment in assignments
        if assignment[5] == "Pending"
        and date.fromisoformat(assignment[4]) >= today
    ]

    if upcoming_assignments:

        for assignment in upcoming_assignments[:5]:

            assignment_title = assignment[2]
            subject_name = assignment[1]
            due_date = assignment[4]

            with st.container(border=True):

                st.markdown(f"**{assignment_title}**")
                st.caption(f"📚 {subject_name}")
                st.write(f"📅 Deadline: {due_date}")

    else:
        st.success("No upcoming assignment deadlines! 🎉")

    # Upcoming Study Sessions

    st.header("📖 Upcoming Study Sessions")

    today = date.today()

    upcoming_sessions = [
        task
        for task in tasks
        if task[5] == "Pending"
        and date.fromisoformat(task[4]) >= today
    ]

    if upcoming_sessions:

        for task in upcoming_sessions[:5]:

            task_title = task[2]
            subject_name = task[1]
            study_date = task[4]

            with st.container(border=True):

                st.markdown(f"**{task_title}**")
                st.caption(f"📚 {subject_name}")
                st.write(f"📅 Scheduled for: {study_date}")

    else:
        st.info("No upcoming study sessions. Time to plan some! 📚")


    # Today's Overview

    st.divider()
    st.header("📅 Today's Overview")

    today_assignments = [
        assignment
        for assignment in assignments
        if assignment[5] == "Pending"
        and date.fromisoformat(assignment[4]) == today
    ]

    today_sessions = [
        task
        for task in tasks
        if task[5] == "Pending"
        and date.fromisoformat(task[4]) == today
    ]

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("📝 Assignments Due Today")

        if today_assignments:

            for assignment in today_assignments:
                st.write(f"• {assignment[2]}")
                st.caption(f"📚 {assignment[1]}")

        else:
            st.success("No assignments due today!")

    with col2:

        st.subheader("📖 Study Sessions Today")

        if today_sessions:

            for task in today_sessions:
                st.write(f"• {task[2]}")
                st.caption(f"📚 {task[1]}")

        else:
            st.info("No study sessions planned for today.")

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


# Calendar Page

elif page == "🗓️ Calendar":

    st.title("🗓️ Academic Calendar")
    st.subheader("Your assignments and study sessions, all in one place.")

    st.divider()

    # Fetch existing academic events
    assignments = get_assignments()
    tasks = get_study_tasks()

    # Select month and year
    today = date.today()

    col1, col2 = st.columns(2)

    with col1:
        selected_month = st.selectbox(
            "Select Month",
            list(range(1, 13)),
            index=today.month - 1,
            format_func=lambda month: calendar.month_name[month],
            key="calendar_month"
        )

    with col2:
        selected_year = st.selectbox(
            "Select Year",
            list(range(today.year - 1, today.year + 4)),
            index=1,
            key="calendar_year"
        )

    # Prepare event dates
    assignment_dates = {}
    study_dates = {}

    for assignment in assignments:
        event_date = date.fromisoformat(assignment[4])

        assignment_dates.setdefault(event_date, []).append(assignment)

    for task in tasks:
        event_date = date.fromisoformat(task[4])

        study_dates.setdefault(event_date, []).append(task)

    # Selected calendar date
    if "calendar_selected_date" not in st.session_state:
        st.session_state.calendar_selected_date = today

    selected_date = st.session_state.calendar_selected_date

    # Keep selected date within the displayed month
    if (
        selected_date.month != selected_month
        or selected_date.year != selected_year
    ):
        selected_date = date(selected_year, selected_month, 1)
        st.session_state.calendar_selected_date = selected_date

    st.divider()
    st.markdown("""
    <style>
    @media (max-width: 768px) {

        /* Keep calendar columns in one horizontal row */
        .st-key-calendar_weekdays [data-testid="stHorizontalBlock"],
        .st-key-calendar_week_0 [data-testid="stHorizontalBlock"],
        .st-key-calendar_week_1 [data-testid="stHorizontalBlock"],
        .st-key-calendar_week_2 [data-testid="stHorizontalBlock"],
        .st-key-calendar_week_3 [data-testid="stHorizontalBlock"],
        .st-key-calendar_week_4 [data-testid="stHorizontalBlock"],
        .st-key-calendar_week_5 [data-testid="stHorizontalBlock"] {
            flex-wrap: nowrap !important;
            gap: 4px !important;
        }

        /* Give all seven columns equal space */
        .st-key-calendar_weekdays [data-testid="column"],
        .st-key-calendar_week_0 [data-testid="column"],
        .st-key-calendar_week_1 [data-testid="column"],
        .st-key-calendar_week_2 [data-testid="column"],
        .st-key-calendar_week_3 [data-testid="column"],
        .st-key-calendar_week_4 [data-testid="column"],
        .st-key-calendar_week_5 [data-testid="column"] {
            min-width: 0 !important;
            flex: 1 1 0% !important;
        }

        /* Make calendar buttons fit their cells */
        .st-key-calendar_week_0 button,
        .st-key-calendar_week_1 button,
        .st-key-calendar_week_2 button,
        .st-key-calendar_week_3 button,
        .st-key-calendar_week_4 button,
        .st-key-calendar_week_5 button {
            padding: 4px 0 !important;
            font-size: 13px !important;
            min-height: 42px !important;
        }

    }
    </style>
    """, unsafe_allow_html=True)
    
    st.markdown("### 📅 Monthly Calendar")

    # Weekday headings
    weekdays = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]

    with st.container(key="calendar_weekdays"):

        weekday_columns = st.columns(7)

        for column, weekday in zip(weekday_columns, weekdays):
            with column:
                st.markdown(
                    f"<div style='text-align:center; font-size:13px;'>"
                    f"**{weekday}**</div>",
                    unsafe_allow_html=True
                )

    # Generate monthly calendar
    month_weeks = calendar.monthcalendar(
        selected_year,
        selected_month
    )

    for week_index, week in enumerate(month_weeks):

        with st.container(key=f"calendar_week_{week_index}"):

            day_columns = st.columns(7)

            for day_index, day_number in enumerate(week):

                with day_columns[day_index]:

                    if day_number == 0:
                        st.write(" ")

                    else:
                        current_date = date(
                            selected_year,
                            selected_month,
                            day_number
                        )

                        markers = ""

                        if current_date in assignment_dates:
                            markers += " 📝"

                        if current_date in study_dates:
                            markers += " 📚"

                        button_label = f"{day_number}{markers}"

                        if st.button(
                            button_label,
                            key=f"calendar_{selected_year}_{selected_month}_{day_number}",
                            use_container_width=True
                        ):
                            st.session_state.calendar_selected_date = current_date
                            st.rerun()

    st.caption(
        "📝 Assignment deadline    |    📚 Study session"
    )

    st.divider()

    # Selected date agenda
    selected_date = st.session_state.calendar_selected_date

    st.markdown(
        f"### 📌 Events for {selected_date.strftime('%d %B %Y')}"
    )

    selected_assignments = assignment_dates.get(selected_date, [])
    selected_tasks = study_dates.get(selected_date, [])

    col1, col2 = st.columns(2)

    with col1:

        st.subheader("📝 Assignments")

        if selected_assignments:

            for assignment in selected_assignments:

                st.markdown(f"**{assignment[2]}**")
                st.caption(f"📚 {assignment[1]}")
                st.write(f"Status: {assignment[5]}")

        else:
            st.info("No assignments due on this date.")

    with col2:

        st.subheader("📚 Study Sessions")

        if selected_tasks:

            for task in selected_tasks:

                st.markdown(f"**{task[2]}**")
                st.caption(f"📚 {task[1]}")
                st.write(f"Status: {task[5]}")

        else:
            st.info("No study sessions planned for this date.")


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

    st.title("📝 Assignment Manager")
    st.write("Keep track of your college assignments and deadlines.")

    st.divider()

    # Add a New Assignment

    st.subheader("➕ Add a New Assignment")

    subjects = get_subjects()

    if subjects:

        with st.form("assignment_form"):

            subject_options = {
                subject[1]: subject[0]
                for subject in subjects
            }

            selected_subject = st.selectbox(
                "Select Subject",
                list(subject_options.keys())
            )

            title = st.text_input("Assignment Title")

            description = st.text_area(
                "Assignment Description (Optional)"
            )

            due_date = st.date_input("Submission Deadline")

            submitted = st.form_submit_button("Add Assignment")

            if submitted:

                if title.strip():

                    success = add_assignment(
                        subject_options[selected_subject],
                        title.strip(),
                        description.strip(),
                        str(due_date)
                    )

                    if success:
                        st.success("Assignment added successfully!")
                        st.rerun()
                    else:
                        st.warning("This assignment already exists!")

                else:
                    st.warning("Please enter an assignment title.")

    else:
        st.info("Please add a subject before creating an assignment.")

    # Display Saved Assignments

    st.divider()

    st.subheader("📋 Your Assignments")

    assignments = get_assignments()

    if assignments:

        today = date.today()

        total_assignments = len(assignments)

        completed_count = sum(
            1 for a in assignments if a[5] == "Completed"
        )

        pending_count = sum(
            1 for a in assignments if a[5] == "Pending"
        )

        overdue_count = sum(
            1 for a in assignments
            if a[5] == "Pending"
            and date.fromisoformat(a[4]) < today
        )

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Total", total_assignments)
        col2.metric("Pending", pending_count)
        col3.metric("Completed", completed_count)
        col4.metric("Overdue", overdue_count)

        st.divider()

        for assignment in assignments:

            assignment_id = assignment[0]
            subject_name = assignment[1]
            assignment_title = assignment[2]
            description = assignment[3]
            due_date = assignment[4]
            status = assignment[5]

            deadline = date.fromisoformat(due_date)

            with st.container(border=True):

                col1, col2 = st.columns([3, 1])

                with col1:
                    st.markdown(f"### {assignment_title}")
                    st.caption(f"📚 {subject_name}")

                with col2:
                    st.caption("DEADLINE")
                    st.write(f"📅 {due_date}")

                if description:
                    st.write(description)

                # Assignment Status

                if status == "Completed":
                    st.success("✅ Completed")

                elif deadline < today:
                    st.error("🔴 Overdue")

                elif deadline == today:
                    st.warning("⚠️ Due Today")

                else:
                    st.info("📅 Upcoming")

                # Update Status

                if status == "Completed":

                    if st.button(
                        "Mark as Pending",
                        key=f"pending_{assignment_id}"
                    ):
                        update_assignment_status(
                            assignment_id, "Pending"
                        )
                        st.rerun()

                else:

                    if st.button(
                        "Mark as Completed",
                        key=f"completed_{assignment_id}"
                    ):
                        update_assignment_status(
                            assignment_id, "Completed"
                        )
                        st.rerun()

                # Delete Assignment

                if st.button(
                    "🗑️ Delete Assignment",
                    key=f"delete_assignment_{assignment_id}"
                ):
                    delete_assignment(assignment_id)
                    st.rerun()

    else:
        st.info("No assignments yet. Add your first assignment above!")




# Study Planner Page

elif page == "📅 Study Planner":

    st.title("📅 Study Planner")
    st.subheader("Plan your learning, one session at a time.")

    st.divider()

    st.markdown("### Add a Study Session")

    subjects = get_subjects()

    if subjects:

        subject_options = {
            subject[1]: subject[0]
            for subject in subjects
        }

        with st.form("study_task_form"):

            selected_subject = st.selectbox(
                "Select Subject",
                list(subject_options.keys())
            )

            title = st.text_input("Study Topic")

            description = st.text_area(
                "Description (Optional)"
            )

            study_date = st.date_input(
                "Study Date",
                min_value=date.today()
            )

            submitted = st.form_submit_button(
                "Add Study Session"
            )

            if submitted:

                if not title.strip():
                    st.warning("Please enter a study topic.")

                else:
                    subject_id = subject_options[selected_subject]

                    add_study_task(
                        subject_id,
                        title.strip(),
                        description.strip(),
                        study_date.isoformat()
                    )

                    st.success("Study session added successfully! 🎉")
                    st.rerun()

    else:
        st.info("Please add a subject first to create a study session.")

        st.divider()

    st.markdown("### 📚 My Study Sessions")

    tasks = get_study_tasks()
    total_tasks = len(tasks)

    completed_tasks = sum(
        1 for task in tasks if task[5] == "Completed"
    )

    pending_tasks = total_tasks - completed_tasks

    completion_percentage = (
        (completed_tasks / total_tasks) * 100
        if total_tasks > 0 else 0
    )

    st.markdown("### 📊 Your Study Progress")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Sessions", total_tasks)
    col2.metric("Completed", completed_tasks)
    col3.metric("Pending", pending_tasks)
    col4.metric("Completion", f"{completion_percentage:.1f}%")

    st.progress(completion_percentage / 100)

    if tasks:

        for task in tasks:

            task_id = task[0]
            subject_name = task[1]
            title = task[2]
            description = task[3]
            study_date = task[4]
            status = task[5]

            with st.container(border=True):

                col1, col2 = st.columns([3, 1])

                with col1:
                    st.markdown(f"**{title}**")
                    st.caption(f"📚 {subject_name}")

                    if description:
                        st.write(description)

                with col2:
                    st.caption(f"📅 {study_date}")
                    st.write(f"Status: {status}")

                    if status == "Pending":
                        if st.button("Mark Completed", key=f"complete_{task_id}"):
                            update_study_task_status(task_id, "Completed")
                            st.rerun()

                    else:
                        if st.button("Mark Pending", key=f"pending_{task_id}"):
                            update_study_task_status(task_id, "Pending")
                            st.rerun()
                    if st.button("🗑️ Delete Session", key=f"delete_{task_id}"):
                        delete_study_task(task_id)
                        st.success("Study session deleted!")
                        st.rerun()
    else:
        st.info("No study sessions planned yet. Add your first session above!")



# Settings Page


elif page == "⚙️ Settings":

    st.title("⚙️ Settings")
    st.subheader("Customize your Student Life OS experience.")

    st.divider()

    st.markdown("### 👤 Personalization")

    current_name = st.text_input(
        "Your Display Name",
        key="settings_name"
    )

    if st.button("Save Name", key="save_settings_name"):

        if current_name.strip():
            st.session_state.saved_display_name = current_name.strip()
            st.success("Display name saved successfully! 🎉")

        else:
            st.warning("Please enter a valid name.")

    st.divider()

    st.markdown("### 🎨 Appearance")

    st.info("Current Theme: Dark Purple")

    st.caption(
        "Student Life OS currently uses a dark purple theme "
        "designed for a comfortable academic workspace."
    )

    st.divider()

    st.markdown("### 💾 Data Information")

    st.write(
        "Your academic information is stored locally "
        "in an SQLite database."
    )

    st.caption(
        "Database file: student_life.db"
    )

    st.warning(
        "Keep a backup of your database file to protect your academic records."
    )



# About Page


elif page == "ℹ️ About":

    st.title("ℹ️ About Student Life OS")

    st.subheader("Study. Organize. Excel.")

    st.write(
        "Student Life OS is a student-focused academic "
        "management application built with Python, "
        "designed to simplify everyday college life."
    )

    st.caption("Built by a student, for students. 💜")

    st.divider()

    st.markdown("### 🎯 Our Purpose")

    st.write(
        "College life involves managing lectures, attendance, "
        "assignments and study schedules. Student Life OS "
        "brings these academic responsibilities together "
        "in one organized workspace."
    )

    st.divider()

    st.markdown("### ✨ Features")

    st.markdown("""
    - 🏠 **Dashboard:** Academic overview and daily agenda.
    - 📚 **Subject Management:** Add, edit and organize subjects.
    - 📊 **Attendance Tracker:** Record and monitor attendance.
    - 📝 **Assignment Manager:** Track deadlines and completion.
    - 📅 **Study Planner:** Organize study sessions and progress.
    - 🗓️ **Academic Calendar:** View assignments and study sessions.
    - ⚙️ **Settings:** Personalization and application information.
    """)

    st.divider()

    st.markdown("### 🛠️ Technology Stack")

    st.markdown("""
    - **Programming Language:** Python
    - **Framework:** Streamlit
    - **Database:** SQLite
    - **Version Control:** Git and GitHub
    """)

    st.divider()

    st.markdown("### 🚀 Project Information")

    st.write("**Project:** Student Life OS")
    st.write("**Version:** 1.0.0")
    st.write("**Category:** Academic Management Application")
    st.write("**Status:** Initial Release")

    st.divider()

    st.markdown("### 💜 The Vision")

    st.write(
        "Student Life OS aims to make academic organization "
        "simpler, more accessible and less stressful for college students."
    )

    st.caption("Made with Python, purpose and a little purple magic. ✨")

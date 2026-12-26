import streamlit as st
from database import create_table,add_subject, get_subjects, create_attendance_table, mark_attendance, get_attendance, get_attendance_summary, update_subject, delete_subject

#Application Configuration:

st.set_page_config(
    page_title="Student Life OS",
    page_icon="📚",
    layout="wide"
)

#Initialize the database
create_table()
create_attendance_table()


#Main Page Title
st.title("Student Life OS 📚")
st.subheader("Study. Organize. Excel.")
st.write("Welcome to Student Life OS! "
         " Manage your Attendence, Assignments and Deadlines. "
         " All in one platform.")

#Sidebar
st.sidebar.title("Navigation")
st.sidebar.write("Choose a section to explore!")

#Main Dashboard:
st.header("Your Dashboard")

st.info("Welcome! Your Acedemic Quest starts here.")


#First interactive button

name= st.text_input("Enter your name:")

if st.button("Start My Journey"):
    if name.strip():
        st.success("Let's Make this Semester Count! 🚀")
        st.write(f"Welcome {name}! Let's get started with your academic journey.")
    else:
        st.warning("Please enter your name to proceed.")


#Subject Selection

st.header("Select Your Subjects")
subject= st.selectbox("Choose your subject:", ["Mathematics", "Physics", "Chemistry", "Biology", "Computer Science"])

# Add New Subject

st.header("Manage Your Subjects")

new_subject = st.text_input("Enter a new subject:")

if st.button("Add Subject"):
    if new_subject.strip():
        result = add_subject(new_subject.strip())

        if result:
            st.success("Subject added successfully!")
        else:
            st.warning("This subject already exists.")
    else:
        st.warning("Please enter a subject name.")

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

    if st.button("Update Subject"):

        if new_name.strip():

            result = update_subject(
                subject_options[selected_subject],
                new_name.strip()
            )

            if result:
                st.success("Subject updated successfully!")
                st.rerun()
            else:
                st.warning("A subject with this name already exists.")

        else:
            st.warning("Please enter a subject name.")

else:
    st.info("No subjects available to edit.")

# Display Saved Subjects

st.subheader("Your Saved Subjects")

subjects = get_subjects()

for subject in subjects:
    st.write(f"ID: {subject[0]} | Name: {subject[1]}")

# Attendance Management

st.header("Attendance Tracker")

subjects = get_subjects()

if subjects:

    subject_options = {
        subject[1]: subject[0]
        for subject in subjects
    }

    selected_subject = st.selectbox(
        "Select Subject:",
        list(subject_options.keys())
    )

    lecture_date = st.date_input("Lecture Date:")

    status = st.radio(
        "Attendance Status:",
        ["Present", "Absent"]
    )

    if st.button("Save Attendance"):

        mark_attendance(
            subject_options[selected_subject],
            str(lecture_date),
            status
        )

        st.success("Attendance recorded successfully!")

else:
    st.info("Please add a subject before recording attendance.")


# Attendance History

st.header("Your Attendance History")

records = get_attendance()

if records:
    for record in records:
        st.write(
            f"ID: {record[0]} | "
            f"Subject: {record[1]} | "
            f"Date: {record[2]} | "
            f"Status: {record[3]}"
        )
else:
    st.info("No attendance records yet.")


# Attendance Percentage

st.header("Subject-wise Attendance")

summary = get_attendance_summary()

# Overall Attendance Calculations

total_lectures = sum(subject[1] for subject in summary)
total_present = sum(subject[2] or 0 for subject in summary)

if total_lectures > 0:
    overall_percentage = (total_present / total_lectures) * 100
else:
    overall_percentage = 0

# Display Metric Cards
col1, col2, col3 = st.columns(3)

col1.metric("Overall Attendance", f"{overall_percentage:.1f}%")
col2.metric("Total Lectures", total_lectures)
col3.metric("Lectures Attended", total_present)

for subject in summary:
    subject_name = subject[0]
    total_lectures = subject[1]
    present_lectures = subject[2]

    st.subheader(subject_name)

    if total_lectures > 0:
        percentage = (present_lectures / total_lectures) * 100

        st.progress(percentage / 100)

        st.write(f"**{percentage:.2f}%** attendance")
        st.caption(
            f"{present_lectures} Present out of {total_lectures} lectures"
        )

    else:
        st.info("No lectures recorded yet.")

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
        "I understand that deleting this subject will also delete its attendance history."
    )

    if st.button("Delete Subject"):

        if confirm_delete:

            delete_subject(delete_options[selected_to_delete])

            st.success("Subject and its attendance history deleted.")
            st.rerun()

        else:
            st.warning("Please confirm before deleting.")

else:
    st.info("No subjects available to delete.")
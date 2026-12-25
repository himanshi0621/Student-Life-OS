import streamlit as st

#Application Configuration:

st.set_page_config(
    page_title="Student Life OS",
    page_icon="📚",
    layout="wide"
)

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

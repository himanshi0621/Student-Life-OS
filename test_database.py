from database import create_table, add_subject, get_subjects

create_table()

# Test adding a subject
result = add_subject("Test Subject")

if result:
    print("Subject added successfully!")
else:
    print("Subject already exists.")

# Test retrieving subjects
subjects = get_subjects()

print("\nAll saved subjects:")

for subject in subjects:
    print(f"ID: {subject[0]} | Name: {subject[1]}")

from database import get_attendance_summary

summary = get_attendance_summary()

print("\nAttendance Summary:")

for subject in summary:
    print(subject)
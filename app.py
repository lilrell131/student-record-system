import streamlit as st

st.title("🎓 Smart Student Record Management System")
st.caption("Course: Data Structures and Algorithms")

# Initialize the main list in session_state so data stays saved as you click buttons
if 'students' not in st.session_state:
    st.session_state.students = []

# Sidebar Navigation
menu = st.sidebar.radio(
    "Navigation",
    ["Add Student", "Display All Students", "Search Student", "Update Student", "Delete Student", "Summary Statistics"]
)

# 1. ADD STUDENT
if menu == "Add Student":
    st.header("Add Student")
    with st.form("add_form", clear_on_submit=True):
        student_id = st.text_input("Student ID (e.g., S101)").strip()
        name = st.text_input("Student Name").strip()
        major = st.text_input("Major").strip()
        cgpa = st.number_input("CGPA (0.00 - 4.00)", min_value=0.00, max_value=4.00, step=0.01, format="%.2f")
        submitted = st.form_submit_button("Add Student")

        if submitted:
            if not student_id or not name or not major:
                st.error("Error: All text fields are required.")
            elif any(s['student_id'] == student_id for s in st.session_state.students):
                st.error("Error: A student with this ID already exists!")
            else:
                st.session_state.students.append({
                    'student_id': student_id,
                    'name': name,
                    'major': major,
                    'cgpa': cgpa
                })
                st.success(f"Success! Student {name} has been added.")

# 2. DISPLAY ALL STUDENTS
elif menu == "Display All Students":
    st.header("All Student Records")
    if not st.session_state.students:
        st.info("No student records found.")
    else:
        st.table(st.session_state.students)

# 3. SEARCH STUDENT
elif menu == "Search Student":
    st.header("Search Student by ID")
    target_id = st.text_input("Enter Student ID to search").strip()
    if st.button("Search"):
        found = next((s for s in st.session_state.students if s['student_id'] == target_id), None)
        if found:
            st.success("Student Found!")
            st.json(found)
        else:
            st.error("Student not found.")

# 4. UPDATE STUDENT
elif menu == "Update Student":
    st.header("Update Student Record")
    target_id = st.text_input("Enter Student ID to update").strip()
    student = next((s for s in st.session_state.students if s['student_id'] == target_id), None)
    
    if target_id and not student:
        st.error("Student not found.")
    elif student:
        st.write(f"Editing record for: **{student['name']}**")
        with st.form("update_form"):
            new_name = st.text_input("New Name", value=student['name']).strip()
            new_major = st.text_input("New Major", value=student['major']).strip()
            new_cgpa = st.number_input("New CGPA", min_value=0.00, max_value=4.00, value=float(student['cgpa']), step=0.01)
            if st.form_submit_button("Update Record"):
                if new_name and new_major:
                    student['name'] = new_name
                    student['major'] = new_major
                    student['cgpa'] = new_cgpa
                    st.success("Student record updated successfully!")
                else:
                    st.error("Name and Major cannot be empty.")

# 5. DELETE STUDENT
elif menu == "Delete Student":
    st.header("Delete Student Record")
    target_id = st.text_input("Enter Student ID to delete").strip()
    if st.button("Delete"):
        student = next((s for s in st.session_state.students if s['student_id'] == target_id), None)
        if student:
            st.session_state.students.remove(student)
            st.success(f"Student with ID {target_id} has been deleted.")
        else:
            st.error("Student not found.")

# 6. SUMMARY STATISTICS
elif menu == "Summary Statistics":
    st.header("Summary Statistics")
    if not st.session_state.students:
        st.info("No records available to calculate statistics.")
    else:
        total_students = len(st.session_state.students)
        avg_cgpa = sum(s['cgpa'] for s in st.session_state.students) / total_students
        
        col1, col2 = st.columns(2)
        col1.metric("Total Students", total_students)
        col2.metric("Average CGPA", f"{avg_cgpa:.2f}")

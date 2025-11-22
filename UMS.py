# University Management System

import streamlit as st

# ----------------- Data Classes ------------------

class person():
    def __init__(self, branch: str, name: str):
        self.branch = branch
        self.name = name

    def __str__(self) -> str:
        return f"Name: {self.name} | Branch: {self.branch}"

class student(person):
    def __init__(self, rollno, name, branch):
        self.rollno = rollno
        super().__init__(branch, name)

    def __str__(self) -> str:
        return f"RollNo: {self.rollno} | {super().__str__()}"

class teacher(person):
    def __init__(self, subject, name, branch):
        self.subject = subject
        super().__init__(branch, name)

    def __str__(self) -> str:
        return f"Subject: {self.subject} | {super().__str__()}"

class college():
    def __init__(self, cname):
        self.cname = cname
        self.students = []
        self.teachers = []

    def add_student(self, s: student):
        self.students.append(s)

    def remove_student(self, rollno):
        self.students = [s for s in self.students if s.rollno != rollno]

    def add_teacher(self, t: teacher):
        self.teachers.append(t)

    def remove_teacher(self, subject):
        self.teachers = [t for t in self.teachers if t.subject != subject]

# ----------------- Streamlit Frontend ------------------

import streamlit as st

st.markdown(
    """
    <style>
    .stApp {
        background-image: url("https://png.pngtree.com/background/20210710/original/pngtree-teacher-s-college-classroom-coaching-course-poster-background-picture-image_1034424.jpg");
        background-size: cover;
        background-repeat: no-repeat;
        background-attachment: fixed;
    }
    </style>
    """,
    unsafe_allow_html=True
)


st.set_page_config(page_title="University Management System", layout="centered")
st.title("University Management System")

# Creating Sidebar Menu
memu_choice = st.sidebar.radio(
    "#### Select Action:",
    (
        "Create college",
        "Add Students",
        "Remove Student",
        "Add Teachers",
        "Remove Teacher",
        "Display students",
        "Display Teachers",
        "Colleges List"
    )
)

# Initialize session state
if "colleges" not in st.session_state:
    st.session_state.colleges = []

def find_college(cname):
    return next((c for c in st.session_state.colleges if c.cname == cname), None)

# ----------------- Menu Actions ------------------

if memu_choice == "Create college":
    cname = st.text_input("#### Enter Your College Name: ", placeholder="e.g., MVGR, GITAM")
    if st.button("Create"):
        if not cname:
            st.error("Enter the College name. It is empty.")
        elif find_college(cname):
            st.warning("This College already exists.")
        else:
            st.session_state.colleges.append(college(cname))
            st.success(f"Created your college successfully: {cname}")

elif memu_choice == "Add Students":
    if not st.session_state.colleges:
        st.info("Please create a college first.")
    else:
        clgname = st.selectbox("Choose College", [c.cname for c in st.session_state.colleges])
        roll = st.text_input("Roll Number")
        sname = st.text_input("Student Name")
        branch = st.text_input("Branch", placeholder="e.g., CSE")

        if st.button("Add Student"):
            if not (roll and sname and branch):
                st.error("All fields are mandatory.")
            else:
                clg = find_college(clgname)
                clg.add_student(student(roll, sname, branch))
                st.success(f"Student {sname} added successfully.")

elif memu_choice == "Remove Student":
    if not st.session_state.colleges:
        st.info("Please create a college first.")
    else:
        clgname = st.selectbox("Choose College", [c.cname for c in st.session_state.colleges])
        roll = st.text_input("Roll Number")

        if st.button("Remove Student"):
            if not roll:
                st.error("Roll Number is required.")
            else:
                for i, c in enumerate(st.session_state.colleges):
                    if c.cname == clgname:
                        c.remove_student(roll)
                        st.session_state.colleges[i] = c
                        break
                st.success(f"Student with Roll No '{roll}' removed.")

elif memu_choice == "Add Teachers":
    if not st.session_state.colleges:
        st.info("Please create a college first.")
    else:
        clgname = st.selectbox("Choose College", [c.cname for c in st.session_state.colleges])
        subj = st.text_input("Subject Name")
        tname = st.text_input("Teacher Name")
        branch = st.text_input("Branch", placeholder="e.g., CSE")

        if st.button("Add Teacher"):
            if not (subj and tname and branch):
                st.error("All fields are mandatory.")
            else:
                clg = find_college(clgname)
                clg.add_teacher(teacher(subj, tname, branch))
                st.success(f"Teacher {tname} added successfully.")

elif memu_choice == "Remove Teacher":
    if not st.session_state.colleges:
        st.info("Please create a college first.")
    else:
        clgname = st.selectbox("Choose College", [c.cname for c in st.session_state.colleges])
        subj = st.text_input("Subject Name")

        if st.button("Remove Teacher"):
            if not subj:
                st.error("Subject name is required.")
            else:
                for i, c in enumerate(st.session_state.colleges):
                    if c.cname == clgname:
                        c.remove_teacher(subj)
                        st.session_state.colleges[i] = c
                        break
                st.success(f"Teacher with subject '{subj}' removed.")

elif memu_choice == "Display students":
    if not st.session_state.colleges:
        st.info("Please create a college first.")
    else:
        clgname = st.selectbox("Choose College", [c.cname for c in st.session_state.colleges])
        st.subheader(f"List of Students from {clgname}")
        clg = find_college(clgname)
        if clg.students:
            for i, s in enumerate(clg.students, 1):
                st.write(f"**{i} : {s}**")
        else:
            st.warning(f"No students admitted to {clgname}.")

elif memu_choice == "Display Teachers":
    if not st.session_state.colleges:
        st.info("Please create a college first.")
    else:
        clgname = st.selectbox("Choose College", [c.cname for c in st.session_state.colleges])
        st.subheader(f"List of Teachers from {clgname}")
        clg = find_college(clgname)
        if clg.teachers:
            for i, t in enumerate(clg.teachers, 1):
                st.write(f"**{i} : {t}**")
        else:
            st.warning("No teachers in this college.")

elif memu_choice == "Colleges List":
    st.subheader("All Colleges List")
    if not st.session_state.colleges:
        st.info("No college added.")
    else:
        for i, c in enumerate(st.session_state.colleges, 1):
            st.write(f"**{i} : {c.cname}**")

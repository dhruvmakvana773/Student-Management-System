import tkinter as tk
from tkinter import ttk, messagebox

from student import Student
from file_handler import load_students, save_students


def open_student_window():

    root = tk.Tk()
    root.title("Student Management System")
    root.geometry("1100x750")
    root.resizable(False, False)

    # ---------------- TITLE ----------------

    title_label = tk.Label(
        root,
        text="Student Management System",
        font=("Arial", 24, "bold")
    )
    title_label.pack(pady=20)

    #------------------Search----------------
    search_frame = tk.Frame(root)
    search_frame.pack(pady=5)

    filter_frame = tk.Frame(root)
    filter_frame.pack(pady=5)

    tk.Label(
        filter_frame,
        text="Filter by Course:"
    ).grid(
        row=0,
        column=0,
        padx=5
    )

    course_filter = ttk.Combobox(
        filter_frame,
        width=25,
        state="readonly"
    )

    course_filter.grid(
        row=0,
        column=1,
        padx=5
    )

    course_filter.set("All")

    tk.Label(
        search_frame,
        text="Search:"
    ).grid(
        row=0,
        column=0,
        padx=5
    )

    search_entry = tk.Entry(
        search_frame,
        width=35
    )
    search_entry.grid(
        row=0,
        column=1,
        padx=5
    )

    # ---------------- FORM FRAME ----------------

    form_frame = tk.Frame(root)
    form_frame.pack(pady=10)

    # Student ID
    tk.Label(
        form_frame,
        text="Student ID",
        font=("Arial", 11)
    ).grid(row=0, column=0, padx=10, pady=8)

    student_id_entry = tk.Entry(
        form_frame,
        width=30
    )
    student_id_entry.grid(row=0, column=1, padx=10, pady=8)

    # Name
    tk.Label(
        form_frame,
        text="Name",
        font=("Arial", 11)
    ).grid(row=1, column=0, padx=10, pady=8)

    name_entry = tk.Entry(
        form_frame,
        width=30
    )
    name_entry.grid(row=1, column=1, padx=10, pady=8)

    # Email
    tk.Label(
        form_frame,
        text="Email",
        font=("Arial", 11)
    ).grid(row=2, column=0, padx=10, pady=8)

    email_entry = tk.Entry(
        form_frame,
        width=30
    )
    email_entry.grid(row=2, column=1, padx=10, pady=8)

    # Phone
    tk.Label(
        form_frame,
        text="Phone",
        font=("Arial", 11)
    ).grid(row=3, column=0, padx=10, pady=8)

    phone_entry = tk.Entry(
        form_frame,
        width=30
    )
    phone_entry.grid(row=3, column=1, padx=10, pady=8)

    # Course
    tk.Label(
        form_frame,
        text="Course",
        font=("Arial", 11)
    ).grid(row=4, column=0, padx=10, pady=8)

    course_entry = tk.Entry(
        form_frame,
        width=30
    )
    course_entry.grid(row=4, column=1, padx=10, pady=8)

    # ---------------- TABLE ----------------

    columns = (
        "Student ID",
        "Name",
        "Email",
        "Phone",
        "Course"
    )

    tree = ttk.Treeview(
        root,
        columns=columns,
        show="headings",
        height=10
    )

    tree.heading("Student ID", text="Student ID")
    tree.heading("Name", text="Name")
    tree.heading("Email", text="Email")
    tree.heading("Phone", text="Phone")
    tree.heading("Course", text="Course")

    tree.column("Student ID", width=100)
    tree.column("Name", width=170)
    tree.column("Email", width=220)
    tree.column("Phone", width=130)
    tree.column("Course", width=150)

    tree.pack(
        padx=20,
        pady=15
    )

    # ---------------- FUNCTIONS ----------------

    def load_course_filter():

        students = load_students()

        courses = set()

        for student in students:
            course = student["course"].strip()

            if course:
                courses.add(course)

        course_list = ["All"] + sorted(courses)

        course_filter["values"] = course_list

        if course_filter.get() not in course_list:
            course_filter.set("All")

    def clear_fields():

        student_id_entry.delete(0, tk.END)
        name_entry.delete(0, tk.END)
        email_entry.delete(0, tk.END)
        phone_entry.delete(0, tk.END)
        course_entry.delete(0, tk.END)

        search_entry.delete(0,tk.END)

        course_filter.set("All")

        load_data()

    def load_data():

        for item in tree.get_children():
            tree.delete(item)

        students = load_students()

        for student in students:

            tree.insert(
                "",
                tk.END,
                values=(
                    student["student_id"],
                    student["name"],
                    student["email"],
                    student["phone"],
                    student["course"]
                )
            )

        load_course_filter()

    def dynamic_filter():

        search_text = search_entry.get().strip().lower()
        selected_course = course_filter.get().strip()

        if not selected_course:
            selected_course = "All"

    # Clear table
        for item in tree.get_children():
            tree.delete(item)

        students = load_students()

        for student in students:

            student_id = str(student["student_id"]).lower()
            name = str(student["name"]).lower()
            email = str(student["email"]).lower()
            phone = str(student["phone"]).lower()
            course = str(student["course"]).lower()

        # Search condition
            if search_text:
                search_match = (
                    search_text in student_id
                    or search_text in name
                    or search_text in email
                    or search_text in phone
                    or search_text in course
                )
            else:
                search_match = True

        # Course condition
            if selected_course == "All":
                course_match = True
            else:
                course_match = (
                    course == selected_course.lower()
                )

            if search_match and course_match:

                tree.insert(
                    "",
                    tk.END,
                    values=(
                        student["student_id"],
                        student["name"],
                        student["email"],
                        student["phone"],
                        student["course"]
                    )
                )

    course_filter.bind("<<ComboboxSelected>>", dynamic_filter)

    def valid_student_id(student_id):

        if not student_id:
            return False

        if not student_id.isalnum():
            return False

        return True

    def valid_name(name):

        if not name.replace(" ", "").isalpha():
            return False

        return True

    def valid_email(email):

        if "@" not in email:
            return False

        if "." not in email:
            return False

        if email.startswith("@") or email.endswith("@"):
            return False

        return True

    
    def add_student():

            student_id = student_id_entry.get().strip()
            name = name_entry.get().strip()
            email = email_entry.get().strip()
            phone = phone_entry.get().strip()
            course = course_entry.get().strip()

            if not student_id or not name or not email or not phone or not course:

                messagebox.showerror(
                    "Error",
                    "All fields are required.",
                    parent=root
                )   
                return

            if not valid_student_id(student_id):

                messagebox.showerror(
                "Error",
                "Student ID should contain only letters and numbers.",
                parent=root
                )
                return

            if not valid_name(name):

                messagebox.showerror(
                    "Error",
                    "Name should contain only letters and spaces.",
                    parent=root
                    )
                return

            if not phone.isdigit() or len(phone) != 10:

                messagebox.showerror(
                    "Error",
                    "Phone must contain exactly 10 numbers.",
                    parent=root
                )
                return
            
            if not valid_email(email):

                messagebox.showerror(
                "Error",
                "Please enter a valid email address.",
                parent=root
                )
                return

            students = load_students()

            for student in students:

                if student["student_id"] == student_id:

                    messagebox.showerror(
                        "Error",
                        "Student ID already exists.",
                        parent=root
                    )
                    return

            student = Student(
                student_id,
                name,
                email,
                phone,
                course
            )

            students.append(student.to_dict())

            if save_students(students):

                messagebox.showinfo(
                    "Success",
                    "Student added successfully!",
                    parent=root
                )

                clear_fields()
                load_data()

    def update_student():

        selected = tree.focus()

        if not selected:
            messagebox.showerror(
                "Error",
                "Please select a student to update.",
                parent=root
            )
            return

        values = tree.item(selected, "values")

        old_student_id = values[0]

        student_id = student_id_entry.get().strip()
        name = name_entry.get().strip()
        email = email_entry.get().strip()
        phone = phone_entry.get().strip()
        course = course_entry.get().strip()

        if not student_id or not name or not email or not phone or not course:
            messagebox.showerror(
                "Error",
                "All fields are required.",
                parent=root
            )
            return

        if not valid_student_id(student_id):

            messagebox.showerror(
                "Error",
                "Student ID should contain only letters and numbers.",
                parent=root
            )
            return

        if not valid_name(name):

            messagebox.showerror(
            "Error",
            "Name should contain only letters and spaces.",
            parent=root
            )
            return

        if not phone.isdigit() or len(phone) != 10:
            messagebox.showerror(
                "Error",
                "Phone must contain exactly 10 numbers.",
                parent=root
            )
            return

        if not valid_email(email):

            messagebox.showerror(
                "Error",
                "Please enter a valid email address.",
                parent=root
            )
            return

        students = load_students()

        # Check if new Student ID already belongs to another student
        for student in students:

            if (
                student["student_id"] == student_id
                and student["student_id"] != old_student_id
                ):
                messagebox.showerror(
                    "Error",
                    "Student ID already exists.",
                    parent=root
                )
                return

        # Find and update student
        student_found = False

        for student in students:

            if student["student_id"] == old_student_id:

                student["student_id"] = student_id
                student["name"] = name
                student["email"] = email
                student["phone"] = phone
                student["course"] = course

                student_found = True
                break

        if not student_found:
            messagebox.showerror(
                "Error",
                "Student not found.",
                parent=root
            )
            return

        if save_students(students):

            messagebox.showinfo(
                "Success",
                "Student updated successfully!",
                parent=root
            )

            clear_fields()
            load_data()

    def delete_student():

        selected = tree.focus()

        if not selected:
            messagebox.showerror(
                "Error",
                "Please select a student to delete.",
                parent=root
            )
            return

        values = tree.item(selected, "values")

        student_id = values[0]
        student_name = values[1]

        confirm = messagebox.askyesno(
            "Confirm Delete",
            f"Are you sure you want to delete '{student_name}'?",
            parent=root
        )

        if not confirm:
            return

        students = load_students()

        new_students = []

        for student in students:

            if student["student_id"] != student_id:
                new_students.append(student)

        if len(new_students) == len(students):

            messagebox.showerror(
                "Error",
                "Student not found.",
                parent=root
            )
            return

        if save_students(new_students):

            messagebox.showinfo(
                "Success",
                "Student deleted successfully!",
                parent=root
            )

            clear_fields()
            load_data()

    def select_student(event=None):

        selected = tree.focus()

        if not selected:
            return

        values = tree.item(selected, "values")

        student_id_entry.delete(0, tk.END)
        student_id_entry.insert(0, values[0])

        name_entry.delete(0, tk.END)
        name_entry.insert(0, values[1])

        email_entry.delete(0, tk.END)
        email_entry.insert(0, values[2])

        phone_entry.delete(0, tk.END)
        phone_entry.insert(0, values[3])

        course_entry.delete(0, tk.END)
        course_entry.insert(0, values[4])

    tree.bind("<<TreeviewSelect>>",select_student)
    # ---------------- BUTTONS ----------------

    button_frame = tk.Frame(root)
    button_frame.pack(pady=10)

    add_button = tk.Button(
        button_frame,
        text="Add Student",
        width=15,
        command=add_student
    )

    add_button.grid(
        row=0,
        column=0,
        padx=5
    )

    update_button = tk.Button(
        button_frame,
        text="Update",
        width=15,
        command=update_student
    )

    update_button.grid(
        row=0,
        column=1,
        padx=5
    )

    delete_button = tk.Button(
        button_frame,
        text="Delete",
        width=15,
        command=delete_student
    )

    delete_button.grid(
        row=0,
        column=2,
        padx=5
    )

    search_button = tk.Button(
    button_frame,
    text="Search",
    width=15,
    command=dynamic_filter
    )

    search_button.grid(
    row=0,
    column=3,
    padx=5
    )

    clear_button = tk.Button(
        button_frame,
        text="Clear",
        width=15,
        command=clear_fields
    )

    clear_button.grid(
        row=0,
        column=4,
        padx=5
    )


    load_data()

    root.mainloop()


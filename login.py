import tkinter as tk
from tkinter import messagebox
import json
import os


USER_FILE = "users.json"


def load_users():

    if not os.path.exists(USER_FILE):
        return []

    try:
        with open(USER_FILE, "r") as file:
            return json.load(file)

    except json.JSONDecodeError:
        return []

    except Exception as error:
        messagebox.showerror(
            "Error",
            f"Unable to load users:\n{error}"
        )
        return []


def save_users(users):

    try:
        with open(USER_FILE, "w") as file:
            json.dump(users, file, indent=4)

        return True

    except Exception as error:
        messagebox.showerror(
            "Error",
            f"Unable to save users:\n{error}"
        )
        return False


def open_register_window(login_window):

    register_window = tk.Toplevel(login_window)

    register_window.title("Registration")
    register_window.geometry("1000x650")
    register_window.resizable(False, False)

    tk.Label(
        register_window,
        text="Registration",
        font=("Arial", 22, "bold")
    ).pack(pady=20)

    tk.Label(
        register_window,
        text="Username"
    ).pack()

    username_entry = tk.Entry(
        register_window,
        width=30
    )
    username_entry.pack(pady=5)

    tk.Label(
        register_window,
        text="Password"
    ).pack()

    password_entry = tk.Entry(
        register_window,
        width=30,
        show="*"
    )
    password_entry.pack(pady=5)

    tk.Label(
        register_window,
        text="Confirm Password"
    ).pack()

    confirm_entry = tk.Entry(
        register_window,
        width=30,
        show="*"
    )
    confirm_entry.pack(pady=5)

    def register():

        username = username_entry.get().strip()
        password = password_entry.get()
        confirm_password = confirm_entry.get()

        if not username or not password or not confirm_password:

            messagebox.showerror(
                "Error",
                "All fields are required.",
                parent=register_window
            )
            return

        if password != confirm_password:

            messagebox.showerror(
                "Error",
                "Passwords do not match.",
                parent=register_window
            )
            return

        users = load_users()

        for user in users:

            if user["username"].lower() == username.lower():

                messagebox.showerror(
                    "Error",
                    "Username already exists.",
                    parent=register_window
                )
                return

        users.append({
            "username": username,
            "password": password
        })

        if save_users(users):

            messagebox.showinfo(
                "Success",
                "Registration successful!",
                parent=register_window
            )

            register_window.destroy()

    tk.Button(
        register_window,
        text="Register",
        width=20,
        command=register
    ).pack(pady=15)


def open_login_window():

    root = tk.Tk()

    root.title("Student Management System - Login")
    root.geometry("1000x650")
    root.resizable(False, False)

    tk.Label(
        root,
        text="Student Management System",
        font=("Arial", 18, "bold")
    ).pack(pady=25)

    tk.Label(
        root,
        text="Username"
    ).pack()

    username_entry = tk.Entry(
        root,
        width=30
    )
    username_entry.pack(pady=5)

    tk.Label(
        root,
        text="Password"
    ).pack()

    password_entry = tk.Entry(
        root,
        width=30,
        show="*"
    )
    password_entry.pack(pady=5)

    def login():

        username = username_entry.get().strip()
        password = password_entry.get()

        if not username or not password:

            messagebox.showerror(
                "Error",
                "Please enter username and password.",
                parent=root
            )
            return

        users = load_users()

        for user in users:

            if (
                user["username"].lower() == username.lower()
                and user["password"] == password
            ):

                messagebox.showinfo(
                    "Success",
                    "Login successful!",
                    parent=root
                )

                root.destroy()

                from main import open_student_window

                open_student_window()

                return

        messagebox.showerror(
            "Login Failed",
            "Invalid username or password.",
            parent=root
        )

    tk.Button(
        root,
        text="Login",
        width=20,
        command=login
    ).pack(pady=15)

    tk.Button(
        root,
        text="Register",
        width=20,
        command=lambda: open_register_window(root)
    ).pack()

    root.mainloop()


if __name__ == "__main__":
    open_login_window()
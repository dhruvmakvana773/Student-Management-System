import json
import os


FILE_NAME = "student_data.json"


def load_students():

    try:

        if not os.path.exists(FILE_NAME):
            return []

        with open(FILE_NAME, "r") as file:
            students = json.load(file)

        if not isinstance(students, list):
            raise ValueError("Student data must be a list.")

        return students

    except FileNotFoundError:
        print("Student data file not found.")
        return []

    except json.JSONDecodeError:
        print("Student data file contains invalid JSON.")
        return []

    except PermissionError:
        print("Permission denied while reading student data.")
        return []

    except ValueError as error:
        print("Invalid student data:", error)
        return []

    except Exception as error:
        print("Unexpected error while loading students:", error)
        return []


def save_students(students):

    try:

        with open(FILE_NAME, "w") as file:
            json.dump(
                students,
                file,
                indent=4
            )

        return True

    except PermissionError:
        print("Permission denied while saving student data.")
        return False

    except OSError as error:
        print("File error while saving students:", error)
        return False

    except TypeError as error:
        print("Invalid data format:", error)
        return False

    except Exception as error:
        print("Unexpected error while saving students:", error)
        return False
# Student Management System

## Project Description

Student Management System is a Python based desktop application made for managing student records.

The application allows the user to add, update, delete, search and filter student information.

The project also includes a login and registration system. A user can create an account and then login to use the Student Management System.

Student records are stored in a JSON file. User login and registration details are also stored in a JSON file.

The project is made using Python and Tkinter. It also uses Object-Oriented Programming, file handling, input validation and exception handling.

## Features

The main features of this project are:

- User Registration
- User Login
- Add Student
- Update Student
- Delete Student
- Search Student
- Dynamic Course Filtering
- Student Record Management
- JSON File Handling
- Input Validation
- Exception Handling
- Object-Oriented Programming
- Tkinter Graphical User Interface

## Technologies Used

The project uses the following technologies:

- Python
- Tkinter
- JSON
- File Handling
- Object-Oriented Programming

## Student Information

The system stores the following information for each student:

- Student ID
- Name
- Email
- Phone
- Course

This information is displayed in a table in the main application window.

## Login and Registration

The application has a basic login and registration system.

A new user can register by entering a username, password and confirm password.

The system checks that all fields are filled and also checks whether the username already exists.

The username check is not case sensitive. For example, if `Dhruv` is already registered, another user cannot register using `dhruv`.

After successful registration, the user can login using the registered username and password.

If the username or password is incorrect, the system displays a login failed message.

The user information is stored in the `users.json` file.

## Add Student

The Add Student option is used to add a new student record.

The user needs to enter:

- Student ID
- Name
- Email
- Phone
- Course

The system checks the entered information before saving it.

The Student ID must contain only letters and numbers.

The name can contain letters and spaces.

The phone number must contain exactly 10 digits.

The email is checked for basic email format.

The system also checks whether the Student ID already exists.

If the Student ID already exists, the student will not be added.

After successful validation, a Student object is created and the student information is saved in the JSON file.

## Update Student

The Update option is used to change the information of an existing student.

First, the user selects a student from the table.

After selecting the student, the existing information is displayed in the input fields.

The user can change the required information and click the Update button.

The same validation is applied while updating the student.

The system also checks that the new Student ID is not already used by another student.

After updating the information, the changes are saved in the JSON file.

## Delete Student

The Delete option is used to remove a student record.

The user selects a student from the table and clicks the Delete button.

The system asks the user for confirmation before deleting the record.

If the user confirms, the selected student is removed from the student data.

The updated student data is then saved in the JSON file.

## Search Student

The Search option is used to find student records.

The user can enter text in the search box and click the Search button.

The system searches the entered text in the following student information:

- Student ID
- Name
- Email
- Phone
- Course

The search is not case sensitive.

For example, entering `bca` can find students whose course is BCA.

The search can also be used together with the course filter.

## Dynamic Course Filtering

The application has a course filter.

The course filter gets the available courses directly from the student records stored in the JSON file.

This means the course list is not fixed in the program.

When a new course is added to a student record, that course can appear automatically in the filter.

The `All` option is also available to show students from all courses.

When the user selects a course from the filter, the student table is updated automatically.

The course filter works together with the search option.

For example, the user can select BCA and enter a student's name in the search box. The system will show students matching both conditions.

## Input Validation

Input validation is used to prevent incorrect student information.

The Student ID is checked to make sure it contains only letters and numbers.

The name is checked so that it contains only letters and spaces.

The phone number must contain exactly 10 digits.

The email is checked for a basic email format.

The system also checks that all required fields are filled.

Duplicate Student IDs are not allowed.

Registration also checks that the username is not already present.

## File Handling

The project uses JSON files for storing data instead of using a database.

The `file_handler.py` file contains the functions used for student data.

The `load_students()` function loads student information from the JSON file.

The `save_students()` function saves student information to the JSON file.

The program checks whether the student data file exists before trying to read it.

If the file does not exist, an empty list is returned.

## Exception Handling

Exception handling is used in the project to handle errors during file operations.

The student data loading function handles different errors such as:

- File not found
- Invalid JSON
- Permission error
- Invalid data
- Other unexpected errors

The student saving function also handles file and data related errors.

Login and registration also use exception handling while working with the user JSON file.

This helps prevent the program from stopping suddenly when a file related error occurs.

## Object-Oriented Programming

The project uses Object-Oriented Programming through the `Student` class.

The `Student` class is present in the `student.py` file.

The class contains the following student information:

- Student ID
- Name
- Email
- Phone
- Course

A constructor is used to set the student information when a Student object is created.

The `to_dict()` method converts the Student object into a dictionary so that it can be stored in the JSON file.

The class also contains a `display_info()` method that returns the student information as text.

## Graphical User Interface

The graphical user interface is created using Tkinter.

The application uses different Tkinter components such as:

- Label
- Entry
- Button
- Combobox
- Treeview
- Frame
- Messagebox

The Treeview is used to display student records in a table.

The user can select a student from the table. When a student is selected, the student's information is automatically placed into the input fields.

## Student Table

The main window contains a table for displaying student records.

The table displays:

- Student ID
- Name
- Email
- Phone
- Course

The table is updated after adding, updating or deleting a student.

It is also updated when the user searches or filters the records.

## Project Files

### main.py

This is the main file of the Student Management System.

It creates the main application window and contains the student management functions.

It handles:

- Adding students
- Updating students
- Deleting students
- Searching students
- Filtering students
- Displaying student records
- Input validation

### login.py

This file handles the login and registration system.

It contains functions for loading and saving users.

It also creates the login and registration windows.

### student.py

This file contains the Student class.

The Student class is used to represent a student and store student information.

It also contains methods for converting student information into dictionary format and displaying student information.

### file_handler.py

This file handles student data storage.

It contains functions for loading student data from the JSON file and saving student data to the JSON file.

### student_data.json

This JSON file is used to store student records.

### users.json

This JSON file is used to store registered username and password information.

### README.md

This file contains information about the project, its features, technologies and working.

## How the Project Works

First, the user opens the application.

The login window is displayed.

If the user does not have an account, the user can open the registration window and create an account.

After successful registration, the user can login using the registered username and password.

After successful login, the Student Management System window opens.

The user can then add new students or manage existing student records.

The user can select a student from the table to view or update the information.

The user can also search for a student or use the course filter.

All changes made to the student records are stored in the JSON file.

## How to Run

Make sure Python is installed on the computer.

Open the project folder in VS Code or another Python editor.

Run the `login.py` file.

The login window will open.

If you are a new user, click Register and create an account.

After registration, login using the username and password.

After successful login, the Student Management System will open.

## Advantages

- Simple and easy to use
- No database is required
- Student information is stored in JSON
- Provides login and registration
- Provides basic input validation
- Provides search functionality
- Provides dynamic course filtering
- Uses Object-Oriented Programming
- Uses a graphical interface

## Limitations

- Student data is stored in a JSON file instead of a database.
- The application is a desktop application.
- The login system uses a basic JSON based storage system.
- The application is mainly suitable for small student records.
- The email validation checks only a basic email format.

## Future Improvements

The project can be improved by adding more features in the future.

Some possible improvements are:

- Add student attendance
- Add student marks
- Add report generation
- Add export to Excel
- Add export to PDF
- Add password encryption
- Add different user roles
- Add backup and restore
- Add more student filters
- Improve the user interface

## Conclusion

The Student Management System is a Python based desktop application for managing student records.

The project provides basic student management operations such as adding, updating, deleting, searching and filtering students.

It also includes login and registration functionality.

The project helped in understanding Python programming, Tkinter GUI development, Object-Oriented Programming, JSON file handling, input validation and exception handling.

The application is simple and can be further improved by adding more features in the future.

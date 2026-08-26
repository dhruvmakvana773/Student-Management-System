class Student:

    def __init__(self, student_id, name, email, phone, course):
        self.student_id = student_id
        self.name = name
        self.email = email
        self.phone = phone
        self.course = course

    def to_dict(self):
        return {
            "student_id": self.student_id,
            "name": self.name,
            "email": self.email,
            "phone": self.phone,
            "course": self.course
        }
    
    def display_info(self):
        return (
            f"ID: {self.student_id}, "
            f"Name: {self.name}, "
            f"Email: {self.email}, "
            f"Phone: {self.phone}, "
            f"Course: {self.course}"
        )
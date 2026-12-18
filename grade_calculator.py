"""
Student Grade Calculator
A beginner-friendly Python project using functions, if-elif-else,
while loops, input validation, and basic error handling.
"""

def calculate_grade(marks):
    """Return the grade and an encouraging message for marks from 0 to 100."""
    if marks >= 90:
        return "A", "Excellent work! Keep shining! 🌟"
    elif marks >= 80:
        return "B", "Very Good! Keep it up! 👍"
    elif marks >= 70:
        return "C", "Good effort! You can do even better! 😊"
    elif marks >= 60:
        return "D", "You passed! Keep practising and improving. 💪"
    else:
        return "F", "Don't give up! Learn from this and try again. ❤️"


def get_valid_marks():
    """Keep asking until the user enters a valid number between 0 and 100."""
    while True:
        try:
            marks = float(input("Enter marks (0-100): "))
            if 0 <= marks <= 100:
                return marks
            print("Invalid marks! Please enter a value from 0 to 100.")
        except ValueError:
            print("Invalid input! Please enter a number, such as 85 or 72.5.")


def main():
    print("=" * 40)
    print("       STUDENT GRADE CALCULATOR")
    print("=" * 40)

    student_name = input("Enter student name: ").strip()
    while not student_name:
        print("Name cannot be empty.")
        student_name = input("Enter student name: ").strip()

    marks = get_valid_marks()
    grade, message = calculate_grade(marks)

    print("\n" + "=" * 40)
    print(f"RESULT FOR {student_name.upper()}")
    print("=" * 40)
    print(f"Marks : {marks:g}/100")
    print(f"Grade : {grade}")
    print(f"Message: {message}")
    print("=" * 40)


if __name__ == "__main__":
    main()

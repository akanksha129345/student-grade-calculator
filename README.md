# Student Grade Calculator

## 1. Project Overview
The Student Grade Calculator is a beginner-friendly Python application. It accepts a student's name and marks, validates the input, assigns a grade, and displays an encouraging message.

### Objectives
- Practise decision-making with `if-elif-else`.
- Use comparison operators to check mark ranges.
- Use a `while` loop for input validation.
- Create reusable functions.
- Handle invalid numeric input with `try-except`.

## 2. Grading Logic

| Marks | Grade | Message |
|---|---|---|
| 90–100 | A | Excellent work! Keep shining! |
| 80–89.99 | B | Very Good! Keep it up! |
| 70–79.99 | C | Good effort! You can do even better! |
| 60–69.99 | D | You passed! Keep practising and improving. |
| 0–59.99 | F | Don't give up! Learn from this and try again. |

The program accepts whole numbers and decimal marks from 0 through 100.

## 3. Project Structure

```text
student_grade_calculator/
├── grade_calculator.py
├── README.md
├── test_cases.txt
└── screenshots/
    └── README.txt
```

## 4. Requirements
- Python 3.8 or later
- No external Python packages are required.

## 5. Setup and Run Instructions

1. Install Python from https://www.python.org/downloads/ if it is not already installed.
2. Download or clone this repository.
3. Open Command Prompt or a terminal in the project folder.
4. Run:

   ```bash
   python grade_calculator.py
   ```

   On some Windows systems, use:

   ```bash
   py grade_calculator.py
   ```

5. Enter the student's name and marks when prompted.

## 6. Code Structure and Functions

### `calculate_grade(marks)`
- Receives the student's marks.
- Uses `if-elif-else` to select a grade.
- Returns the grade and a matching message.

### `get_valid_marks()`
- Uses a `while True` loop to keep asking for marks.
- Checks that marks are between 0 and 100.
- Uses `try-except` to handle text or other invalid numeric input.
- Returns only valid marks.

### `main()`
- Displays the title.
- Gets and validates the student's name.
- Calls the marks input and grade functions.
- Displays the final result.

## 7. Algorithm
1. Start the program.
2. Ask for the student's name.
3. If the name is empty, ask again.
4. Ask for marks.
5. If the input is not numeric, show an error and ask again.
6. If marks are outside 0–100, show an error and ask again.
7. Compare marks with the grading ranges.
8. Display the grade and encouraging message.
9. End the program.

## 8. Sample Output

```text
========================================
       STUDENT GRADE CALCULATOR
========================================
Enter student name: Priya
Enter marks (0-100): 85

========================================
RESULT FOR PRIYA
========================================
Marks : 85/100
Grade : B
Message: Very Good! Keep it up! 👍
========================================
```

## 9. Testing
See `test_cases.txt` for normal, boundary, and invalid-input tests.

## 10. Screenshots for Submission
Run the program and capture screenshots of:
- A successful result (for example, marks 85).
- An invalid marks entry (for example, 120) followed by a valid entry.
- A non-numeric entry (for example, `abc`) followed by a valid entry.

Save the screenshots as PNG or JPG files inside the `screenshots/` folder before submitting to GitHub. Do not use sample or edited output as proof of execution.

## 11. Technical Details
- **Input:** student name and marks.
- **Processing:** validation loop followed by conditional grade selection.
- **Output:** marks, grade, and encouraging message.
- **Data structures:** simple variables and a tuple returned by `calculate_grade`.
- **Error handling:** `ValueError` is caught when the user enters non-numeric marks.
- **Architecture:** a small modular, function-based command-line program.

## 12. Future Improvements
- Calculate grades for multiple students in one run.
- Save results to a CSV file.
- Add subject-wise marks and percentage calculation.

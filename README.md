# Student Performance Analyzer

A simple Python command-line application that accepts student marks and generates an academic performance report.

## Features
- Accepts a student's name and any number of subjects
- Validates marks (0–100)
- Calculates total and average marks
- Assigns a grade based on the average
- Determines pass/fail status (40 marks required in every subject)
- Lists subjects in which the student did not pass
- Supports analyzing multiple students in one run

## Technologies
- Python 3
- VS Code or Google Colab

## How to run
1. Install Python 3.
2. Download or clone this repository.
3. Open a terminal in the project folder.
4. Run:

   ```bash
   python main.py
   ```

## Grading rules
| Average | Grade |
|---|---|
| 90–100 | A+ |
| 80–89.99 | A |
| 70–79.99 | B |
| 60–69.99 | C |
| 50–59.99 | D |
| 40–49.99 | E |
| Below 40 | F |

A student passes only if they score at least 40 in every subject. If any subject is below 40, the overall result is FAIL and the overall grade is F.

These are the project's assumed grading rules and can be changed to match the institution's requirements.

## Python concepts used
- Variables and data types
- Conditional statements (`if`, `elif`, `else`)
- Loops (`while`, `for`)
- Functions
- Lists
- Dictionaries

## Example
For marks 85, 78, 90, 88 and 80:
- Total: 421
- Average: 84.20%
- Grade: A
- Result: PASS

## Author
G. Varsha

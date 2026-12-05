# Student Marks Analyzer – Specification

## 1. Project Overview
Build a Python script that reads student marks from a CSV file, calculates each student's average across three subjects (Python, SQL, and AI), and assigns a letter grade based on the calculated average.

## 2. Input and Output
- **Input:** A CSV file named `marks.csv` containing the columns: `Student`, `Python`, `SQL`, and `AI`.
- **Output:** Display each valid student's name, average mark (rounded to 2 decimal places), and letter grade.

## 3. Grade Bands

| Average Mark | Letter Grade |
|---|---|
| 90–100 | A |
| 80–<90 | B |
| 70–<80 | C |
| 60–<70 | D |
| Below 60 | F |

## 4. Edge Cases
1. **Empty File:** Display a clear error message if the CSV file contains no student records.
2. **Missing Mark:** Reject the affected student's record and display an informative error message. Continue processing other valid records.
3. **Invalid Mark:** Reject any student record containing a mark below 0 or above 100, and display an informative error message.

## 5. Expected Checks
1. A student with marks of 90, 90, and 90 should have an average of 90.00 and grade A.
2. A student with marks of 80, 80, and 80 should have an average of 80.00 and grade B.
3. A student with marks of 70, 70, and 70 should have an average of 70.00 and grade C.
4. An empty CSV file should produce a clear error message.
5. A record with a missing mark or a mark above 100 should be rejected without preventing other valid student records from being processed.

## 6. Constraints
- Use Python 3.11.
- Use only Python Standard Library modules.
- Do not use real student data.
- Keep the Python script under 100 lines.
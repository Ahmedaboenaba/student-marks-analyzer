# Student Marks Analyzer

A simple Python application that reads student marks from a CSV file, validates the input data, calculates student averages, and assigns letter grades.

## Features

- Read student marks from a CSV file.
- Validate student records and subject marks.
- Handle missing and invalid marks.
- Calculate student averages.
- Assign letter grades based on predefined grade bands.
- Display informative error messages.

## Requirements

- Python 3.11 or later.
- No external libraries required.

## Project Structure

```text
student-marks-analyzer/
├── .github/
│   └── copilot-instructions.md
├── marks.csv
├── main.py
├── SPEC.md
├── REVIEW.md
└── README.md
```

## How to Run

1. Clone the repository.
2. Open the project directory.
3. Make sure marks.csv contains the required columns:

   `Student,Python,SQL,AI`

4. Run:

   `python main.py`

## Grade Scale

| Average | Grade |
|---|---|
| 90–100 | A |
| 80–89.99 | B |
| 70–79.99 | C |
| 60–69.99 | D |
| Below 60 | F |

## Technologies

- Python 3.11
- CSV Module
- Git & GitHub
- GitHub Copilot Agent Mode

## Development Approach

The project was developed incrementally using an AI coding agent. The implementation was reviewed and tested against the written specification.

All student data is synthetic and created for educational purposes.
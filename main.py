import csv


SUBJECTS = ("Python", "SQL", "AI")
REQUIRED_COLUMNS = ("Student", *SUBJECTS)


def calculate_average(marks):
    return sum(marks) / len(marks)


def get_letter_grade(average):
    if average >= 90:
        return "A"
    if average >= 80:
        return "B"
    if average >= 70:
        return "C"
    if average >= 60:
        return "D"
    return "F"


def main():
    try:
        with open("marks.csv", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            if reader.fieldnames is None:
                print("Error: marks.csv is empty.")
                return

            missing_columns = [name for name in REQUIRED_COLUMNS if name not in reader.fieldnames]
            if missing_columns:
                print(f"Error: missing required columns: {', '.join(missing_columns)}.")
                return

            row_count = 0
            valid_count = 0
            for row_number, row in enumerate(reader, start=2):
                row_count += 1
                student = (row.get("Student") or "").strip()
                errors = []
                marks = {}

                if not student:
                    errors.append("missing student name")
                for subject in SUBJECTS:
                    value = row.get(subject)
                    if value is None or not value.strip():
                        errors.append(f"missing {subject} mark")
                        continue
                    try:
                        mark = float(value)
                    except ValueError:
                        errors.append(f"invalid {subject} mark {value!r}")
                        continue
                    if not 0 <= mark <= 100:
                        errors.append(f"{subject} mark {mark:g} is outside 0-100")
                    else:
                        marks[subject] = mark

                if errors:
                    label = student or "unnamed student"
                    print(f"Error on row {row_number} ({label}): {'; '.join(errors)}.")
                    continue

                valid_count += 1
                average = calculate_average([marks[subject] for subject in SUBJECTS])
                grade = get_letter_grade(average)
                print(f"{student}: Average={average:.2f}, Grade={grade}")

            if row_count == 0:
                print("Error: marks.csv contains no student records.")
            elif valid_count == 0:
                print("No valid student records found.")
    except FileNotFoundError:
        print("Error: marks.csv was not found.")


if __name__ == "__main__":
    main()
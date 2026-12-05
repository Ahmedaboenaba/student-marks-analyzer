## SPEC review

By inspection, the required workflow in `main.py` matches `SPEC.md`: it reads the required CSV columns, converts and range-checks marks, skips invalid rows, handles empty/header-only files, calculates averages, formats them to two decimals, and uses the specified grade thresholds. It uses only the standard library and is under 100 lines. The grade is based on the unrounded average, which is appropriate for the specified bands.

The findings below are concrete edge-case limitations or assumptions, not failures of the normal `python main.py` workflow from the project directory.

| What | Why | How to verify / test |
|---|---|---|
| `main.py:26` opens `marks.csv` relative to the current working directory. | Running the script by its full path while the working directory is elsewhere will look for the CSV in the wrong directory and report it missing. The documented command works when run from the project directory. | From another directory, run the script by its full path while leaving `marks.csv` beside it; verify that it fails to find the file. |
| `main.py:26` reads with `encoding="utf-8"` and `main.py:32` requires an exact `Student` header. | A UTF-8 BOM at the start of a CSV—common in some spreadsheet exports—becomes part of the first header, so the file may be rejected as missing `Student`. | Add a UTF-8 BOM before `Student` in the header and run the script; check whether it reports the column missing. |
| `main.py:27` accepts duplicate headers; `main.py:32` only checks that required names are present. | With a duplicate subject header, `DictReader` can overwrite the earlier column’s value in each row, allowing an ambiguous CSV to produce a misleading average. | Try `Student,Python,Python,SQL,AI` with conflicting values in the two `Python` columns; check whether the row is accepted and which value is used. |
| `main.py:8-9` assumes `marks` is non-empty and supports both iteration and `len()`. | The current caller supplies a three-item list, so this does not break the normal workflow. Direct calls with an iterator raise `TypeError`; an empty sequence raises `ZeroDivisionError`. | Call `calculate_average(iter([80, 80, 80]))` and `calculate_average([])`; observe the exceptions. |

The SPEC’s “do not use real student data” constraint cannot be confirmed from the reviewed source files; `main.py` itself does not embed student records.

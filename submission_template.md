# AI Code Review Assignment (Python)

## Candidate

- Name: Edson Mugisha
- Approximate time spent: 75 mins

---

# Task 1 — Average Order Value

## 1) Code Review Findings

### Critical bugs

- The function sums up the total number of no-cancelled orders. But later it devides that total with the whole number of orders including cancelled.

- At some point we can have an empty orders list, which can lead to raising of ZeroDivisionError.

### Edge cases & risks

- All orders may be cancelled
- Missing of keys (status or amount)
- Non-numeric value of amount

### Code quality / design issues

- Counting logic originally did not align with filtering logic

## 2) Proposed Fixes / Improvements

### Summary of changes

- Count only non-cancelled orders with valid numeric amounts
- Prevent division by zero by returning 0 when no valid orders exist.

### Corrected code

See `correct_task1.py`

> Note: The original AI-generated code is preserved in `task1.py`.

### Testing Considerations

If you were to test this function, what areas or scenarios would you focus on, and why?

- Mix cancelled and non-cancelled orders.
- Provide an empty order list.
- Try orders with missing or invalid amount fields

## 3) Explanation Review & Rewrite

### AI-generated explanation (original)

> This function calculates average order value by summing the amounts of all non-cancelled orders and dividing by the number of orders. It correctly excludes cancelled orders from the calculation.

### Issues in original explanation

- Cancelled orders were excluded from the summation but still be considered in the divisor

### Rewritten explanation

- This function calculates the average order value for non-cancelled orders only. It sums numeric order amounts and divides by the count of valid, non-cancelled orders. Orders with missing or invalid data are ignored, and the function safely returns zero when no valid orders are present.

## 4) Final Judgment

- Decision: Approve
- Justification: The corrected implementation aligns business logic with counting logic, adds defensive checks, and safely handles edge cases.
- Confidence & unknowns: High confidence. Behavior depends on business rules for missing status or non-numeric amounts.

---

# Task 2 — Count Valid Emails

## 1) Code Review Findings

### Critical bugs

- Original implementation treated any string containing @ as a valid email, which is incorrect

### Edge cases & risks

- Invalid formats such as missing local part or domain that are most important part of a valid email
- Can accomodate multiple @ symbols since it take every string with @ to be a valid email

### Code quality / design issues

- No proper and formal definition of what the valid emailw should look like and what constitutes it (parts of it)
- Over--permission to the email validity logic in the original codes

## 2) Proposed Fixes / Improvements

### Summary of changes

- Introduction of regex to enforce the valid email format
- Explicitly restricted validation to string inputs

### Corrected code

See `correct_task2.py`

> Note: The original AI-generated code is preserved in `task2.py`.

### Testing Considerations

If you were to test this function, what areas or scenarios would you focus on, and why?

- Clearly invalid formats (missing parts, multiple @) just to see how much invalid email it take as valid
- Empty input list to see how it handles it
  -Mixed input types (strings and non-strings) to check if it handles the mixture of numbers and characters

## 3) Explanation Review & Rewrite

### AI-generated explanation (original)

> This function counts the number of valid email addresses in the input list. It safely ignores invalid entries and handles empty input correctly.

### Issues in original explanation

- Incorrectly claims email validity without proper validation.
- Does not define the validation criteria

### Rewritten explanation

- This function counts email addresses that match a basic valid email pattern using a regular expression. Non-string values and invalid formats are ignored

## 4) Final Judgment

- Decision: Approve
- Justification: The corrected implementation applies appropriate validation logic while remaining simple and safe
- Confidence & unknowns: High confidence. Regex covers common cases but is not a full RFC-compliant validator.

---

# Task 3 — Aggregate Valid Measurements

## 1) Code Review Findings

### Critical bugs

- Original implementation divided by the total number of input values instead of the number of valid measurements, producing an incorrect average
- Risk of division by zero for empty input

### Edge cases & risks

- Lists containing only None or non-numeric values
- Mixed data types leading to unsafe type conversion.

### Code quality / design issues

- Filtering logic did not align with counting logic in the original code.
- Unsafe use of float(v) without type checking.

## 2) Proposed Fixes / Improvements

### Summary of changes

- Count only numeric measurements (int and float).
- Remove unsafe casting and rely on explicit type checking.
- Safely handle empty or fully invalid input by returning 0.

### Corrected code

See `correct_task3.py`

> Note: The original AI-generated code is preserved in `task3.py`.

### Testing Considerations

If you were to test this function, what areas or scenarios would you focus on, and why?

- Mixed numeric and non-numeric values just to check how the type conversion is handled.
- Input with only invalid values to check how type conversion (type casting) and devision will be handled
- Empty list input, to check if i could get ZeroDivisionError

## 3) Explanation Review & Rewrite

### AI-generated explanation (original)

> This function calculates the average of valid measurements by ignoring missing values (None) and averaging the remaining values. It safely handles mixed input types and ensures an accurate average

### Issues in original explanation

- Claims an accurate average despite incorrect divisor.
- Incorrectly states safe handling of mixed input types.

### Rewritten explanation

- This function calculates the average of numeric measurements only. Non-numeric and missing values are ignored, and division by zero is safely avoided.

## 4) Final Judgment

- Decision: Approve
- Justification: The corrected implementation fixes the averaging logic, adds explicit type validation, and safely handles edge cases.
- Confidence & unknowns: High confidence. Assumes only numeric values represent valid measurements.

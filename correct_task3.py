# Write your corrected implementation for Task 3 here.
# Do not modify `task3.py`.

def average_valid_measurements(values):
    total = 0
    count = 0

    for v in values:
        if isinstance(v, (int, float)):
            total += v
            count += 1

    return total / count if count > 0 else 0

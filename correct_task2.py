# Write your corrected implementation for Task 2 here.
# Do not modify `task2.py`.

import re

def count_valid_emails(emails):
    pattern = r'/^[^@\s]+@[^@\s]+\.[^@\s]+$/'
    count = 0

    for email in emails:
        if isinstance(email, str) and re.match(pattern, email):
            count += 1

    return count

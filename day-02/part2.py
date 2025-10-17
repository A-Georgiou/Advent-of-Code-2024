import os
import sys

# Combine utils path with curr path.
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'utils'))
from parser import Parser

# Parse input file into rows of int's.
parsed_input = Parser(file_path='input.txt').parse_lines(int)

def is_safe_sequence(row, increasing=True):
    """Check if row is a safe sequence with minor changes in the specified direction."""
    for i in range(len(row) - 1):
        diff = (row[i + 1] - row[i]) if increasing else (row[i] - row[i + 1])
        if diff < 1 or diff > 3:
            return False
    return True

# Exhaustive search for a safe row, checking removal of each element in row.
def exhaustive_row_safe_check(row):
    if is_safe_sequence(row, True) or is_safe_sequence(row, False):
        return True

    for i in range(len(row)):
        modified_row = row[:i] + row[i + 1:]
        if is_safe_sequence(modified_row, True) or is_safe_sequence(modified_row, False):
            return True
    return False

safe_count = sum(exhaustive_row_safe_check(row) for row in parsed_input)
print("Safe Count:", safe_count)
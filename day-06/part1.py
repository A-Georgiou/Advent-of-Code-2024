import os
import sys

sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'utils'))
from parser import Parser

# Directions: Up, Right, Down, Left
DIRECTIONS = [(-1, 0), (0, 1), (1, 0), (0, -1)]

def get_guard_position(board):
    """Find the starting position of the guard (marked with '^')."""
    for row_idx, row in enumerate(board):
        for col_idx, cell in enumerate(row):
            if cell == '^':
                return row_idx, col_idx
    return None, None

def in_bounds(board, row, col):
    """Check if the position is within the board boundaries."""
    return 0 <= row < len(board) and 0 <= col < len(board[row])

def simulate_guard_path(board, start_row, start_col):
    """Simulate the guard's path and return all visited positions."""
    visited = set()
    pos_row, pos_col = start_row, start_col
    curr_dir = 0  # Start facing up
    
    while True:
        visited.add((pos_row, pos_col))
        
        # Calculate next position
        d_row, d_col = DIRECTIONS[curr_dir]
        new_row, new_col = pos_row + d_row, pos_col + d_col
        
        # Check if guard leaves the board
        if not in_bounds(board, new_row, new_col):
            break
        
        # Check if next position is an obstacle
        if board[new_row][new_col] == '#':
            # Turn right
            curr_dir = (curr_dir + 1) % 4
        else:
            # Move forward
            pos_row, pos_col = new_row, new_col
    
    return visited

def guard_traverse():
    board = [list(row) for row in Parser(file_path='input.txt').parse_lines(str, flatten=True)]
    guard_row, guard_col = get_guard_position(board)
    visited_positions = simulate_guard_path(board, guard_row, guard_col)
    print("Unique Visited:", len(visited_positions))

if __name__ == "__main__":
    guard_traverse()

import os
import sys
from collections import defaultdict
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'utils'))
from parser import Parser

def generate_node_map(board):
    """Create a mapping of frequency to list of antenna positions."""
    node_map = defaultdict(list)
    for i in range(len(board)):
        for j in range(len(board[i])):
            if board[i][j] != '.':
                node_map[board[i][j]].append((i, j))
    return node_map

def compute_new_positions(x1, y1, x2, y2, board_height, board_width):
    """Calculate antinode position based on two antenna positions."""
    dx = x2 - x1
    dy = y2 - y1
    new_x, new_y = x1 - dx, y1 - dy
    new_positions = set()
    if 0 <= new_x < board_height and 0 <= new_y < board_width:
        new_positions.add((new_x, new_y))
    return new_positions

def generate_anti_nodes(positions, board_height, board_width):
    """Generate all antinode positions for a set of antennas."""
    new_positions = set()
    for i in range(len(positions)):
        for j in range(i + 1, len(positions)):
            new_positions.update(compute_new_positions(*positions[i], *positions[j], board_height, board_width))
            new_positions.update(compute_new_positions(*positions[j], *positions[i], board_height, board_width))
    return new_positions

if __name__ == "__main__":
    board = [list(x) for x in Parser(file_path='input.txt').parse_lines(str, flatten=True)]
    node_map = generate_node_map(board)
    board_height, board_width = len(board), len(board[0]) if board else 0
    positions = set()
    for key, value in node_map.items():
        positions = positions.union(generate_anti_nodes(value, board_height, board_width))
    print('Unique anti-node positions:', len(positions))
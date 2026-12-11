"""Board constants and validation helpers."""

import copy


SIZE = 9
EMPTY = 0


def deep_copy(board: list[list[int]]) -> list[list[int]]:
    """Return a deep copy of a Sudoku board."""
    return copy.deepcopy(board)


def create_empty_board() -> list[list[int]]:
    """Create an empty 9x9 Sudoku board."""
    return [[EMPTY for _ in range(SIZE)] for _ in range(SIZE)]


def is_safe(
    board: list[list[int]],
    row: int,
    col: int,
    num: int,
) -> bool:
    """Return whether a number can be placed at a board position."""
    for x in range(SIZE):
        if board[row][x] == num or board[x][col] == num:
            return False

    start_row = row - row % 3
    start_col = col - col % 3
    for i in range(3):
        for j in range(3):
            if board[start_row + i][start_col + j] == num:
                return False
    return True

"""Sudoku puzzle generation."""

import random

from sudoku.board import EMPTY, SIZE, create_empty_board, deep_copy
from sudoku.solver import count_solutions, fill_board


DIFFICULTY_CLUES = {
    "easy": 40,
    "medium": 32,
    "hard": 26,
}


def generate_puzzle(
    difficulty: str | int = "medium",
) -> tuple[list[list[int]], list[list[int]]]:
    """Return a unique puzzle and its completed solution."""
    if isinstance(difficulty, int) and not isinstance(difficulty, bool):
        target_clues = difficulty
    elif isinstance(difficulty, str) and difficulty in DIFFICULTY_CLUES:
        target_clues = DIFFICULTY_CLUES[difficulty]
    else:
        raise ValueError(f"Unknown difficulty: {difficulty}")

    board = create_empty_board()
    fill_board(board)
    solution = deep_copy(board)

    positions = [
        (row, col)
        for row in range(SIZE)
        for col in range(SIZE)
    ]
    random.shuffle(positions)
    clues = SIZE * SIZE

    for row, col in positions:
        if clues <= target_clues:
            break

        value = board[row][col]
        board[row][col] = EMPTY
        if count_solutions(board) == 1:
            clues -= 1
        else:
            board[row][col] = value

    puzzle = deep_copy(board)
    return puzzle, solution

"""Sudoku puzzle generation."""

import random

from sudoku.board import EMPTY, SIZE, create_empty_board, deep_copy
from sudoku.solver import fill_board


def remove_cells(board: list[list[int]], clues: int) -> None:
    """Remove cells from a completed board until the requested clue count."""
    attempts = SIZE * SIZE - clues
    while attempts > 0:
        row = random.randrange(SIZE)
        col = random.randrange(SIZE)
        if board[row][col] != EMPTY:
            board[row][col] = EMPTY
            attempts -= 1


def generate_puzzle(
    clues: int = 35,
) -> tuple[list[list[int]], list[list[int]]]:
    """Return a puzzle and its completed solution."""
    board = create_empty_board()
    fill_board(board)
    solution = deep_copy(board)
    remove_cells(board, clues)
    puzzle = deep_copy(board)
    return puzzle, solution

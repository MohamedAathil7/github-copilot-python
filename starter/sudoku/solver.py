"""Sudoku board-filling logic."""

import random

from sudoku.board import EMPTY, SIZE, deep_copy, is_safe


def fill_board(board: list[list[int]]) -> bool:
    """Fill a board in place using backtracking."""
    for row in range(SIZE):
        for col in range(SIZE):
            if board[row][col] == EMPTY:
                possible = list(range(1, SIZE + 1))
                random.shuffle(possible)
                for candidate in possible:
                    if is_safe(board, row, col, candidate):
                        board[row][col] = candidate
                        if fill_board(board):
                            return True
                        board[row][col] = EMPTY
                return False
    return True


def count_solutions(board: list[list[int]], limit: int = 2) -> int:
    """Count up to limit solutions for a copy of a Sudoku board."""
    if limit <= 0:
        return 0

    working_board = deep_copy(board)
    solution_count = 0

    def backtrack() -> bool:
        nonlocal solution_count

        best_row = -1
        best_col = -1
        best_candidates: list[int] = []

        for row in range(SIZE):
            for col in range(SIZE):
                if working_board[row][col] != EMPTY:
                    continue

                candidates = [
                    candidate
                    for candidate in range(1, SIZE + 1)
                    if is_safe(working_board, row, col, candidate)
                ]
                if not candidates:
                    return False
                if not best_candidates or len(candidates) < len(best_candidates):
                    best_row = row
                    best_col = col
                    best_candidates = candidates

        if not best_candidates:
            solution_count += 1
            return solution_count >= limit

        for candidate in best_candidates:
            working_board[best_row][best_col] = candidate
            if backtrack():
                working_board[best_row][best_col] = EMPTY
                return True
            working_board[best_row][best_col] = EMPTY
        return False

    backtrack()
    return solution_count

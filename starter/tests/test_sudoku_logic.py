import pytest

from sudoku.board import create_empty_board, is_safe
from sudoku.generator import generate_puzzle
from sudoku.solver import count_solutions


def assert_valid_completed_grid(grid):
    """Assert that a grid contains valid rows, columns, and boxes."""
    expected = set(range(1, 10))

    assert len(grid) == 9
    assert all(len(row) == 9 for row in grid)
    assert all(set(row) == expected for row in grid)
    assert all(
        {grid[row][column] for row in range(9)} == expected
        for column in range(9)
    )
    assert all(
        {
            grid[row][column]
            for row in range(box_row, box_row + 3)
            for column in range(box_column, box_column + 3)
        }
        == expected
        for box_row in range(0, 9, 3)
        for box_column in range(0, 9, 3)
    )


def test_generate_puzzle_returns_9_by_9_puzzle_and_solution():
    puzzle, solution = generate_puzzle()

    assert len(puzzle) == 9
    assert len(solution) == 9
    assert all(len(row) == 9 for row in puzzle)
    assert all(len(row) == 9 for row in solution)


def test_generated_solution_is_valid_completed_sudoku_grid():
    _, solution = generate_puzzle()

    assert_valid_completed_grid(solution)


def test_generated_puzzle_matches_solution_and_has_requested_clues():
    clues = 30
    puzzle, solution = generate_puzzle(clues)

    assert sum(cell != 0 for row in puzzle for cell in row) == clues
    assert all(
        puzzle[row][column] == 0
        or puzzle[row][column] == solution[row][column]
        for row in range(9)
        for column in range(9)
    )


@pytest.mark.parametrize(
    ("difficulty", "expected_clues"),
    [
        ("easy", 40),
        ("medium", 32),
        ("hard", 26),
    ],
)
def test_generated_difficulty_puzzle_is_unique(difficulty, expected_clues):
    puzzle, solution = generate_puzzle(difficulty)

    assert sum(cell != 0 for row in puzzle for cell in row) == expected_clues
    assert count_solutions(puzzle) == 1
    assert all(
        puzzle[row][column] == 0
        or puzzle[row][column] == solution[row][column]
        for row in range(9)
        for column in range(9)
    )


def test_unknown_difficulty_raises_value_error():
    with pytest.raises(ValueError):
        generate_puzzle("bogus")


@pytest.mark.parametrize(
    ("row", "column"),
    [
        (0, 1),
        (1, 0),
        (1, 1),
    ],
)
def test_is_safe_rejects_duplicate_in_row_column_and_box(row, column):
    board = create_empty_board()
    board[0][0] = 5

    assert is_safe(board, row, column, 5) is False

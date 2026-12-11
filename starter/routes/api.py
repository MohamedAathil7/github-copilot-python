"""Sudoku API routes."""

import random

from flask import (
    Blueprint,
    Response,
    current_app,
    jsonify,
    render_template,
    request,
)

from sudoku import generate_puzzle


api = Blueprint("api", __name__)


# Applied from Copilot code review.
@api.errorhandler(Exception)
def handle_unexpected_exception(error: Exception) -> tuple[Response, int]:
    """Return a JSON response for an unexpected exception."""
    current_app.logger.exception("Unexpected exception", exc_info=error)
    return jsonify({"error": "Internal server error"}), 500


def _is_valid_board(board: object) -> bool:
    """Return whether a board has valid 9x9 Sudoku cell values."""
    if not isinstance(board, list) or len(board) != 9:
        return False
    for row in board:
        if not isinstance(row, list) or len(row) != 9:
            return False
        for value in row:
            if (
                isinstance(value, bool)
                or not isinstance(value, int)
                or value < 0
                or value > 9
            ):
                return False
    return True


@api.route("/")
def index() -> str:
    """Render the Sudoku page."""
    return render_template("index.html")


@api.route("/new")
def new_game() -> Response:
    """Create a new game and return its puzzle."""
    difficulty = request.args.get("difficulty", "medium")
    try:
        puzzle, solution = generate_puzzle(difficulty)
    except ValueError as error:
        return jsonify({"error": str(error)}), 400

    game_id = current_app.extensions["game_store"].add_game(puzzle, solution)
    return jsonify({
        "game_id": game_id,
        "puzzle": puzzle,
        "difficulty": difficulty,
    })


@api.route("/check", methods=["POST"])
def check_solution() -> Response | tuple[Response, int]:
    """Check a submitted board against its stored solution."""
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"error": "Missing or invalid JSON"}), 400

    game_id = data.get("game_id")
    board = data.get("board")
    if not isinstance(game_id, str) or not game_id:
        return jsonify({"error": "Missing or invalid game_id"}), 400
    if not _is_valid_board(board):
        return jsonify({"error": "Missing or invalid board"}), 400

    game = current_app.extensions["game_store"].get_game(game_id)
    if game is None:
        return jsonify({"error": "Unknown game_id"}), 404

    solution = game["solution"]
    incorrect = []
    for row in range(9):
        for col in range(9):
            if board[row][col] != 0 and board[row][col] != solution[row][col]:
                incorrect.append([row, col])

    complete = (
        all(value != 0 for row in board for value in row)
        and not incorrect
    )
    return jsonify({"incorrect": incorrect, "complete": complete})


@api.route("/hint", methods=["POST"])
def hint() -> Response | tuple[Response, int]:
    """Return a solution value for a random empty submitted cell."""
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"error": "Missing or invalid JSON"}), 400

    game_id = data.get("game_id")
    board = data.get("board")
    if not isinstance(game_id, str) or not game_id:
        return jsonify({"error": "Missing or invalid game_id"}), 400
    if not _is_valid_board(board):
        return jsonify({"error": "Missing or invalid board"}), 400

    game = current_app.extensions["game_store"].get_game(game_id)
    if game is None:
        return jsonify({"error": "Unknown game_id"}), 404

    empty_cells = [
        (row, col)
        for row in range(9)
        for col in range(9)
        if board[row][col] == 0
    ]
    if not empty_cells:
        return jsonify({"error": "Board is full"}), 400

    row, col = random.choice(empty_cells)
    current_app.extensions["game_store"].increment_hint_count(game_id)
    return jsonify({
        "row": row,
        "col": col,
        "value": game["solution"][row][col],
    })

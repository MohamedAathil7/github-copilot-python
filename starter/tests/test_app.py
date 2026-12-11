import logging
import uuid

import pytest


def test_index_includes_theme_toggle(client):
    response = client.get("/")

    assert response.status_code == 200
    html = response.get_data(as_text=True)
    assert 'id="theme-toggle"' in html
    assert 'aria-pressed="false"' in html
    assert 'aria-label="Switch to dark theme"' in html


def test_get_new_returns_200_and_9_by_9_puzzle(client):
    response = client.get("/new")

    assert response.status_code == 200
    data = response.get_json()
    assert data["game_id"]
    puzzle = data["puzzle"]
    assert len(puzzle) == 9
    assert all(len(row) == 9 for row in puzzle)
    assert data["difficulty"] == "medium"


def test_get_new_with_difficulty_returns_400_for_unknown_value(client):
    response = client.get("/new?difficulty=bogus")

    assert response.status_code == 400
    assert response.get_json() == {"error": "Unknown difficulty: bogus"}


def test_check_before_game_returns_400(client):
    response = client.post("/check", json={"board": [[0] * 9 for _ in range(9)]})

    assert response.status_code == 400


def test_check_with_correct_solution_returns_empty_incorrect_list(client):
    new_response = client.get("/new")
    game_id = new_response.get_json()["game_id"]
    game_store = client.application.extensions["game_store"]
    solution = game_store.get_game(game_id)["solution"]

    response = client.post(
        "/check",
        json={"game_id": game_id, "board": solution},
    )

    assert response.status_code == 200
    data = response.get_json()
    assert data["incorrect"] == []
    assert data["complete"] is True


def test_check_missing_json_returns_400(client):
    response = client.post("/check")

    assert response.status_code == 400
    assert response.get_json() == {"error": "Missing or invalid JSON"}


def test_check_malformed_json_returns_400(client):
    response = client.post(
        "/check",
        data="{",
        content_type="application/json",
    )

    assert response.status_code == 400
    assert response.get_json() == {"error": "Missing or invalid JSON"}


@pytest.mark.parametrize(
    "board",
    [
        None,
        [[0] * 9 for _ in range(8)],
        [[0] * 9 for _ in range(9)] + [[0] * 9],
    ],
)
def test_check_invalid_board_returns_400(client, board):
    game_id = client.get("/new").get_json()["game_id"]
    response = client.post(
        "/check",
        json={"game_id": game_id, "board": board},
    )

    assert response.status_code == 400
    assert response.get_json() == {"error": "Missing or invalid board"}


def test_check_unknown_game_id_returns_404(client):
    response = client.post(
        "/check",
        json={
            "game_id": str(uuid.uuid4()),
            "board": [[0] * 9 for _ in range(9)],
        },
    )

    assert response.status_code == 404
    assert response.get_json() == {"error": "Unknown game_id"}


def test_hint_returns_empty_cell_with_correct_value(client):
    new_response = client.get("/new")
    game_id = new_response.get_json()["game_id"]
    puzzle = new_response.get_json()["puzzle"]
    game_store = client.application.extensions["game_store"]
    solution = game_store.get_game(game_id)["solution"]

    response = client.post(
        "/hint",
        json={"game_id": game_id, "board": puzzle},
    )

    assert response.status_code == 200
    data = response.get_json()
    assert puzzle[data["row"]][data["col"]] == 0
    assert data["value"] == solution[data["row"]][data["col"]]
    assert game_store.get_game(game_id)["hint_count"] == 1


def test_hint_on_full_board_returns_400(client):
    new_response = client.get("/new")
    game_id = new_response.get_json()["game_id"]
    solution = client.application.extensions["game_store"].get_game(
        game_id
    )["solution"]

    response = client.post(
        "/hint",
        json={"game_id": game_id, "board": solution},
    )

    assert response.status_code == 400
    assert response.get_json() == {"error": "Board is full"}


def test_hint_with_unknown_game_returns_404(client):
    response = client.post(
        "/hint",
        json={
            "game_id": str(uuid.uuid4()),
            "board": [[0] * 9 for _ in range(9)],
        },
    )

    assert response.status_code == 404
    assert response.get_json() == {"error": "Unknown game_id"}


def test_check_does_not_list_empty_cells_as_incorrect(client):
    new_response = client.get("/new")
    game_id = new_response.get_json()["game_id"]
    game_store = client.application.extensions["game_store"]
    solution = game_store.get_game(game_id)["solution"]
    board = [row[:] for row in solution]
    board[0][0] = 0
    board[0][1] = solution[0][1] % 9 + 1

    response = client.post(
        "/check",
        json={"game_id": game_id, "board": board},
    )

    assert response.status_code == 200
    assert response.get_json()["incorrect"] == [[0, 1]]


def test_unexpected_exception_returns_json_error(
    client,
    monkeypatch,
    caplog,
):
    def fail(_difficulty):
        raise RuntimeError("unexpected failure")

    monkeypatch.setattr("routes.api.generate_puzzle", fail)

    with caplog.at_level(logging.ERROR):
        response = client.get("/new")

    assert response.status_code == 500
    assert response.get_json() == {"error": "Internal server error"}
    assert "Unexpected exception" in caplog.text
    assert "unexpected failure" in caplog.text

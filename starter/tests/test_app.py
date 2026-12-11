import uuid

import pytest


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

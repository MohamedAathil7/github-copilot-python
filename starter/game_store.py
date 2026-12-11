"""In-memory storage for generated Sudoku games."""

import uuid
from typing import TypedDict


class StoredGame(TypedDict):
    """Store the puzzle, solution, and hint count for a game."""

    puzzle: list[list[int]]
    solution: list[list[int]]
    hint_count: int


class GameStore:
    """Store puzzle and solution pairs by generated game ID."""

    def __init__(self) -> None:
        self._games: dict[str, StoredGame] = {}

    def add_game(
        self,
        puzzle: list[list[int]],
        solution: list[list[int]],
    ) -> str:
        """Store a game and return its generated UUID."""
        game_id = str(uuid.uuid4())
        self._games[game_id] = {
            "puzzle": puzzle,
            "solution": solution,
            "hint_count": 0,
        }
        return game_id

    def get_game(
        self,
        game_id: str,
    ) -> StoredGame | None:
        """Return a stored game or None for an unknown ID."""
        return self._games.get(game_id)

    def increment_hint_count(self, game_id: str) -> int:
        """Increment and return the hint count for a stored game."""
        game = self._games.get(game_id)
        if game is None:
            raise KeyError(game_id)
        game["hint_count"] += 1
        return game["hint_count"]

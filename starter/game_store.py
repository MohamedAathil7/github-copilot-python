"""In-memory storage for generated Sudoku games."""

import uuid


class GameStore:
    """Store puzzle and solution pairs by generated game ID."""

    def __init__(self) -> None:
        self._games: dict[
            str,
            dict[str, list[list[int]]],
        ] = {}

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
        }
        return game_id

    def get_game(
        self,
        game_id: str,
    ) -> dict[str, list[list[int]]] | None:
        """Return a stored game or None for an unknown ID."""
        return self._games.get(game_id)

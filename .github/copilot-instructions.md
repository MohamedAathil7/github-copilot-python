# Copilot instructions — Sudoku (Flask)

## Project
- A Sudoku web game. Backend: Python 3 + Flask in `starter/`.
- Frontend: plain HTML, CSS and vanilla JavaScript ES modules. No frameworks, no build step.
- Features: easy/medium/hard, unique-solution puzzles, live conflict highlighting,
  Check, Hint, timer, Top 10 in localStorage, dark mode, responsive layout.

## Python
- Follow PEP 8. Add type hints and a docstring to every public function.
- Pure Sudoku logic lives in the `sudoku/` package and never imports Flask.
- HTTP routes live in a Flask Blueprint; `app.py` exposes `create_app()`.
- Never send the full solution to the browser. The server checks answers and gives hints.
- Validate every request body. Bad input returns JSON `{"error": "<message>"}`
  with status 400 (404 for an unknown game). Never let an exception become a 500.

## JavaScript and CSS
- Use const/let, arrow functions, async/await with try/catch around every fetch.
- One module per concern: api.js, board.js, timer.js, scoreboard.js, theme.js, main.js.
- Use event delegation on the board container, not one listener per cell.
- Every colour is a CSS custom property, so themes switch with one attribute on <html>.
- Insert user-provided text with textContent, never innerHTML.

## Testing
- pytest, tests in `starter/tests/`, Flask test client for routes.
- Add or update a test with every feature change.
- Run with `python -m pytest -v` from `starter/`.

## How to answer
- Explain the plan in two or three sentences before the code.
- Make the smallest change that meets the request; do not touch unrelated files.
- Add a short comment above any non-obvious logic.
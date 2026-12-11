# Refactor a Sudoku Game written in Python Flask

Use this simple Sudoku game as a starting point to practice your skills with GitHub Copilot. The goal is to refactor the code to use modern technologies, while also adding new features and improving the overall user experience.

## Features

- Generates valid Sudoku puzzles with a unique solution.
- Offers easy, medium, and hard difficulty levels.
- Starts a new game and resets the board, timer, and hint count.
- Provides live conflict highlighting and immediate feedback for invalid entries.
- Checks the current board against the server-side solution.
- Provides hints without sending the full solution to the browser.
- Marks hinted cells with a distinct color.
- Tracks elapsed time and the number of hints used.
- Displays a completion message with the solve time and hint count.
- Saves the Top 10 fastest scores in local storage, including the player's name,
  time, hints used, and difficulty.
- Supports light and dark themes, with the selected theme saved locally.
- Uses a responsive layout for desktop and mobile devices.
- Uses accessible, visually appealing colors.
- Handles invalid requests and unexpected errors with clear JSON error responses.

## Getting Started

Follow these instructions to get a copy of the project up and running on your local machine.

### Dependencies

```
- Modern web browser (Chrome, Firefox, Edge, etc.)
- Python 3
```

### Installation

1. Fork this repository to your GitHub account. (You can use the "Fork" button on the top right corner of the repository page.)

2. Clone your forked repository to your local machine.

3. Open a terminal window and navigate to the "github-copilot-python/starter" directory.

4. Create a Python virtual environment and activate it (optional but highly recommended).

```bash
python3 -m venv .venv
source .venv/bin/activate
```

5. Install required Python packages.

```bash
pip install -r requirements.txt
```

6. Run the Flask app.

```bash
python app.py
```

7. Open http://127.0.0.1:5000 in your browser.

## Project Instructions

Use GitHub Copilot to refactor the code for this game to add more advanced features. The goal is to create a more modern and maintainable codebase and add additional functionality to the final product. You can use any combination of code completion and chat features, like Ask, Edit, or Agent modes.

- Errors should be handled gracefully with appropriate messages to the user.
- Implement a Sudoku board generator that creates a valid Sudoku puzzle with a unique solution.
- Add a timer to track how long it takes to solve the puzzle.
- Implement a solution checker that verifies if the user's solution is correct using event delegation.
- Add a difficulty selector to allow users to choose between easy, medium, and hard puzzles.
- Add a hint feature that provides clues for the user that are noted with unique colors.
- Add a check puzzle button that checks the current state of the board against the solution.
- User should get immediate feedback on their input, such as highlighting invalid entries.
- Top 10 scores should be saved in local storage and displayed on the page with the user's name, time taken, hints used, and difficulty level.
- The game should be responsive and work well on both desktop and mobile devices.
- UI colors should be visually appealing and accessible.
- Completed and correct puzzles should display a congratulatory message with the time taken and hints used and ask for the user's name for Top 10 times.

## How to run the app

Run these commands from the repository root.

### Windows (PowerShell)

```powershell
cd starter
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python app.py
```

### Mac/Linux

```bash
cd starter
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python app.py
```

Open http://127.0.0.1:5000 in a browser.

## Project structure

The application lives in the `starter/` directory:

```text
starter/
|-- app.py                 # Flask application factory
|-- game_store.py          # In-memory game state
|-- routes/
|   `-- api.py             # Flask API routes
|-- sudoku/
|   |-- board.py           # Board validation helpers
|   |-- generator.py       # Puzzle generation
|   `-- solver.py          # Sudoku solving logic
|-- templates/
|   `-- index.html         # Main game page
|-- static/
|   |-- css/
|   |   `-- styles.css     # Game styles and themes
|   `-- js/
|       |-- api.js         # API requests
|       |-- board.js       # Board rendering and input handling
|       |-- main.js        # Application coordination
|       |-- scoreboard.js  # Local Top 10 storage
|       |-- theme.js       # Light/dark theme handling
|       `-- timer.js       # Elapsed-time tracking
|-- tests/
|   |-- conftest.py
|   |-- test_app.py
|   `-- test_sudoku_logic.py
|-- requirements.txt
`-- pytest.ini
```

## Copilot usage

The repository's GitHub Copilot instructions are in
`.github/copilot-instructions.md`. Use that file to keep Copilot's suggestions
aligned with the project's conventions. Copilot prompts and responses are
captured in the root `Screenshots/` folder.

## Running the tests

```bash
cd starter
pip install -r requirements.txt
python -m pytest -v
```
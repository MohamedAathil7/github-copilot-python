const SIZE = 9;

export function initializeBoard() {
  const boardElement = document.getElementById('sudoku-board');
  boardElement.addEventListener('input', (event) => {
    if (!event.target.matches('.sudoku-cell')) {
      return;
    }
    event.target.value = event.target.value.replace(/[^1-9]/g, '');
  });
}

export function renderPuzzle(puzzle) {
  const boardElement = document.getElementById('sudoku-board');
  boardElement.replaceChildren();

  for (let row = 0; row < SIZE; row += 1) {
    const rowElement = document.createElement('div');
    rowElement.className = 'sudoku-row';
    for (let col = 0; col < SIZE; col += 1) {
      const input = document.createElement('input');
      input.type = 'text';
      input.maxLength = 1;
      input.className = 'sudoku-cell';
      input.dataset.row = row;
      input.dataset.col = col;

      const value = puzzle[row][col];
      if (value !== 0) {
        input.value = value;
        input.disabled = true;
        input.className += ' prefilled';
      }
      rowElement.appendChild(input);
    }
    boardElement.appendChild(rowElement);
  }
}

export function readBoard() {
  const inputs = document.querySelectorAll('#sudoku-board .sudoku-cell');
  const board = [];
  for (let row = 0; row < SIZE; row += 1) {
    board[row] = [];
    for (let col = 0; col < SIZE; col += 1) {
      const value = inputs[row * SIZE + col].value;
      board[row][col] = value ? parseInt(value, 10) : 0;
    }
  }
  return board;
}

export function markIncorrectCells(incorrect) {
  const inputs = document.querySelectorAll('#sudoku-board .sudoku-cell');
  const incorrectCells = new Set(
    incorrect.map(([row, col]) => row * SIZE + col)
  );

  inputs.forEach((input, index) => {
    if (input.disabled) {
      return;
    }
    input.className = 'sudoku-cell';
    if (incorrectCells.has(index)) {
      input.className += ' incorrect';
    }
  });
}

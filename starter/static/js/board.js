const SIZE = 9;

export function initializeBoard(onAutoCheck) {
  const boardElement = document.getElementById('sudoku-board');

  boardElement.addEventListener('input', (event) => {
    if (!event.target.matches('.sudoku-cell')) {
      return;
    }

    event.target.value = event.target.value.replace(/[^1-9]/g, '');
    updateConflictClasses(boardElement);
    if (onAutoCheck && isBoardReadyForCheck()) {
      onAutoCheck();
    }
  });

  boardElement.addEventListener('keydown', (event) => {
    if (!event.target.matches('.sudoku-cell')) {
      return;
    }

    const row = Number(event.target.dataset.row);
    const col = Number(event.target.dataset.col);
    let nextRow = row;
    let nextCol = col;

    if (event.key === 'ArrowUp') {
      nextRow -= 1;
    } else if (event.key === 'ArrowDown') {
      nextRow += 1;
    } else if (event.key === 'ArrowLeft') {
      nextCol -= 1;
    } else if (event.key === 'ArrowRight') {
      nextCol += 1;
    } else {
      return;
    }

    if (
      nextRow >= 0 &&
      nextRow < SIZE &&
      nextCol >= 0 &&
      nextCol < SIZE
    ) {
      event.preventDefault();
      boardElement
        .querySelector(
          `[data-row="${nextRow}"][data-col="${nextCol}"]`
        )
        .focus();
    }
  });
}

export function findConflicts(grid) {
  const conflicts = [];

  for (let row = 0; row < SIZE; row += 1) {
    for (let col = 0; col < SIZE; col += 1) {
      const value = grid[row][col];
      if (value === 0) {
        continue;
      }

      for (let otherRow = 0; otherRow < SIZE; otherRow += 1) {
        for (let otherCol = 0; otherCol < SIZE; otherCol += 1) {
          if (row === otherRow && col === otherCol) {
            continue;
          }

          const inSameRow = row === otherRow;
          const inSameCol = col === otherCol;
          const inSameBox =
            Math.floor(row / 3) === Math.floor(otherRow / 3) &&
            Math.floor(col / 3) === Math.floor(otherCol / 3);

          if (
            grid[otherRow][otherCol] === value &&
            (inSameRow || inSameCol || inSameBox)
          ) {
            conflicts.push([row, col]);
            otherRow = SIZE;
            break;
          }
        }
      }
    }
  }

  return conflicts;
}

export function renderPuzzle(puzzle) {
  const boardElement = document.getElementById('sudoku-board');
  boardElement.replaceChildren();

  for (let row = 0; row < SIZE; row += 1) {
    for (let col = 0; col < SIZE; col += 1) {
      const input = document.createElement('input');
      input.type = 'text';
      input.inputMode = 'numeric';
      input.maxLength = 1;
      input.autocomplete = 'off';
      input.className = 'sudoku-cell';
      if (
        (Math.floor(row / 3) + Math.floor(col / 3)) % 2 ===
        1
      ) {
        input.classList.add('box-alt');
      }
      input.dataset.row = row;
      input.dataset.col = col;
      input.setAttribute(
        'aria-label',
        `Row ${row + 1}, column ${col + 1}`
      );

      const value = puzzle[row][col];
      if (value !== 0) {
        input.value = value;
        input.readOnly = true;
        input.className += ' prefilled';
      }
      boardElement.appendChild(input);
    }
  }
}

function updateConflictClasses(boardElement) {
  const conflictCells = new Set(
    findConflicts(readBoard()).map(([row, col]) => row * SIZE + col)
  );
  const inputs = boardElement.querySelectorAll('.sudoku-cell');

  inputs.forEach((input, index) => {
    input.classList.toggle('conflict', conflictCells.has(index));
  });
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

export function isBoardReadyForCheck() {
  const board = readBoard();
  const isFull = board.every((row) => row.every((value) => value !== 0));
  return isFull && findConflicts(board).length === 0;
}

export function applyHint(row, col, value) {
  const input = document.querySelector(
    `#sudoku-board [data-row="${row}"][data-col="${col}"]`
  );
  input.value = value;
  input.readOnly = true;
  input.classList.remove('incorrect', 'conflict');
  input.classList.add('hint', 'prefilled');
}

export function markIncorrectCells(incorrect) {
  const inputs = document.querySelectorAll('#sudoku-board .sudoku-cell');
  const incorrectCells = new Set(
    incorrect.map(([row, col]) => row * SIZE + col)
  );

  inputs.forEach((input, index) => {
    input.classList.toggle(
      'incorrect',
      !input.readOnly && incorrectCells.has(index)
    );
  });
}

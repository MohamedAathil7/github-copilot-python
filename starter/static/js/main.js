import {checkSolution, fetchHint, fetchNewGame} from './api.js';
import {
  applyHint,
  initializeBoard,
  isBoardReadyForCheck,
  markIncorrectCells,
  readBoard,
  renderPuzzle
} from './board.js';
import * as timer from './timer.js';

let gameId = null;
let hintCount = 0;

function setMessage(message, isError) {
  const messageElement = document.getElementById('message');
  messageElement.style.color = isError ? '#d32f2f' : '#388e3c';
  messageElement.textContent = message;
}

function formatElapsed(seconds) {
  const minutes = Math.floor(seconds / 60);
  const remainingSeconds = seconds % 60;
  return `${minutes}:${String(remainingSeconds).padStart(2, '0')}`;
}

function updateHintCount() {
  document.getElementById('hint-count').textContent = `Hints: ${hintCount}`;
}

async function newGame() {
  try {
    const difficulty = document.getElementById('difficulty').value;
    const data = await fetchNewGame(difficulty);
    gameId = data.game_id;
    hintCount = 0;
    updateHintCount();
    renderPuzzle(data.puzzle);
    timer.start();
    setMessage('', false);
  } catch (error) {
    setMessage(error.message, true);
  }
}

async function checkCurrentSolution() {
  try {
    const data = await checkSolution(gameId, readBoard());
    markIncorrectCells(data.incorrect);
    if (data.complete) {
      timer.stop();
      setMessage(
        `Solved in ${formatElapsed(timer.elapsedSeconds())} with ${hintCount} hints`,
        false
      );
    } else if (data.incorrect.length === 0) {
      setMessage('No incorrect cells yet.', false);
    } else {
      setMessage('Some cells are incorrect.', true);
    }
  } catch (error) {
    setMessage(error.message, true);
  }
}

function checkIfComplete() {
  if (isBoardReadyForCheck()) {
    checkCurrentSolution();
  }
}

async function requestHint() {
  try {
    const data = await fetchHint(gameId, readBoard());
    applyHint(data.row, data.col, data.value);
    hintCount += 1;
    updateHintCount();
    setMessage('', false);
    checkIfComplete();
  } catch (error) {
    setMessage(error.message, true);
  }
}

window.addEventListener('load', () => {
  initializeBoard(checkIfComplete);
  document.getElementById('new-game').addEventListener('click', newGame);
  document.getElementById('hint').addEventListener('click', requestHint);
  document
    .getElementById('check-solution')
    .addEventListener('click', checkCurrentSolution);
  newGame();
});

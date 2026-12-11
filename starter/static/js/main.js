import {checkSolution, fetchNewGame} from './api.js';
import {
  initializeBoard,
  markIncorrectCells,
  readBoard,
  renderPuzzle
} from './board.js';

let gameId = null;

function setMessage(message, isError) {
  const messageElement = document.getElementById('message');
  messageElement.style.color = isError ? '#d32f2f' : '#388e3c';
  messageElement.textContent = message;
}

async function newGame() {
  try {
    const difficulty = document.getElementById('difficulty').value;
    const data = await fetchNewGame(difficulty);
    gameId = data.game_id;
    renderPuzzle(data.puzzle);
    setMessage('', false);
  } catch (error) {
    setMessage(error.message, true);
  }
}

async function checkCurrentSolution() {
  try {
    const data = await checkSolution(gameId, readBoard());
    markIncorrectCells(data.incorrect);
    if (data.incorrect.length === 0) {
      setMessage('Congratulations! You solved it!', false);
    } else {
      setMessage('Some cells are incorrect.', true);
    }
  } catch (error) {
    setMessage(error.message, true);
  }
}

window.addEventListener('load', () => {
  initializeBoard();
  document.getElementById('new-game').addEventListener('click', newGame);
  document
    .getElementById('check-solution')
    .addEventListener('click', checkCurrentSolution);
  newGame();
});

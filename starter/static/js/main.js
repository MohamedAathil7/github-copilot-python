import {checkSolution, fetchHint, fetchNewGame} from './api.js';
import {
  applyHint,
  initializeBoard,
  isBoardReadyForCheck,
  markIncorrectCells,
  readBoard,
  renderPuzzle
} from './board.js';
import * as scoreboard from './scoreboard.js';
import * as timer from './timer.js';
import {initializeTheme} from './theme.js';

let gameId = null;
let hintCount = 0;
let completedScore = null;
// Keep the loaded puzzle's difficulty separate from the dropdown, which can change mid-game.
let currentDifficulty = null;

function setMessage(message, isError) {
  const messageElement = document.getElementById('message');
  messageElement.classList.toggle('error', isError);
  messageElement.classList.toggle('success', !isError);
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

function hideScoreEntry() {
  document.getElementById('score-entry').hidden = true;
  completedScore = null;
}

function showScoreEntry(seconds) {
  completedScore = {
    seconds,
    difficulty: currentDifficulty,
    hints: hintCount
  };
  document.getElementById('score-entry').hidden = false;
  document.getElementById('score-name').focus();
}

function saveScore(event) {
  event.preventDefault();
  if (completedScore === null) {
    return;
  }

  scoreboard.addScore({
    name: document.getElementById('score-name').value,
    seconds: completedScore.seconds,
    difficulty: completedScore.difficulty,
    hints: completedScore.hints,
    date: new Date().toISOString()
  });
  scoreboard.render(document.getElementById('scoreboard-body'));
  document.getElementById('score-name').value = '';
  hideScoreEntry();
}

async function newGame() {
  try {
    const difficulty = document.getElementById('difficulty').value;
    const data = await fetchNewGame(difficulty);
    gameId = data.game_id;
    currentDifficulty = data.difficulty;
    hintCount = 0;
    updateHintCount();
    renderPuzzle(data.puzzle);
    timer.start();
    setMessage('', false);
    hideScoreEntry();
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
      const seconds = timer.elapsedSeconds();
      setMessage(
        `Solved in ${formatElapsed(seconds)} with ${hintCount} hints`,
        false
      );
      if (scoreboard.qualifies(seconds, hintCount)) {
        showScoreEntry(seconds);
      } else {
        hideScoreEntry();
      }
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
  initializeTheme();
  initializeBoard(checkIfComplete);
  scoreboard.render(document.getElementById('scoreboard-body'));
  document.getElementById('new-game').addEventListener('click', newGame);
  document.getElementById('hint').addEventListener('click', requestHint);
  document.getElementById('score-entry').addEventListener('submit', saveScore);
  document
    .getElementById('check-solution')
    .addEventListener('click', checkCurrentSolution);
  newGame();
});

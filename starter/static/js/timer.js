let intervalId = null;
let startedAt = null;
let elapsed = 0;

function render() {
  const timerElement = document.getElementById('timer');
  const seconds = elapsedSeconds();
  const minutes = Math.floor(seconds / 60);
  const remainingSeconds = seconds % 60;
  timerElement.textContent =
    `${minutes}:${String(remainingSeconds).padStart(2, '0')}`;
}

function tick() {
  elapsed = Math.floor((Date.now() - startedAt) / 1000);
  render();
}

export function start() {
  stop();
  elapsed = 0;
  startedAt = Date.now();
  render();
  intervalId = setInterval(tick, 250);
}

export function stop() {
  if (intervalId !== null) {
    clearInterval(intervalId);
    intervalId = null;
  }
  if (startedAt !== null) {
    elapsed = Math.floor((Date.now() - startedAt) / 1000);
    startedAt = null;
  }
  render();
}

export function reset() {
  if (intervalId !== null) {
    clearInterval(intervalId);
    intervalId = null;
  }
  startedAt = null;
  elapsed = 0;
  render();
}

export function elapsedSeconds() {
  if (startedAt === null) {
    return elapsed;
  }
  return Math.floor((Date.now() - startedAt) / 1000);
}

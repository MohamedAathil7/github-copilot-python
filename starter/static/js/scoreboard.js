const STORAGE_KEY = 'sudoku.top10';

function compareScores(first, second) {
  return first.seconds - second.seconds || first.hints - second.hints;
}

function normalizeName(name) {
  const trimmedName = String(name || '').trim();
  return trimmedName.slice(0, 20) || 'Anonymous';
}

function formatTime(seconds) {
  const minutes = Math.floor(seconds / 60);
  const remainingSeconds = seconds % 60;
  return `${minutes}:${String(remainingSeconds).padStart(2, '0')}`;
}

export function load() {
  const storedScores = localStorage.getItem(STORAGE_KEY);
  if (!storedScores) {
    return [];
  }

  try {
    const scores = JSON.parse(storedScores);
    return Array.isArray(scores) ? scores : [];
  } catch {
    return [];
  }
}

export function qualifies(seconds, hints) {
  const scores = load();
  if (scores.length < 10) {
    return true;
  }

  const slowest = scores.slice().sort(compareScores)[scores.length - 1];
  return seconds < slowest.seconds ||
    (seconds === slowest.seconds && hints < slowest.hints);
}

export function addScore(entry) {
  const scores = load();
  scores.push({
    name: normalizeName(entry.name),
    seconds: entry.seconds,
    difficulty: entry.difficulty,
    hints: entry.hints,
    date: entry.date || new Date().toISOString()
  });
  scores.sort(compareScores);
  const topScores = scores.slice(0, 10);
  localStorage.setItem(STORAGE_KEY, JSON.stringify(topScores));
  return topScores;
}

export function render(tbody) {
  tbody.replaceChildren();

  load().slice().sort(compareScores).forEach((score, index) => {
    const row = document.createElement('tr');
    const values = [
      String(index + 1),
      normalizeName(score.name),
      formatTime(score.seconds),
      score.difficulty,
      String(score.hints)
    ];

    values.forEach((value) => {
      const cell = document.createElement('td');
      cell.textContent = value;
      row.appendChild(cell);
    });

    tbody.appendChild(row);
  });
}

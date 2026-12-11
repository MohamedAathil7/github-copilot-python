const STORAGE_KEY = 'sudoku.theme';
const DARK_THEME = 'dark';
const LIGHT_THEME = 'light';

function preferredTheme() {
  return window.matchMedia('(prefers-color-scheme: dark)').matches
    ? DARK_THEME
    : LIGHT_THEME;
}

function loadSavedTheme() {
  try {
    return localStorage.getItem(STORAGE_KEY);
  } catch (error) {
    console.error('Unable to load the saved theme.', error);
    return null;
  }
}

function saveTheme(theme) {
  try {
    localStorage.setItem(STORAGE_KEY, theme);
  } catch (error) {
    console.error('Unable to save the selected theme.', error);
  }
}

function applyTheme(theme) {
  const isDark = theme === DARK_THEME;
  const toggle = document.getElementById('theme-toggle');

  document.documentElement.dataset.theme = theme;
  toggle.setAttribute('aria-pressed', String(isDark));
  toggle.setAttribute(
    'aria-label',
    isDark ? 'Switch to light theme' : 'Switch to dark theme'
  );
  toggle.textContent = isDark ? '☀️' : '🌙';
}

export function initializeTheme() {
  const savedTheme = loadSavedTheme();
  const theme =
    savedTheme === DARK_THEME || savedTheme === LIGHT_THEME
      ? savedTheme
      : preferredTheme();
  const toggle = document.getElementById('theme-toggle');

  applyTheme(theme);
  toggle.addEventListener('click', () => {
    const nextTheme =
      document.documentElement.dataset.theme === DARK_THEME
        ? LIGHT_THEME
        : DARK_THEME;
    applyTheme(nextTheme);
    saveTheme(nextTheme);
  });
}

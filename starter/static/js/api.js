export async function fetchNewGame(difficulty) {
  try {
    const response = await fetch(`/new?difficulty=${encodeURIComponent(difficulty)}`);
    const data = await response.json();
    if (!response.ok) {
      throw new Error(data.error || 'Unable to start a new game.');
    }
    return data;
  } catch (error) {
    throw new Error(error.message || 'Unable to start a new game.');
  }
}

export async function checkSolution(gameId, board) {
  try {
    const response = await fetch('/check', {
      method: 'POST',
      headers: {'Content-Type': 'application/json'},
      body: JSON.stringify({game_id: gameId, board})
    });
    const data = await response.json();
    if (!response.ok) {
      throw new Error(data.error || 'Unable to check the solution.');
    }
    return data;
  } catch (error) {
    throw new Error(error.message || 'Unable to check the solution.');
  }
}

export async function fetchHint(gameId, board) {
  try {
    const response = await fetch('/hint', {
      method: 'POST',
      headers: {'Content-Type': 'application/json'},
      body: JSON.stringify({game_id: gameId, board})
    });
    const data = await response.json();
    if (!response.ok) {
      throw new Error(data.error || 'Unable to get a hint.');
    }
    return data;
  } catch (error) {
    throw new Error(error.message || 'Unable to get a hint.');
  }
}

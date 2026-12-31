"""Recognise which game a live API payload belongs to."""
from __future__ import annotations

import re
from typing import Any
from urllib.parse import quote

from .const import SCHEISS_PARIS_LIVE_URL

GAME_CARROM = "carrom"
GAME_SCHEISS_PARIS = "scheiss_paris"

GAME_TITLES = {
    GAME_CARROM: "Carrom",
    GAME_SCHEISS_PARIS: "Scheiß Paris",
}

# Each game needs its own app name, otherwise two entries on the same
# display would overwrite each other.
GAME_APP_NAMES = {
    GAME_CARROM: "carrom",
    GAME_SCHEISS_PARIS: "scheissparis",
}

_TABLE_CODE = re.compile(r"[\w-]{6,}")


def detect_game(data: Any) -> str | None:
    """Return the game a payload belongs to, or None if it is unknown."""
    if not isinstance(data, dict):
        return None
    if "scores" in data:
        return GAME_CARROM
    # Kniffel uses the same layout and names itself in "spiel".
    # Tables without a game only send "tisch", "active" and "text".
    if data.get("spiel") is None and "tisch" in data and "active" in data:
        return GAME_SCHEISS_PARIS
    return None


def normalize_url(value: str) -> str:
    """Accept a full URL or just the Scheiß Paris table code."""
    value = value.strip()
    if _TABLE_CODE.fullmatch(value):
        return SCHEISS_PARIS_LIVE_URL.format(quote(value, safe=""))
    return value

"""Operacje zapisu i odczytu wynikow gry."""

from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path
from typing import Any

SCORES_FILE = Path(__file__).resolve().parent / "wyniki.json"
MAX_STORED_RESULTS = 20


# Ten fragment walidacji wzialem od ChatGPT, bo chcialem lepiej
# zabezpieczyc odczyt przed uszkodzonym JSON-em.
# funkcja
def _is_valid_score_entry(entry: dict[str, Any]) -> bool:
    """Sprawdza, czy pojedynczy rekord wyniku ma poprawny format."""
    if not isinstance(entry.get("timestamp"), str):
        return False

    total_time = entry.get("total_time")
    if not isinstance(total_time, (int, float)):
        return False

    level_times = entry.get("level_times")
    if not isinstance(level_times, list):
        return False

    return all(isinstance(item, (int, float)) for item in level_times)


# To odpowiada za odczyt i sortowanie wynikow.
# funkcja
def load_scores() -> list[dict[str, Any]]:
    """Wczytuje wyniki z pliku JSON i zwraca je posortowane rosnaco."""
    if not SCORES_FILE.exists():
        return []

    try:
        raw_data = json.loads(SCORES_FILE.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return []

    if not isinstance(raw_data, list):
        return []

    parsed_scores: list[dict[str, Any]] = []
    # petla
    for entry in raw_data:
        if not isinstance(entry, dict):
            continue
        if not _is_valid_score_entry(entry):
            continue

        parsed_scores.append(
            {
                "timestamp": entry["timestamp"],
                "total_time": float(entry["total_time"]),
                "level_times": [float(item) for item in entry["level_times"]],
            }
        )

    parsed_scores.sort(key=lambda item: item["total_time"])
    return parsed_scores[:MAX_STORED_RESULTS]


# To odpowiada za zapis nowego wyniku.
# funkcja
def save_score(level_times: list[float], total_time: float) -> None:
    """Zapisuje nowy wynik i utrzymuje liste najlepszych przejsc."""
    scores = load_scores()
    scores.append(
        {
            "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "level_times": [round(value, 2) for value in level_times],
            "total_time": round(total_time, 2),
        }
    )

    scores.sort(key=lambda item: item["total_time"])
    try:
        SCORES_FILE.write_text(
            json.dumps(scores[:MAX_STORED_RESULTS], indent=2, ensure_ascii=False),
            encoding="utf-8",
        )
    except OSError:
        return

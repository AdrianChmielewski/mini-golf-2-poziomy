"""Modele danych uzywane w grze."""

from dataclasses import dataclass

import pygame

# Te klasy trzymaja stan gry i porzadkuja dane miedzy modulami.

@dataclass
class BallState:
    """Przechowuje aktualna pozycje i predkosc pilki."""

    position: pygame.Vector2
    velocity: pygame.Vector2


@dataclass
class SessionState:
    """Przechowuje dane pojedynczej sesji przejscia gry."""

    current_level_index: int
    level_times: list[float]
    level_strokes: int
    total_strokes: int
    level_start_time: float
    total_time: float


@dataclass(frozen=True)
class Button:
    """Reprezentuje pojedynczy przycisk interfejsu."""

    label: str
    action: str
    rect: pygame.Rect

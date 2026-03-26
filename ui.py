"""Elementy interfejsu i renderowanie ekranow."""

from __future__ import annotations

import pygame

from config import (
    AIM_LINE_COLOR,
    BACKGROUND_COLOR,
    BALL_COLOR,
    BALL_OUTLINE,
    BALL_RADIUS,
    BUTTON_COLOR,
    BUTTON_HOVER_COLOR,
    BUTTON_TEXT_COLOR,
    COURSE_BOTTOM,
    COURSE_COLOR,
    COURSE_LEFT,
    COURSE_RIGHT,
    COURSE_TOP,
    HOLE_COLOR,
    HOLE_RADIUS,
    HOLE_RING_COLOR,
    MUTED_TEXT_COLOR,
    OBSTACLE_COLOR,
    PANEL_COLOR,
    TEXT_COLOR,
    WINDOW_HEIGHT,
    WINDOW_WIDTH,
)
from levels import LevelDefinition
from models import BallState, Button, SessionState

# rekurencja: brak

# funkcja
def create_fonts() -> dict[str, pygame.font.Font]:
    """Tworzy i zwraca zestaw czcionek uzywanych w grze."""
    return {
        "title": pygame.font.SysFont("arial", 54, bold=True),
        "header": pygame.font.SysFont("arial", 32, bold=True),
        "menu": pygame.font.SysFont("arial", 28, bold=True),
        "normal": pygame.font.SysFont("arial", 24),
        "small": pygame.font.SysFont("arial", 20),
    }


# funkcja
def format_seconds(seconds: float) -> str:
    """Formatuje czas w sekundach do zapisu MM:SS.ss."""
    minutes = int(seconds // 60)
    remaining_seconds = seconds % 60
    return f"{minutes:02d}:{remaining_seconds:05.2f}"


# To sprawilo mi problem jezykowy, wiec ten fragment wzialem od ChatGPT.
# funkcja
def format_strokes(strokes: int) -> str:
    """Zwraca odmieniona forme liczby rzutow."""
    last_two_digits = strokes % 100
    last_digit = strokes % 10

    if 10 < last_two_digits < 20:
        suffix = "rzutow"
    elif last_digit == 1:
        suffix = "rzut"
    elif last_digit in {2, 3, 4}:
        suffix = "rzuty"
    else:
        suffix = "rzutow"
    return f"{strokes} {suffix}"


# funkcja
def draw_centered_text(
    surface: pygame.Surface,
    font: pygame.font.Font,
    text: str,
    color: tuple[int, int, int],
    center: tuple[int, int],
) -> None:
    """Rysuje napis wycentrowany w podanym punkcie."""
    text_surface = font.render(text, True, color)
    surface.blit(text_surface, text_surface.get_rect(center=center))


# funkcja
def draw_button(
    surface: pygame.Surface,
    button: Button,
    mouse_pos: tuple[int, int],
    font: pygame.font.Font,
) -> None:
    """Rysuje przycisk i zmienia kolor, gdy kursor jest nad nim."""
    button_color = BUTTON_HOVER_COLOR if button.rect.collidepoint(mouse_pos) else BUTTON_COLOR
    pygame.draw.rect(surface, button_color, button.rect, border_radius=12)
    pygame.draw.rect(surface, (25, 25, 25), button.rect, 2, border_radius=12)
    draw_centered_text(surface, font, button.label, BUTTON_TEXT_COLOR, button.rect.center)


# funkcja
def draw_buttons(
    surface: pygame.Surface,
    buttons: list[Button],
    mouse_pos: tuple[int, int],
    font: pygame.font.Font,
) -> None:
    """Rysuje liste przyciskow."""
    # petla
    for button in buttons:
        draw_button(surface, button, mouse_pos, font)


# funkcja
def get_clicked_action(buttons: list[Button], mouse_pos: tuple[int, int]) -> str | None:
    """Zwraca akcje kliknietego przycisku lub None, gdy brak trafienia."""
    # petla
    for button in buttons:
        if button.rect.collidepoint(mouse_pos):
            return button.action
    return None


# To odpowiada za rozmieszczenie przyciskow na ekranach.
# funkcja
def build_menu_buttons() -> list[Button]:
    """Buduje zestaw przyciskow widocznych w menu glownym."""
    # Jeden wspolny rozmiar i odstep daje spojny wyglad menu.
    width = 260
    height = 56
    x_pos = (WINDOW_WIDTH - width) // 2
    start_y = 260
    gap = 18
    labels_and_actions = [
        ("Start gry", "start"),
        ("Wyniki", "scores"),
        ("Wyjscie", "quit"),
    ]

    return [
        Button(
            label=label,
            action=action,
            rect=pygame.Rect(x_pos, start_y + index * (height + gap), width, height),
        )
        for index, (label, action) in enumerate(labels_and_actions)
    ]


# funkcja
def build_scores_buttons() -> list[Button]:
    """Buduje przyciski widoczne na ekranie z lista wynikow."""
    rect = pygame.Rect((WINDOW_WIDTH - 220) // 2, WINDOW_HEIGHT - 95, 220, 52)
    return [Button(label="Powrot", action="back", rect=rect)]


# funkcja
def build_final_buttons() -> list[Button]:
    """Buduje przyciski dla ekranu koncowego podsumowania."""
    menu_rect = pygame.Rect(WINDOW_WIDTH // 2 - 250, 500, 220, 54)
    quit_rect = pygame.Rect(WINDOW_WIDTH // 2 + 30, 500, 220, 54)
    return [
        Button(label="Menu", action="menu", rect=menu_rect),
        Button(label="Wyjscie", action="quit", rect=quit_rect),
    ]


# To jest glowny ekran gry.
# funkcja
def draw_playing_screen(
    surface: pygame.Surface,
    fonts: dict[str, pygame.font.Font],
    level: LevelDefinition,
    obstacles: list[pygame.Rect],
    ball: BallState,
    session: SessionState,
    elapsed_time: float,
    aiming_mouse_pos: tuple[int, int] | None,
) -> None:
    """Rysuje plansze poziomu oraz panel informacyjny podczas gry."""
    surface.fill(BACKGROUND_COLOR)

    pygame.draw.rect(surface, PANEL_COLOR, (0, 0, WINDOW_WIDTH, COURSE_TOP - 8))
    pygame.draw.rect(
        surface,
        COURSE_COLOR,
        (COURSE_LEFT, COURSE_TOP, COURSE_RIGHT - COURSE_LEFT, COURSE_BOTTOM - COURSE_TOP),
        border_radius=8,
    )
    pygame.draw.circle(surface, HOLE_RING_COLOR, level.hole_position, HOLE_RADIUS + 2)
    pygame.draw.circle(surface, HOLE_COLOR, level.hole_position, HOLE_RADIUS)

    # petla
    for obstacle in obstacles:
        pygame.draw.rect(surface, OBSTACLE_COLOR, obstacle, border_radius=4)

    if aiming_mouse_pos is not None:
        pygame.draw.line(surface, AIM_LINE_COLOR, ball.position, aiming_mouse_pos, 3)
        pygame.draw.circle(surface, AIM_LINE_COLOR, aiming_mouse_pos, 5)

    pygame.draw.circle(surface, BALL_OUTLINE, ball.position, BALL_RADIUS + 2)
    pygame.draw.circle(surface, BALL_COLOR, ball.position, BALL_RADIUS)

    draw_centered_text(surface, fonts["header"], level.name, TEXT_COLOR, (140, 40))
    draw_centered_text(
        surface,
        fonts["normal"],
        f"Czas: {format_seconds(elapsed_time)}",
        TEXT_COLOR,
        (420, 38),
    )
    draw_centered_text(
        surface,
        fonts["normal"],
        (
            f"Rzuty poziom: {format_strokes(session.level_strokes)}"
            f" | Rzuty lacznie: {format_strokes(session.total_strokes)}"
        ),
        TEXT_COLOR,
        (760, 38),
    )
    draw_centered_text(
        surface,
        fonts["small"],
        "Sterowanie: LPM na pilce, pusc aby strzelic, R - restart, ESC - menu",
        MUTED_TEXT_COLOR,
        (WINDOW_WIDTH // 2, 80),
    )


# funkcja
def draw_menu_screen(
    surface: pygame.Surface,
    fonts: dict[str, pygame.font.Font],
    menu_buttons: list[Button],
    mouse_pos: tuple[int, int],
) -> None:
    """Rysuje menu glowne wraz z przyciskami nawigacji."""
    surface.fill(BACKGROUND_COLOR)
    draw_centered_text(
        surface,
        fonts["title"],
        "Mini Golf - 2 poziomy",
        TEXT_COLOR,
        (WINDOW_WIDTH // 2, 150),
    )
    draw_centered_text(
        surface,
        fonts["small"],
        "Prosta gra w mini-golfa napisana w Python + Pygame",
        MUTED_TEXT_COLOR,
        (WINDOW_WIDTH // 2, 195),
    )
    draw_buttons(surface, menu_buttons, mouse_pos, fonts["menu"])


# Ten ekran wynikow wzialem od ChatGPT i zmienilem pod moje wymagania.
# Nauczylem sie tutaj skladac ranking z danych JSON i czasu poziomow.
# funkcja
def draw_scores_screen(
    surface: pygame.Surface,
    fonts: dict[str, pygame.font.Font],
    scores: list[dict],
    scores_buttons: list[Button],
    mouse_pos: tuple[int, int],
) -> None:
    """Rysuje ekran najlepszych zapisanych przejsc."""
    surface.fill(BACKGROUND_COLOR)
    draw_centered_text(surface, fonts["header"], "Najlepsze wyniki", TEXT_COLOR, (500, 70))

    if not scores:
        draw_centered_text(
            surface,
            fonts["normal"],
            "Brak zapisanych wynikow.",
            MUTED_TEXT_COLOR,
            (WINDOW_WIDTH // 2, 180),
        )
    else:
        start_y = 130
        # petla
        for index, entry in enumerate(scores[:10]):
            level_labels = [
                f"P{level_index}: {format_seconds(float(level_time))}"
                for level_index, level_time in enumerate(entry.get("level_times", []), start=1)
            ]
            row_text = (
                f"{index + 1:>2}. SUMA {format_seconds(float(entry['total_time']))}"
                f" | {' | '.join(level_labels)} | {entry['timestamp']}"
            )
            row_surface = fonts["small"].render(row_text, True, TEXT_COLOR)
            surface.blit(row_surface, (80, start_y + index * 34))

    draw_buttons(surface, scores_buttons, mouse_pos, fonts["menu"])


# Ten ekran koncowy tez wzialem od ChatGPT i dopasowalem do projektu.
# funkcja
def draw_final_screen(
    surface: pygame.Surface,
    fonts: dict[str, pygame.font.Font],
    session: SessionState,
    final_buttons: list[Button],
    mouse_pos: tuple[int, int],
) -> None:
    """Rysuje ekran koncowego podsumowania po zakonczeniu rozgrywki."""
    surface.fill(BACKGROUND_COLOR)
    draw_centered_text(surface, fonts["header"], "Koniec gry", TEXT_COLOR, (WINDOW_WIDTH // 2, 130))

    start_y = 220
    # petla
    for index, level_time in enumerate(session.level_times, start=1):
        draw_centered_text(
            surface,
            fonts["normal"],
            f"Czas poziomu {index}: {format_seconds(level_time)}",
            TEXT_COLOR,
            (WINDOW_WIDTH // 2, start_y + (index - 1) * 40),
        )

    draw_centered_text(
        surface,
        fonts["normal"],
        f"Czas laczny: {format_seconds(session.total_time)}",
        TEXT_COLOR,
        (WINDOW_WIDTH // 2, start_y + len(session.level_times) * 40 + 20),
    )
    draw_centered_text(
        surface,
        fonts["normal"],
        f"Laczna liczba rzutow: {format_strokes(session.total_strokes)}",
        TEXT_COLOR,
        (WINDOW_WIDTH // 2, start_y + len(session.level_times) * 40 + 60),
    )
    draw_centered_text(
        surface,
        fonts["small"],
        "Wynik zostal zapisany do pliku wyniki.json",
        MUTED_TEXT_COLOR,
        (WINDOW_WIDTH // 2, start_y + len(session.level_times) * 40 + 110),
    )
    draw_buttons(surface, final_buttons, mouse_pos, fonts["menu"])

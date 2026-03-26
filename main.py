"""Punkt wejscia gry mini-golf."""

from __future__ import annotations

import sys
import time

import pygame

from config import FPS, WINDOW_HEIGHT, WINDOW_WIDTH
from game_logic import (
    create_new_session,
    create_shot_velocity,
    is_ball_in_hole,
    is_ball_moving,
    is_mouse_near_ball,
    reset_current_level,
    update_ball_physics,
)
from levels import LevelDefinition, build_levels
from models import BallState, SessionState
from score_storage import load_scores, save_score
from ui import (
    build_final_buttons,
    build_menu_buttons,
    build_scores_buttons,
    create_fonts,
    draw_final_screen,
    draw_menu_screen,
    draw_playing_screen,
    draw_scores_screen,
    get_clicked_action,
)

# funkcja
def handle_menu_action(action: str | None) -> str:
    """Mapuje klikniecie w menu na nazwe stanu gry."""
    state_by_action = {
        "start": "playing",
        "scores": "scores",
        "quit": "quit",
    }
    return state_by_action.get(action, "menu")


# funkcja
def start_new_game(
    levels: list[LevelDefinition],
) -> tuple[SessionState, BallState, list[pygame.Rect]]:
    """Tworzy nowa sesje i resetuje pierwszy poziom."""
    session = create_new_session()
    ball, obstacles = reset_current_level(session, levels)
    return session, ball, obstacles


# funkcja
# Nauczylem sie tutaj pilnowania przeplywu stanow w petli gry.
def run_game() -> None:
    """Uruchamia glowna petle gry."""
    pygame.init()
    screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
    pygame.display.set_caption("Mini Golf - 2 Poziomy")
    clock = pygame.time.Clock()

    fonts = create_fonts()
    levels = build_levels()
    menu_buttons = build_menu_buttons()
    scores_buttons = build_scores_buttons()
    final_buttons = build_final_buttons()

    session, ball, obstacles = start_new_game(levels)
    scores: list[dict] = load_scores()
    state = "menu"
    aiming_mouse_pos: tuple[int, int] | None = None
    running = True

    # petla
    # Ten fragment robi typowy przebieg klatki: eventy, logika, rysowanie.
    while running:
        mouse_pos = pygame.mouse.get_pos()

        # petla
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
                continue

            if event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                if state in {"playing", "scores", "final"}:
                    state = "menu"
                    aiming_mouse_pos = None
                continue

            if state == "playing":
                if event.type == pygame.KEYDOWN and event.key == pygame.K_r:
                    ball, obstacles = reset_current_level(session, levels)
                    aiming_mouse_pos = None
                    continue

                if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                    if not is_ball_moving(ball) and is_mouse_near_ball(ball, event.pos):
                        aiming_mouse_pos = event.pos
                    continue

                if event.type == pygame.MOUSEMOTION and aiming_mouse_pos is not None:
                    aiming_mouse_pos = event.pos
                    continue

                if (
                    event.type == pygame.MOUSEBUTTONUP
                    and event.button == 1
                    and aiming_mouse_pos is not None
                ):
                    shot_velocity = create_shot_velocity(ball.position, event.pos)
                    if shot_velocity.length_squared() > 0:
                        ball.velocity = shot_velocity
                        session.level_strokes += 1
                        session.total_strokes += 1
                    aiming_mouse_pos = None
                    continue

            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                if state == "menu":
                    action = get_clicked_action(menu_buttons, event.pos)
                    next_state = handle_menu_action(action)
                    if next_state == "quit":
                        running = False
                        continue
                    if next_state == "playing":
                        session, ball, obstacles = start_new_game(levels)
                        aiming_mouse_pos = None
                    elif next_state == "scores":
                        scores = load_scores()
                    state = next_state
                    continue

                if state == "scores":
                    action = get_clicked_action(scores_buttons, event.pos)
                    if action == "back":
                        state = "menu"
                    continue

                if state == "final":
                    action = get_clicked_action(final_buttons, event.pos)
                    if action == "menu":
                        state = "menu"
                    elif action == "quit":
                        running = False
                    continue

        if state == "playing":
            update_ball_physics(ball, obstacles)
            current_level = levels[session.current_level_index]
            elapsed_time = time.perf_counter() - session.level_start_time

            if is_ball_in_hole(ball, current_level.hole_position):
                ball.velocity.update(0, 0)
                aiming_mouse_pos = None
                session.level_times.append(elapsed_time)

                is_last_level = session.current_level_index == len(levels) - 1
                if is_last_level:
                    session.total_time = sum(session.level_times)
                    save_score(session.level_times, session.total_time)
                    scores = load_scores()
                    state = "final"
                else:
                    session.current_level_index += 1
                    ball, obstacles = reset_current_level(session, levels)

        if state == "menu":
            draw_menu_screen(screen, fonts, menu_buttons, mouse_pos)
        elif state == "scores":
            draw_scores_screen(screen, fonts, scores, scores_buttons, mouse_pos)
        elif state == "playing":
            draw_playing_screen(
                surface=screen,
                fonts=fonts,
                level=levels[session.current_level_index],
                obstacles=obstacles,
                ball=ball,
                session=session,
                elapsed_time=time.perf_counter() - session.level_start_time,
                aiming_mouse_pos=aiming_mouse_pos,
            )
        elif state == "final":
            draw_final_screen(screen, fonts, session, final_buttons, mouse_pos)
        else:
            state = "menu"
            draw_menu_screen(screen, fonts, menu_buttons, mouse_pos)

        pygame.display.flip()
        clock.tick(FPS)

    pygame.quit()
    sys.exit()


# Tu jest zwykly punkt wejscia programu.
# funkcja
def main() -> None:
    """Uruchamia gre jako punkt startowy programu."""
    run_game()


if __name__ == "__main__":
    main()

"""Logika rozgrywki i fizyki pilki."""

from __future__ import annotations

import time

import pygame

from config import (
    BALL_RADIUS,
    BOUNCE_DAMPING,
    COURSE_BOTTOM,
    COURSE_LEFT,
    COURSE_RIGHT,
    COURSE_TOP,
    FRICTION,
    HOLE_RADIUS,
    MAX_SHOT_SPEED,
    MIN_SHOT_DRAG,
    SHOT_POWER_SCALE,
    STOP_SPEED,
)
from levels import LevelDefinition
from models import BallState, SessionState

# rekurencja: brak

# funkcja
def create_level_state(level: LevelDefinition) -> tuple[BallState, list[pygame.Rect]]:
    """Tworzy poczatkowy stan pilki oraz przeszkod dla podanego poziomu."""
    ball = BallState(position=pygame.Vector2(level.ball_start), velocity=pygame.Vector2(0, 0))
    obstacles = [pygame.Rect(spec) for spec in level.obstacle_specs]
    return ball, obstacles


# funkcja
def create_new_session() -> SessionState:
    """Inicjalizuje dane sesji nowej rozgrywki."""
    return SessionState(
        current_level_index=0,
        level_times=[],
        level_strokes=0,
        total_strokes=0,
        level_start_time=time.perf_counter(),
        total_time=0.0,
    )


# funkcja
def reset_current_level(
    session: SessionState,
    levels: list[LevelDefinition],
) -> tuple[BallState, list[pygame.Rect]]:
    """Resetuje aktualny poziom, czas poziomu i licznik rzutow."""
    session.level_strokes = 0
    session.level_start_time = time.perf_counter()
    return create_level_state(levels[session.current_level_index])


# funkcja
def is_ball_moving(ball: BallState) -> bool:
    """Sprawdza, czy pilka ma jeszcze zauwazalna predkosc."""
    return ball.velocity.length_squared() > 0.0


# funkcja
def is_mouse_near_ball(ball: BallState, mouse_pos: tuple[int, int], margin: int = 6) -> bool:
    """Sprawdza, czy kursor znajduje sie dostatecznie blisko pilki."""
    return ball.position.distance_to(pygame.Vector2(mouse_pos)) <= BALL_RADIUS + margin


# To sprawilo mi problem, wiec ten fragment wzialem od ChatGPT
# i pozniej dostroilem parametrami gry.
# funkcja
def create_shot_velocity(
    ball_position: pygame.Vector2,
    mouse_pos: tuple[int, int],
) -> pygame.Vector2:
    """Wylicza predkosc strzalu na podstawie naciagniecia mysza."""
    pull_vector = ball_position - pygame.Vector2(mouse_pos)
    if pull_vector.length() < MIN_SHOT_DRAG:
        return pygame.Vector2(0, 0)

    shot_velocity = pull_vector * SHOT_POWER_SCALE
    if shot_velocity.length() > MAX_SHOT_SPEED:
        shot_velocity.scale_to_length(MAX_SHOT_SPEED)
    return shot_velocity


# To odpowiada za odbicia od granic planszy.
# funkcja
def _resolve_horizontal_bounds(ball: BallState) -> None:
    """Obsluguje odbicia pilki od lewej i prawej granicy planszy."""
    min_x = COURSE_LEFT + BALL_RADIUS
    max_x = COURSE_RIGHT - BALL_RADIUS
    if ball.position.x < min_x:
        ball.position.x = min_x
        ball.velocity.x *= -BOUNCE_DAMPING
    elif ball.position.x > max_x:
        ball.position.x = max_x
        ball.velocity.x *= -BOUNCE_DAMPING


# funkcja
def _resolve_vertical_bounds(ball: BallState) -> None:
    """Obsluguje odbicia pilki od gornej i dolnej granicy planszy."""
    min_y = COURSE_TOP + BALL_RADIUS
    max_y = COURSE_BOTTOM - BALL_RADIUS
    if ball.position.y < min_y:
        ball.position.y = min_y
        ball.velocity.y *= -BOUNCE_DAMPING
    elif ball.position.y > max_y:
        ball.position.y = max_y
        ball.velocity.y *= -BOUNCE_DAMPING


# To byl najtrudniejszy fragment fizyki, wiec wzialem go od ChatGPT.
# Chodzi o kolizje z przeszkodami osobno dla osi X i Y.
# Nauczylem sie tutaj, ze rozdzielenie osi X i Y upraszcza kolizje.
# funkcja
def _resolve_obstacle_collision_axis(
    ball: BallState,
    obstacles: list[pygame.Rect],
    axis: str,
) -> None:
    """Koryguje kolizje pilki z przeszkodami dla osi X lub Y."""
    # Ten fragment robi kolizje osobno po osiach, dzieki temu pilka mniej sie zacina.
    velocity = ball.velocity.x if axis == "x" else ball.velocity.y
    if velocity == 0:
        return

    # petla
    for obstacle in obstacles:
        expanded = obstacle.inflate(BALL_RADIUS * 2, BALL_RADIUS * 2)
        if not expanded.collidepoint(ball.position):
            continue

        if axis == "x":
            ball.position.x = expanded.left if velocity > 0 else expanded.right
            ball.velocity.x *= -BOUNCE_DAMPING
        else:
            ball.position.y = expanded.top if velocity > 0 else expanded.bottom
            ball.velocity.y *= -BOUNCE_DAMPING


# funkcja
def update_ball_physics(ball: BallState, obstacles: list[pygame.Rect]) -> None:
    """Aktualizuje ruch pilki, tarcie i odbicia od przeszkod."""
    if not is_ball_moving(ball):
        return

    ball.position.x += ball.velocity.x
    _resolve_horizontal_bounds(ball)
    _resolve_obstacle_collision_axis(ball, obstacles, axis="x")

    ball.position.y += ball.velocity.y
    _resolve_vertical_bounds(ball)
    _resolve_obstacle_collision_axis(ball, obstacles, axis="y")

    # To odpowiada za wyhamowanie pilki po strzale.
    ball.velocity *= FRICTION
    if ball.velocity.length() < STOP_SPEED:
        ball.velocity.update(0, 0)


# To sprawdzenie dolka wzialem od ChatGPT, a promien dopasowalem testami.
# funkcja
def is_ball_in_hole(ball: BallState, hole_position: tuple[int, int]) -> bool:
    """Sprawdza, czy pilka znajduje sie w dolku."""
    capture_radius = HOLE_RADIUS - BALL_RADIUS // 2
    return ball.position.distance_to(pygame.Vector2(hole_position)) <= capture_radius

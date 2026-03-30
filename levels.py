"""Definicje poziomow mini-golfa."""

from dataclasses import dataclass

# rekurencja: brak
# To jest model danych poziomu.

@dataclass(frozen=True)
class LevelDefinition:
    """Przechowuje pelna konfiguracje pojedynczego poziomu."""

    name: str
    ball_start: tuple[int, int]
    hole_position: tuple[int, int]
    obstacle_specs: tuple[tuple[int, int, int, int], ...]


# Tu sa ustawienia poziomow.
# funkcja
def build_levels() -> list[LevelDefinition]:
    """Zwraca liste dwoch przygotowanych poziomow gry."""
    return [
        LevelDefinition(
            name="Poziom 1",
            ball_start=(120, 430),
            hole_position=(860, 210),
            obstacle_specs=(
                (290, 310, 210, 28),
                (620, 180, 32, 240),
                (430, 500, 230, 28),
            ),
        ),
        LevelDefinition(
            name="Poziom 2",
            ball_start=(120, 610),
            hole_position=(860, 180),
            obstacle_specs=(
                (250, 490, 520, 26),
                (250, 250, 26, 265),
                (744, 250, 26, 265),
                (390, 150, 220, 26),
                (530, 350, 120, 24),
            ),
        ),
        
    ]

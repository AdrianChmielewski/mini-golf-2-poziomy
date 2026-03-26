# Mini Golf - 2 poziomy (Python + Pygame)

Prosta gra mini-golf 2D napisana w Pythonie z uzyciem biblioteki Pygame.

## Najwazniejsze funkcje

- 2 grywalne poziomy z przeszkodami
- menu glowne (`Start gry`, `Wyniki`, `Wyjscie`)
- pomiar czasu przejscia kazdego poziomu
- zapis i odczyt najlepszych wynikow (`wyniki.json`)
- ekran koncowego podsumowania

## Wymagania

- Python 3.12+
- `pygame` (z `requirements.txt`)

## Uruchomienie

1. Instalacja zaleznosci:

```bash
pip install -r requirements.txt
```

2. Start gry:

```bash
python main.py
```

## Sterowanie

- `LPM` na pilce + przeciagniecie myszy + puszczenie: strzal
- `R`: restart aktualnego poziomu
- `ESC`: powrot do menu

## Struktura projektu

- `main.py` - punkt wejscia i petla gry
- `config.py` - stale konfiguracyjne
- `models.py` - modele danych (`dataclass`)
- `game_logic.py` - logika gry i fizyka pilki
- `ui.py` - renderowanie ekranow i obsluga przyciskow
- `levels.py` - definicje poziomow
- `score_storage.py` - zapis/odczyt wynikow

## Zapis wynikow

Wyniki sa zapisywane do pliku `wyniki.json` w katalogu projektu.
Przechowywane sa:

- data i godzina przejscia
- czas kazdego poziomu
- czas laczny

## Informacja o wsparciu AI

Wybrane, trudniejsze fragmenty (glownie fizyka i czesc logiki petli gry)
byly przygotowane z pomoca chatbota (ChatGPT), a nastepnie dostosowane i
zintegrowane z projektem.

## Bibliografia (zrodla internetowe)

1. Tytul: *Pygame Front Page - pygame v2.6.0 documentation*  
   Autor: pygame developers  
   URL: https://www.pygame.org/docs/  
   Data dostepu: 26.03.2026

2. Tytul: *pygame.math - pygame v2.6.0 documentation*  
   Autor: pygame developers  
   URL: https://www.pygame.org/docs/ref/math.html  
   Data dostepu: 26.03.2026

3. Tytul: *pygame.Rect - pygame v2.6.0 documentation*  
   Autor: pygame developers  
   URL: https://www.pygame.org/docs/ref/rect.html  
   Data dostepu: 26.03.2026

4. Tytul: *Rect Collision Response*  
   Autor: pymike (konto uzytkownika pygame.org)  
   URL: https://www.pygame.org/project-Rect%2BCollision%2BResponse-1061-.html  
   Data dostepu: 26.03.2026

5. Tytul: *Collision Detection - CIRCLE/RECTANGLE*  
   Autor: Jeff Thompson  
   URL: https://jeffreythompson.org/collision-detection/circle-rect.php  
   Data dostepu: 26.03.2026

## Biblioteka i framework

1. Biblioteka: `pygame`  
   Wersja w projekcie: `>=2.5.0`  
   Strona oficjalna: https://www.pygame.org/docs/  
   Rola: rendering 2D, obsluga zdarzen i wejscia, narzedzia geometryczne (`Rect`, `Vector2`).

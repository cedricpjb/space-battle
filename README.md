# Space Battle

A two-player arcade shooter for one keyboard, written in Python with Pygame. Each ship has 5 health and up to 3 shots on screen. First to run out of health loses.

![Two ships firing at each other across a green energy saber](docs/screenshot.png)

## Controls

| Player | Move | Fire |
| --- | --- | --- |
| Yellow (left) | `W` `A` `S` `D` | Left `Ctrl` |
| Red (right) | Arrow keys | Right `Ctrl` |

The green saber splits the screen, so each ship stays on its own side while shots pass through. After a win, press any key to play again.

## Run it

You need Python 3 and Pygame.

```bash
git clone https://github.com/cedricpjb/space-battle.git
cd space-battle
pip install pygame
python main.py
```

Your keyboard needs a right `Ctrl` key for the red player to fire.

## How it works

Everything is in [`main.py`](main.py), about 200 lines.

- **Game loop:** capped at 60 frames per second. Each frame reads input, moves the ships and shots, checks for hits, and redraws.
- **Input:** movement reads which keys are held, so both players can move at once. Firing uses key-press events, so holding the key does not spray shots.
- **Collisions:** ships and shots are rectangles, and a hit is an overlap between them.
- **Sprites:** images are loaded, scaled and rotated once at startup.

I built it to practice game loops, input handling and collision detection.

## License

[MIT](LICENSE)

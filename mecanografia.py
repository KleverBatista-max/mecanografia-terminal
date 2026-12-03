"""Práctica de mecanografía en español para terminales con curses."""

import argparse
import curses
from dataclasses import dataclass, field
import locale
import random
from time import monotonic


VERSION = "1.0.0"
WORDS = (
    "agua", "aire", "árbol", "arena", "aves", "azul", "bosque", "brisa",
    "café", "camino", "campo", "cielo", "colina", "cometa", "costa", "cueva",
    "dibujo", "día", "duna", "eco", "estrella", "flor", "fuego", "hoja",
    "isla", "jardín", "lago", "lápiz", "libro", "lluvia", "luna", "mar",
    "mesa", "montaña", "nieve", "noche", "nube", "océano", "ola", "orilla",
    "papel", "piedra", "planeta", "playa", "puente", "rama", "río", "roca",
    "ruta", "selva", "senda", "señal", "sol", "sombra", "tierra", "valle",
    "viento", "vuelo",
)


@dataclass
class Practice:
    target: str
    typed: list[str] = field(default_factory=list, init=False)
    attempts: int = field(default=0, init=False)
    hits: int = field(default=0, init=False)

    @property
    def finished(self):
        return len(self.typed) == len(self.target)

    def type_character(self, character):
        if self.finished or len(character) != 1 or not character.isprintable():
            return
        self.attempts += 1
        self.hits += character == self.target[len(self.typed)]
        self.typed.append(character)

    def backspace(self):
        if self.typed:
            self.typed.pop()

    def score(self, seconds):
        correct = sum(actual == expected for actual, expected in zip(self.typed, self.target))
        ppm = correct * 12 / seconds if seconds > 0 else 0.0
        accuracy = 100 * self.hits / self.attempts if self.attempts else 0.0
        return ppm, accuracy


def draw(screen, practice, seconds):
    screen.erase()
    height, width = screen.getmaxyx()
    line_width = min(72, width - 1)

    def line(row, value):
        if row < height and line_width > 0:
            screen.addstr(row, 0, value[:line_width])

    if height < 6 or line_width < 20:
        line(0, "Amplía la terminal")
        screen.refresh()
        return False

    ppm, accuracy = practice.score(seconds)
    line(0, "Ronda terminada" if practice.finished else f"Mecanografía | {seconds:.1f} s")
    line(1, f"{ppm:.1f} PPM")
    line(2, f"Precisión: {accuracy:.1f}%")
    line(3, "Esc: salir" if practice.finished else "Esc: salir | Retroceso: corregir")

    position = len(practice.typed)
    visible_rows = height - 4
    last_row = (len(practice.target) - 1) // line_width
    current_row = min(position // line_width, last_row)
    first_row = max(0, current_row - visible_rows + 1)
    start = first_row * line_width
    stop = min(len(practice.target), start + visible_rows * line_width)
    for index in range(start, stop):
        expected = practice.target[index]
        attribute = curses.A_NORMAL
        if index < position:
            attribute = curses.A_BOLD if practice.typed[index] == expected else curses.A_REVERSE
        elif index == position:
            attribute = curses.A_UNDERLINE
        screen.addstr(4 + (index - start) // line_width, index % line_width, expected, attribute)

    screen.refresh()
    return True


def play(screen, target):
    practice = Practice(target)
    try:
        curses.curs_set(0)
    except curses.error:
        pass
    screen.timeout(100)
    started = finished = None
    while True:
        now = monotonic() if finished is None else finished
        seconds = 0.0 if started is None else now - started
        ready = draw(screen, practice, seconds)
        try:
            key = screen.get_wch()
        except curses.error:
            continue
        if key == "\x1b":
            return
        if not ready or practice.finished:
            continue
        if key in (curses.KEY_BACKSPACE, "\b", "\x7f"):
            practice.backspace()
        elif isinstance(key, str) and key.isprintable():
            now = monotonic()
            if started is None:
                started = now
            practice.type_character(key)
            if practice.finished:
                finished = now


def main():
    parser = argparse.ArgumentParser(description="Practica mecanografía con palabras en español.")
    parser.add_argument("--version", action="version", version=VERSION)
    parser.parse_args()
    locale.setlocale(locale.LC_ALL, "")
    target = " ".join(random.sample(WORDS, 20))
    curses.wrapper(play, target)


if __name__ == "__main__":
    main()

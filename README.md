# mecanografia-terminal

## Español

Juego de terminal con 20 palabras aleatorias en español y medición de velocidad y precisión. Ejecuta `python3 -B mecanografia.py` y copia el texto, incluidos los espacios y las tildes. El carácter subrayado indica la posición actual. Retroceso corrige y Esc sale. La ronda termina al llenar todas las posiciones, incluso si quedan errores. Corre las pruebas con `python3 -B -m unittest -v`.

En la versión 1.0.0, la velocidad en palabras por minuto (PPM) es `(aciertos presentes / 5) / (segundos / 60)`. Los aciertos presentes son los caracteres correctos en su posición, incluidos los espacios. La precisión es `100 × pulsaciones correctas / pulsaciones imprimibles`. Borrar no elimina pulsaciones del historial. El reloj comienza con la primera pulsación imprimible y se detiene al terminar. Con tiempo cero, la velocidad es cero. Sin pulsaciones, la precisión es cero. Por ejemplo, 25 aciertos presentes en 30 segundos y 25 pulsaciones correctas de 26 dan 10 PPM y 96,2 %.

Requiere Python 3.9 o posterior con `curses` y una terminal UTF-8 de al menos 21 columnas y 6 filas. Las PPM usan una palabra estándar de cinco caracteres. La implementación de referencia está en [Practice.score](mecanografia.py).

Agradecimiento: inspirado en el proyecto [type-cli de jeisonxm](https://github.com/jeisonxm/type-cli), sin copiar su código.

## English

A terminal typing game with 20 random Spanish words and live speed and accuracy. Run `python3 -B mecanografia.py` and copy the text, including spaces and accents. The underline marks the current character. Backspace corrects input and Esc exits. The round ends when every position is filled, even if errors remain. Run the tests with `python3 -B -m unittest -v`.

In version 1.0.0, words per minute (WPM) equals `(correct characters still in place / 5) / (seconds / 60)`. Spaces count. Accuracy is `100 × correct keystrokes / printable keystrokes`. Backspace leaves the keystroke history intact. Timing starts on the first printable keystroke and stops at the end of the round. Speed is zero at zero elapsed time, and accuracy is zero before any attempt. For example, 25 correct characters in place after 30 seconds and 25 correct keystrokes out of 26 yield 10 WPM and 96.2% accuracy.

Requires Python 3.9 or later with `curses` and a UTF-8 terminal at least 21 columns wide and 6 rows high. WPM uses a standard word of five characters. See [Practice.score](mecanografia.py) for the reference implementation.

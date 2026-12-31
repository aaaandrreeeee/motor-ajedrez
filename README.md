# Motor de ajedrez

Proyecto personal para construir un motor de ajedrez desde cero en Python, usando solo la biblioteca estándar y sin dependencias externas (tal vez con python-chess). La meta es entender cómo funciona por dentro un motor como Stockfish, aunque sin llegar a su nivel.

## Estado actual

- [x] Representación del tablero como lista de listas de 8x8 (`'.'` para casillas vacías, letras mayúsculas para blancas y minúsculas para negras).
- [x] Lectura de una cadena FEN del tablero hacia la lista.
- [x] Generación de la parte del tablero de una FEN a partir de la lista.
- [ ] Turno, enroques, captura al paso y contadores dentro de la FEN.
- [ ] Clase `Ajedrez` con el estado de la partida.
- [ ] Generación de movimientos legales.
- [ ] Evaluación de posiciones.
- [ ] Búsqueda (minimax y poda alfa-beta).
- [ ] Interfaz para jugar.

## Estructura

- `base.py`: por ahora contiene la clase `Ajedrez` y las funciones de conversión entre tablero y FEN.

## Convenciones

- El tablero es una lista de 8 filas. La fila `0` corresponde a la fila 8 del tablero real (la de las negras), para que coincida con el orden de la notación FEN.
- Las piezas usan las letras de la notación FEN: `P N B R Q K` para blancas y `p n b r q k` para negras.
- El turno se deduce del contador de medias jugadas: si es par, juegan las blancas.

## Referencias

- [Notación FEN](https://www.chessprogramming.org/Forsyth-Edwards_Notation) en Chess Programming Wiki.
- [Perft](https://www.chessprogramming.org/Perft_Results) para verificar la generación de movimientos.

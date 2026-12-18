# 1195. Quién gana una partida inacabada de tres en raya

[Timus 1195](https://acm.timus.ru/problem.aspx?space=1&num=1195) · dificultad 260 · games

Problema original de Leonid Volkov y Oleg Kats, del Quinto Campeonato por Equipos de Programación para Escolares, 2 de marzo de 2002.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un tablero de tres en raya de 3×3 tiene exactamente tres cruces y tres
círculos y todavía ninguna línea completa; las cruces empezaron, así que
ahora les toca a ellas. Hay que hallar el resultado con juego perfecto de
ambos bandos.

Una línea ganadora contiene tres marcas iguales en una fila, una columna o cualquiera de las dos diagonales.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

Tres líneas de `X`, `O` y `#` para una casilla vacía.

## Salida

`Crosses win`, `Ouths win` o `Draw`.

## Evaluación

El comprobador exige una línea de respuesta y compara sus tokens. Normaliza espacios dentro de la línea; mover palabras a otra línea no es equivalente. Las respuestas permitidas son `Crosses win`, `Ouths win` y `Draw`.

## Ejemplos

### Ejemplo 1

Entrada:

```
XXO
X#O
O##
```

Salida:

```
Ouths win
```

### Ejemplo 2

Entrada:

```
XXO
OOX
###
```

Salida:

```
Draw
```

### Ejemplo 3

Entrada:

```
XXO
XOO
###
```

Salida:

```
Crosses win
```

## Solución

Solo quedan tres casillas vacías, así que todo el árbol de juego tiene a
lo sumo `3·2·1` partidas. Lo resuelve un minimax sencillo: el bando que
juega prueba cada casilla vacía; una jugada que completa una línea gana,
y si no, el resultado es el contrario del mejor resultado del rival desde
ahí; un tablero lleno es tablas. `O(1)`.

Detalles a tener en cuenta:

- siempre juegan las cruces, porque ambos bandos han hecho tres jugadas;
- basta comprobar a quien acaba de jugar porque las marcas del rival no han cambiado.
- la respuesta para los círculos se escribe `Ouths win`.

## Soluciones optimizadas

C++ modifica un tablero fijo y restaura la casilla antes de volver. Java y Rust representan cada lado con una máscara de nueve bits y comprueban las ocho máscaras de victoria. Cada jugada ocupa una casilla libre. Hay como máximo seis órdenes completos de jugadas y no hace falta guardar estados. El tiempo y el espacio son O(1) para este tablero.

Las tres búsquedas compactas dejan de probar jugadas al encontrar una victoria, el mejor resultado posible. Ambas versiones de C++ restauran el tablero. La compacta usa scanf y puts en lugar de flujos. Java lee bytes con un búfer en lugar de Scanner. Rust usa getchar y putchar sin crear una cadena con toda la entrada.

## Notas por lenguaje

C++ usó menos memoria con el mismo tiempo. Java y Rust fueron más rápidos y consumieron menos memoria. Todas las versiones exploran como máximo tres jugadas.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1195_games.cpp](1195_games.cpp) | G++ 13.2 x64 | games | O(1) | AC | 0.015 s | 352 KB | 11283475 |
| [1195_games.go](1195_games.go) | Go 1.14 x64 | games | O(1) | AC | 0.015 s | 1084 KB | 11283476 |
| [1195_games.java](1195_games.java) | Java 1.8 | games | O(1) | AC | 0.109 s | 1544 KB | 11283479 |
| [1195_games.py](1195_games.py) | Python 3.12 x64 | games | O(1) | AC | 0.078 s | 560 KB | 11331067 |
| [1195_games.rs](1195_games.rs) | Rust 1.75 x64 | games | O(1) | AC | 0.046 s | 212 KB | 11283480 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1195_games_optimized.cpp](1195_games_optimized.cpp) | G++ 13.2 x64 | games | O(1) | AC | 0.015 s | 100 KB | 11309257 |
| [1195_games_optimized.java](1195_games_optimized.java) | Java 1.8 | games | O(1) | AC | 0.062 s | 356 KB | 11342559 |
| [1195_games_optimized.rs](1195_games_optimized.rs) | Rust 1.75 x64 | games | O(E!) search; O(E) stack | AC | 0.015 s | 64 KB | 11342505 |

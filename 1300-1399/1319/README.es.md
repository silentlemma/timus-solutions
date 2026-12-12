# 1319. Numerar celdas por diagonales

[Timus 1319](https://acm.timus.ru/problem.aspx?space=1&num=1319) · dificultad 39 · implementation, math

Problema original de Stanislav Vasiliev, del Octavo Campeonato Estudiantil por Equipos de Programación de los Urales, Ekaterimburgo, 11–16 de marzo de 2004.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

El casillero de correo de un hotel es un bloque de N × N celdas
(1 ≤ N ≤ 100), numeradas por diagonales: el número 1 está en la esquina
superior derecha, cada diagonal va de arriba abajo, y las diagonales se
suceden hacia la esquina inferior izquierda, donde está N². Hay que
imprimir la tabla numerada.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

Un entero N, 1 ≤ N ≤ 100.

## Salida

N líneas de N números separados por espacios.

## Comprobación

Comparación por tokens (`judging: tokens` en `tests/tests.json`): exactamente
N² números por orden de filas; los espacios y saltos no afectan la
comparación. El formato pedido son N filas de N entradas.

## Ejemplos

### Ejemplo 1

Entrada:

```
4
```

Salida:

```
7 4 2 1
11 8 5 3
14 12 9 6
16 15 13 10
```

## Solución

Las celdas de una misma diagonal tienen la misma diferencia
columna − fila. Recorriendo esa diferencia de N − 1 hasta −(N − 1), y
las filas de cada diagonal desde arriba, las celdas salen en el orden
de la numeración. `O(N²)`.

Las cinco implementaciones de recorrido guardan una matriz entera `O(N²)`. Sean I los bytes
de entrada, H su línea, Z la salida completa, L la fila más larga y B
los búferes acotados. C++/Go imprimen en flujo: espacio `O(N²+B)`.
Java retiene todo el StringBuilder y su entrada tiene cota conservadora
I: `O(N²+Z+I+B)`. Python con recorrido une toda la salida y lee una línea:
`O(N²+Z+H+B)`; Rust sencillo guarda entrada/salida completas y textos
temporales de una fila: `O(N²+I+Z+B)`. C++ con fórmula usa `O(B)`;
Rust también, con su escritor de 1024 bytes. Java con fórmula reutiliza
un StringBuilder de fila: `O(L+B)`. Python lee toda la entrada al
convertir N y luego guarda N textos y una fila unida: pico `O(I+N+L+B)`.
Con anchos habituales acotados: recorridos `O(N²)`, fórmula C++/Rust
`O(1)`, Java/Python `O(N)`. Aritmética `O(N²)`, E/S añade `O(I+Z)` tiempo.

Detalles a tener en cuenta:

- la primera diagonal es la celda superior derecha sola, no la diagonal
  principal (prueba 01);
- N = 1 es una sola celda con 1 (prueba 02).

## Soluciones optimizadas

**Fórmula** (C++, Java, Rust). Calcula cada celda a partir de fila r y columna c numeradas desde cero, sin guardar la matriz. Su diagonal tiene `len=N-|c-r|` celdas. Si `c>=r`, las anteriores contienen `len*(len-1)/2` celdas y el desplazamiento es r: el valor es `len*(len-1)/2+r+1`. Si `c<r`, contando hacia atrás desde la última celda resulta `N*N-len*(len+1)/2+c+1`. Las fórmulas reproducen el recorrido didáctico de diagonales. Java y Rust también analizan N byte a byte.

Python con fórmula también calcula cada celda directamente y escribe una fila completa cada vez. Construye las cadenas de la fila actual y su unión, sin guardar toda la matriz. Las cotas detalladas anteriores incluyen esa fila y la conversión de entrada.

Con índices desde cero, un recorrido independiente inicia rayos hacia abajo y a la derecha desde las columnas superiores N−1..0 y luego desde las filas del borde izquierdo 1..N−1. El segundo paso excluye (0,0), ya visitada por el primero. Para todo N de 1 a 100 visita cada celda una vez y asigna 1..N². Ambos puntos de entrada reales de Python se ejecutaron para cada N y sus matrices completas se compararon con este oráculo de rayos. También se comprobaron las doce matrices esperadas guardadas. Todas las implementaciones pasan además las pruebas del manifiesto, incluidos dos casos generados con semillas fijas y referencia C++.

Comparaciones registradas: C++: igual tiempo con menos memoria; Java: menos tiempo y memoria; Rust: igual tiempo con menos memoria. Son observaciones de mediciones emparejadas del juez, no garantía de aceleración portable.

## Notas por lenguaje

- Las cinco implementaciones de recorrido llenan la matriz antes de imprimirla. La alternativa básica Python con fórmula calcula e imprime una fila cada vez y usa espacio auxiliar `Θ(N)` bajo las cotas indicadas.

Las tablas siguen la [política de implementaciones](../../IMPLEMENTATION_POLICY.md). La básica conserva soluciones legibles y algoritmos diferentes útiles; una base que cumple ya cubre su lenguaje. Las filas optimizadas se eligen primero por tiempo registrado y luego por menor memoria a igual tiempo. Los nombres históricos no determinan el papel en la tabla.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1319_implementation.cpp](1319_implementation.cpp) | G++ 13.2 x64 | implementation | O(N^2) | AC | 0.015 s | 244 KB | 11284938 |
| [1319_implementation.go](1319_implementation.go) | Go 1.14 x64 | implementation | O(N^2) | AC | 0.001 s | 1188 KB | 11284939 |
| [1319_implementation.java](1319_implementation.java) | Java 1.8 | implementation | O(N^2) | AC | 0.093 s | 2008 KB | 11284941 |
| [1319_implementation.py](1319_implementation.py) | Python 3.12 x64 | implementation | O(N^2) | AC | 0.046 s | 888 KB | 11284940 |
| [1319_implementation.rs](1319_implementation.rs) | Rust 1.75 x64 | implementation | O(N^2) | AC | 0.001 s | 364 KB | 11284942 |
| [1319_math.py](1319_math.py) | Python 3.12 x64 | math | O(N^2) | AC | 0.078 s | 296 KB | 11303740 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1319_math_optimized.cpp](1319_math_optimized.cpp) | G++ 13.2 x64 | math | O(N^2) | AC | 0.001 s | 124 KB | 11303594 |
| [1319_math_optimized.java](1319_math_optimized.java) | Java 1.8 | math | O(N^2) | AC | 0.062 s | 508 KB | 11303596 |
| [1319_math_optimized.rs](1319_math_optimized.rs) | Rust 1.75 x64 | math | O(N^2) | AC | 0.001 s | 200 KB | 11303597 |

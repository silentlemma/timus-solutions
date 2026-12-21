# 1431. Mínimo de filas simétricas de diplomas

[Timus 1431](https://acm.timus.ru/problem.aspx?space=1&num=1431) · dificultad 362 · greedy

Problema original de Stanislav Vasiliev, del Séptimo Campeonato Personal Abierto de la Universidad Estatal de los Urales, 25 de febrero de 2006.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Hay N tipos de diplomas (N ≤ 18), de 1 a 30 de cada uno. Todos los
diplomas de un tipo cuelgan en una fila. Una fila tiene un tipo, o dos
tipos que se alternan estrictamente, y cada fila debe ser simétrica
respecto al centro de la pared. Hay que hallar el menor número de filas.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

Línea 1: N con 1≤N≤18. Línea 2: exactamente N cantidades enteras de diplomas, cada una en 1..30.

## Salida

El menor número de filas.

## Evaluación

Las pruebas del repositorio comparan todo el texto de salida, ignorando solo el espacio en blanco final. Conserva los espacios significativos, los saltos de línea, las mayúsculas y la puntuación.

## Ejemplos

### Ejemplo 1

Entrada:

```
7
3 4 4 5 9 10 14
```

Salida:

```
4
```

## Solución

Una fila de un solo tipo siempre vale. Dos tipos que se alternan
estrictamente forman ABAB…, y esa fila se lee igual al revés solo si
empieza y acaba con el mismo tipo, A B A … B A, así que las cantidades
difieren exactamente en uno. La respuesta es N menos el mayor número de
pares disjuntos de tipos cuyas cantidades difieren en uno.

Los pares unen valores vecinos de una cadena 1, 2, …, 30. Subiendo por
la cadena, los tipos de cantidad c aún sin pareja solo pueden
emparejarse ya con la cantidad c + 1, así que emparejar en seguida tantos
como se pueda nunca es peor. `O(N + 30)`.

Detalles a tener en cuenta:

- cantidades iguales no pueden compartir fila: una fila alterna de
  longitud par no es simétrica (prueba 06);
- en 1, 2, 3, 4 los pares son 1–2 y 3–4, no 2–3 (prueba 07);
- varios tipos pueden tener la misma cantidad (pruebas 08, 12).

## Soluciones optimizadas

Go guarda las frecuencias en bytes porque hay hasta 18 tipos. Solo los tipos restantes de la cantidad anterior pueden emparejarse con los actuales. Basta trasladar su número sin construir un grafo de emparejamiento.

Estas diferencias se observan al comparar los registros de las tablas con las versiones básicas. Un solo intervalo del reloj no demuestra una aceleración reproducible.

- **Go** — mismo tiempo, menos memoria.
- **Java** — menos tiempo, menos memoria.

## Notas por lenguaje

Go optimizado usa búferes fijos para la entrada y la salida decimal. Sus 31 contadores de un byte tienen índices del 0 al 30 y solo queda libre el 0. Las otras versiones reservan 32 posiciones y dejan libres la 0 y la 31. Java optimizado lee los enteros con un búfer de bytes.
## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1431_greedy.cpp](1431_greedy.cpp) | G++ 13.2 x64 | greedy | O(N + 30) | AC | 0.015 s | 128 KB | 11286206 |
| [1431_greedy.go](1431_greedy.go) | Go 1.14 x64 | greedy | O(N + 30) | AC | 0.015 s | 1076 KB | 11286207 |
| [1431_greedy.java](1431_greedy.java) | Java 1.8 | greedy | O(N + 30) | AC | 0.156 s | 1644 KB | 11286209 |
| [1431_greedy.py](1431_greedy.py) | Python 3.12 x64 | greedy | O(N + 30) | AC | 0.078 s | 420 KB | 11286208 |
| [1431_greedy.rs](1431_greedy.rs) | Rust 1.75 x64 | greedy | O(N + 30) | AC | 0.015 s | 220 KB | 11286210 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1431_greedy_optimized.go](1431_greedy_optimized.go) | Go 1.14 x64 | greedy | O(N + 30) | AC | 0.015 s | 348 KB | 11311231 |
| [1431_greedy_optimized.java](1431_greedy_optimized.java) | Java 1.8 | greedy | O(N + 30) | AC | 0.109 s | 440 KB | 11324802 |

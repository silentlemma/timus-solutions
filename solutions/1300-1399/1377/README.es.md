# 1377. Distancia entre celdas en una espiral rectangular

[Timus 1377](https://acm.timus.ru/problem.aspx?space=1&num=1377) · dificultad 295 · simulation

Problema original de Stanislav Vasiliev, del Noveno Campeonato Estudiantil por Equipos de Programación de los Urales, Ekaterimburgo, 19–24 de abril de 2005.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Recorre una cuadrícula `N × M`, `2 ≤ N,M ≤ 100`, desde `(1,1)` hacia
la derecha. Sigue recto si la siguiente celda está dentro y sin visitar;
en otro caso gira en sentido horario. Se dan dos celdas distintas mediante
fila y columna, ambas dentro de la cuadrícula. Halla la diferencia absoluta
entre sus índices de visita. Tiempo: 1 segundo. Memoria: 64 MB.

## Entrada

La primera línea contiene las dimensiones `N M`, la segunda contiene `r₁ c₁` y la tercera contiene `r₂ c₂`. Cada par indica la fila y la columna, ambas numeradas desde uno.

## Salida

La diferencia absoluta de los índices de visita.

## Evaluación

Se separa la salida por espacios en blanco y se compara un único token como texto exacto. Los ceros iniciales adicionales cambian la respuesta.

## Ejemplos

### Ejemplo 1

Entrada:

```
4 6
1 6
3 3
```

Salida:

```
17
```

## Solución

Simula la espiral horaria. Marca un marco exterior como visitado,
numera cada celda al entrar y gira a la derecha si la siguiente ya está
visitada. Cada paso visita una celda nueva y el marco evita salir de la
cuadrícula. La respuesta es la diferencia absoluta de ambos números.
Tiempo y espacio `O(N·M)`. Cualquiera de las dos celdas puede aparecer
primero; los rectángulos estrechos y la franja final usan las mismas reglas.

## Soluciones optimizadas

Para una celda (r,c) con índices desde cero sea d=min(r,c,N−1−r,M−1−c). Tras quitar d capas quedan h=N−2d filas y w=M−2d columnas, precedidas por NM−hw celdas. Se resta d de r y c. Se comprueban en orden los bordes superior, derecho, inferior e izquierdo. Los desplazamientos horarios son c, w−1+r, 2w+h−3−c y 2(h+w−2)−r. Una sola fila o columna usa c o r. Se toma la diferencia absoluta de los índices. Tiempo y espacio O(1).

Estas diferencias se observan al comparar los registros de las tablas con las versiones básicas. Un solo intervalo del reloj no demuestra una aceleración reproducible.

- **C++** — los tiempos empatan al aplicar el mínimo de comparación de 0,015 s al registro histórico de 0,001 s. La versión optimizada usa menos memoria.
- **Go** — menos tiempo, menos memoria.
- **Java** — menos tiempo, menos memoria.
- **Python** — menos tiempo, menos memoria.

## Notas por lenguaje

En Rust la fórmula figura como alternativa básica porque usó menos memoria pero tardó más que la simulación. El tiempo antiguo de la simulación en C++ queda por debajo de un intervalo del reloj y se compara como 0,015 s.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1377_simulation.cpp](1377_simulation.cpp) | G++ 13.2 x64 | simulation | O(N·M) | AC | 0.001 s | 256 KB | 11285700 |
| [1377_simulation.go](1377_simulation.go) | Go 1.14 x64 | simulation | O(N·M) | AC | 0.046 s | 1172 KB | 11285703 |
| [1377_simulation.java](1377_simulation.java) | Java 1.8 | simulation | O(N·M) | AC | 0.109 s | 1640 KB | 11285709 |
| [1377_simulation.py](1377_simulation.py) | Python 3.12 x64 | simulation | O(N·M) | AC | 0.093 s | 924 KB | 11285705 |
| [1377_simulation.rs](1377_simulation.rs) | Rust 1.75 x64 | simulation | O(N·M) | AC | 0.031 s | 272 KB | 11285712 |
| [1377_math.rs](1377_math.rs) | Rust 1.75 x64 | math | O(1) time and space | AC | 0.046 s | 52 KB | 11325548 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1377_math_optimized.cpp](1377_math_optimized.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 108 KB | 11308023 |
| [1377_math_optimized.go](1377_math_optimized.go) | Go 1.14 x64 | math | O(1) | AC | 0.015 s | 1052 KB | 11308026 |
| [1377_math_optimized.java](1377_math_optimized.java) | Java 1.8 | math | O(1) | AC | 0.078 s | 436 KB | 11308028 |
| [1377_math_optimized.py](1377_math_optimized.py) | Python 3.12 x64 | math | O(1) | AC | 0.078 s | 460 KB | 11308022 |

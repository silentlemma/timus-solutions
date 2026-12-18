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

`N M`, después `r₁ c₁` y `r₂ c₂`, con índices desde uno.

## Salida

La diferencia absoluta de los índices de visita.

## Evaluación

Se comparan los enteros como tokens separados por espacios.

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

`1377_math.rs`. Sustituye simulación de espiral por índice cerrado de cada celda consultada. Capa es distancia mínima al borde; rows*columns menos área interior cuenta capas anteriores y offset por lado da índice cero. Trata interior de una fila/columna aparte. Diferencia de índices da noches. O(1) tiempo/espacio frente a O(rows*columns); algoritmo math distinto con nombre propio, conserva simulación sencilla.

Frente a `1377_simulation.rs`: tiempo 0.031 s → 0.046 s; memoria 272 KB → 52 KB.

Para una celda `(r,c)` con índices desde cero, su capa es
`d = min(r,c,N−1−r,M−1−c)`. Quitando las `d` capas exteriores quedan
`h=N−2d` filas y `w=M−2d` columnas; antes se han visitado `N·M−h·w`
celdas. Se resta `d` a las coordenadas. Probando arriba, derecha, abajo e
izquierda, el desplazamiento es `c`, `w−1+r`, `w−1+h−1+w−1−c` o
`2(h+w−2)−r`, respectivamente. Si queda una sola fila o columna, es `c`
o `r`. Cada celda recibe un índice único en orden espiral; la respuesta
es la diferencia absoluta de los dos índices. Tiempo y espacio `O(1)`.

Las notas históricas del 1 de noviembre de 2026 informaban reducciones de memoria de la fórmula del 57.8% en C++, 73.4% en Java y 50.2% en Python, y tiempo Go 0.046 s → 0.015 s (67.4%). En aquel corte C++/Java cumplían su objetivo, Python era tercera en tiempo y primera en memoria bajo la antigua meta de primer puesto, y Go no tenía rivales filtrados. La observación de la antigua nota Rust, 25% menos memoria y un tick sin archivo añadido entonces, no describe la fuente actual. Ahora `1377_math.rs` sí existe con Accepted exacto #11325548, 0.046 s / 52 KB, frente a base 0.031 s / 272 KB. Python actual cumple sin asterisco. Las comparaciones previas de fórmulas con espiral generada aparte, tiras finales y rejillas pequeñas permanecen como comprobaciones históricas.

## Notas por lenguaje

La simulación Java usa Scanner; `1377_math.java` usa StreamTokenizer sobre BufferedReader. La simulación Rust lee una String completa por entrada estándar; `1377_math.rs` arranca en C y usa caracteres del runtime C, sin esa String ni rejilla simulada.

Rigen los [criterios comunes](../../RATING_CRITERIA.md), sin primer puesto separado ni admisión por mejora del 30%. Sólo memoria estrictamente bajo 1024 KB se excluye; exactamente 1024 KB requiere ambas. Se excluyen rivales bajo 0.015 s y sólo nuestro tiempo usa suelo, incluido el Accepted base C++ de 0.001 s. C++ cumple tiempo 1/41. Java math cumple tiempo 2/32; simulación incumple ambas 19/32 y 21/32. Python simulación/math cumplen tiempo 6/26 y 4/26 sin asteriscos. Go tiene un rival exacto con límites 0.031 s / 1168.40 KB: math 0.015 s / 1052 KB cumple ambas, simulación 0.046 s / 1172 KB no. Rust tiene un rival antiguo elegible del mismo lenguaje en fallback: ambos tiempos 2/2 cumplen, sin muestra vacía ni admisión por mejora. Se conservan medidas emparejadas y simulaciones útiles.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1377_simulation.cpp](1377_simulation.cpp) | G++ 13.2 x64 | simulation | O(N·M) | AC | 0.001 s | 256 KB | 11285700 |
| [1377_simulation.go](1377_simulation.go) | Go 1.14 x64 | simulation | O(N·M) | AC | 0.046 s | 1172 KB | 11285703 |
| [1377_simulation.java](1377_simulation.java) | Java 1.8 | simulation | O(N·M) | AC | 0.109 s | 1640 KB | 11285709 |
| [1377_simulation.py](1377_simulation.py) | Python 3.12 x64 | simulation | O(N·M) | AC | 0.093 s | 924 KB | 11285705 |
| [1377_simulation.rs](1377_simulation.rs) | Rust 1.75 x64 | simulation | O(N·M) | AC | 0.031 s | 272 KB | 11285712 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1377_math.cpp](1377_math.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 108 KB | 11308023 |
| [1377_math.go](1377_math.go) | Go 1.14 x64 | math | O(1) | AC | 0.015 s | 1052 KB | 11308026 |
| [1377_math.java](1377_math.java) | Java 1.8 | math | O(1) | AC | 0.078 s | 436 KB | 11308028 |
| [1377_math.py](1377_math.py) | Python 3.12 x64 | math | O(1) | AC | 0.078 s | 460 KB | 11308022 |
| [1377_math.rs](1377_math.rs) | Rust 1.75 x64 | math | O(1) time and space | AC | 0.046 s | 52 KB | 11325548 |

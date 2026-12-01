# 1143. El camino más corto por todos los vértices de un polígono convexo

[Timus 1143](https://acm.timus.ru/problem.aspx?space=1&num=1143) · dificultad 589 · dp

Problema original del concurso de selección del equipo de Vietnam para la IOI.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

`N ≤ 200` campamentos están en los vértices de un polígono convexo,
dados en sentido antihorario con coordenadas reales. Halla la longitud
del camino más corto que empieza en cualquier campamento y visita todos,
impresa con tres cifras decimales.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

Entero N con 1<=N<=200, seguido de N pares x_i,y_i. Cada coordenada
tiene hasta tres cifras decimales. Los vértices de un polígono convexo
se dan en sentido antihorario; se permiten los casos frontera de uno
y dos campamentos. Distancia euclídea:
sqrt((x_i-x_j)^2+(y_i-y_j)^2).

## Salida

La longitud del camino más corto, con tres decimales.

## Evaluación

Las pruebas usan `tests/checker.py` específico: un número finito con
exactamente tres decimales y diferencia absoluta de hasta0.0011
respecto a referencia. La tolerancia no escala con el resultado;
es regla del repositorio, no afirmación sobre tolerancia remota
no documentada.

## Ejemplos

### Ejemplo 1

Entrada:

```
4
50.0 1.0
5.0 1.0
0.0 0.0
45.0 0.0
```

Salida:

```
50.211
```

## Solución

Un camino más corto nunca se cruza a sí mismo: si dos de sus tramos se
cruzan, invertir la parte entre ellos los sustituye por dos tramos que
juntos son más cortos, por la desigualdad triangular. Con puntos en
posición convexa esto tiene una consecuencia fuerte: en todo momento los
vértices visitados forman un arco del polígono, y el camino está en un
extremo de ese arco. Si no, el camino tendría que saltar por encima del
arco al otro lado, y un tramo posterior cruzaría uno anterior.

Así que el estado es un arco `(i, length)` y el extremo donde está el
camino. Un arco crece un vértice por cualquier lado, desde cualquier
extremo, lo que da cuatro transiciones. Sean `at[i]` y `at_end[i]` los
caminos más cortos por el arco que empieza en el vértice `i`, situados en
su primer o en su último vértice. Se empieza con todos los arcos de
longitud 1 a coste 0, se hacen crecer hasta longitud `N` y se toma el
menor valor. `O(N²)` en tiempo, `O(N)` de memoria por longitud.

La DP por filas usa O(N) celdas flotantes, pero no es todo el espacio
de cada base. Python simple precalcula las N×N distancias: O(N²), más
O(N) puntos/filas. Las cuatro bases nativas calculan distancias cuando
hacen falta, con O(N) espacio algorítmico; texto/tokens retenidos
añaden I bytes (Java/Python/Rust guardan material de entrada). Python
optimizado guarda solo distancias adyacentes y filas, O(N) estado
numérico; todos los arreglos optimizados son lineales. No se guarda
una DP completa para todas las longitudes. Todos usan O(N²) trabajo
aritmético.

Detalles a tener en cuenta:

- dar la vuelta al polígono no siempre es lo mejor: en un polígono largo
  y estrecho el camino va en zigzag entre los dos lados largos;
- `N = 1` da `0.000`;
- los arcos pasan por el final de la lista de vértices, así que los
  índices se toman módulo `N`;
- la respuesta se imprime con exactamente tres decimales.

Las respuestas se compararon con la búsqueda de Held–Karp sobre todos los
subconjuntos, que no usa la convexidad, en 120 polígonos aleatorios de
hasta 11 vértices, entre ellos elipses estrechas y vértices amontonados
en un arco corto.

## Notas por lenguaje

- Todos los lenguajes hacen la misma programación dinámica por arcos con
  dos arrays por longitud.
- Java formatea la respuesta con `Locale.US` para que el separador
  decimal sea un punto.

## Soluciones optimizadas

La aprobación cualitativa anterior de `1143_dp.go` se ha revalidado individualmente frente a `1143_dp_optimized.cpp` con las restricciones y la regla de comprobación actuales. Ambos hashes de fuentes Accepted siguen iguales y candidato y referencia superaron las pruebas actuales del repositorio. El registro privado guarda el vínculo actualizado al enunciado. Esta evidencia corresponde a ese fuente; no asigna un puesto numérico ni aprueba todas las implementaciones distintas.

Go actualiza in situ los dos arreglos de programación dinámica por arcos. Guarda el primer par de valores antes de cada pasada para que la última actualización aún pueda usar los datos del arco anterior. El envío 11317228 usó 948 KB y tardó 0,046 s frente a 1856 KB y 0,031 s en la base.

El envío 11318126 en Python tardó 0.125 s y usó 736 KB. La versión sencilla tardó 0.156 s y usó 2176 KB.

Se precalculan las distancias entre vértices consecutivos para reutilizarlas en todas las longitudes. Los dos arreglos se actualizan en el sitio y se guardan los primeros valores para el último arco, que pasa por el comienzo del polígono.

El envío 11318129 en Java tardó 0.125 s y usó 1560 KB. La versión sencilla tardó 0.156 s y usó 1804 KB.

**Envíos de las versiones sencillas en Timus**

G++ 13.2 x64 №11321852 · Go 1.14 x64 №11322217 · Java 1.8 №11322218 · Python 3.12 x64 №11322219 · Rust 1.75 x64 №11322220.

C++ duplica el ciclo, precalcula las distancias entre vecinos y actualiza en el mismo arreglo los costes de los dos extremos. G++ 13.2 x64, envío 11322408. Tiempo 0,015 → 0,015 s, memoria 228 → 148 KB.

Rust actualiza en el mismo lugar dos filas de costes para intervalos circulares y guarda el valor del extremo antes de cada barrido. Rust 1.75 x64, envío 11323271. Tiempo 0,031 → 0,046 s, memoria 288 → 144 KB.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1143_dp.cpp](1143_dp.cpp) | G++ 13.2 x64 | dp | O(N²) | AC | 0.015 s | 228 KB | 11321852 |
| [1143_dp.go](1143_dp.go) | Go 1.14 x64 | dp | O(N²) | AC | 0.031 s | 1856 KB | 11322217 |
| [1143_dp.java](1143_dp.java) | Java 1.8 | dp | O(N²) | AC | 0.156 s | 1804 KB | 11322218 |
| [1143_dp.py](1143_dp.py) | Python 3.12 x64 | dp | O(N²) | AC | 0.156 s | 2176 KB | 11322219 |
| [1143_dp.rs](1143_dp.rs) | Rust 1.75 x64 | dp | O(N²) | AC | 0.031 s | 288 KB | 11322220 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1143_dp_optimized.go](1143_dp_optimized.go) \* | Go 1.14 x64 | dp | O(N²) | AC | 0.046 s | 948 KB | 11317228 |
| [1143_dp_optimized.py](1143_dp_optimized.py) | Python 3.12 x64 | dp | O(N²) | AC | 0.125 s | 736 KB | 11318126 |
| [1143_dp_optimized.java](1143_dp_optimized.java) | Java 1.8 | dp | O(N²) | AC | 0.125 s | 1560 KB | 11318129 |
| [1143_dp_optimized.cpp](1143_dp_optimized.cpp) | G++ 13.2 x64 | dp | O(N²) | AC | 0.015 s | 148 KB | 11322408 |
| [1143_dp_optimized.rs](1143_dp_optimized.rs) | Rust 1.75 x64 | dp | O(N²) | AC | 0.046 s | 144 KB | 11323271 |

\* El corte de clasificación no contiene envíos comparables en Go de otros autores.

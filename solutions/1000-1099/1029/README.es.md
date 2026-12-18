# 1029. El recorrido más barato hacia arriba en un edificio de oficinas

[Timus 1029](https://acm.timus.ru/problem.aspx?space=1&num=1029) · dificultad 356 · dp, dijkstra

Problema original del III Campeonato Universitario por Equipos de Programación de los Urales, 1999.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un edificio tiene `M` plantas (`1 ≤ M ≤ 100`) con `N` despachos cada una
(`1 ≤ N ≤ 500`); cada despacho cobra una tarifa entera `1 ≤ fee ≤ 10^9`. Un recorrido
empieza en cualquier despacho de la primera planta; cada paso sube una
planta por el mismo número de despacho o va a un despacho vecino de la misma
planta. Encuentra un recorrido que termine en la planta superior y pague el
menor total de las tarifas de los despachos visitados. Cualquier despacho se
alcanza por como mucho `10^9` en total.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

`M` y `N`, y luego `M` líneas de `N` tarifas: la línea `i` es la planta `i`.

## Salida

Los números de despacho en el orden del recorrido. Se acepta cualquier
recorrido de coste mínimo.

## Evaluación

El verificador reconstruye las plantas: repetir un número significa
subir y una diferencia de uno es un paso horizontal. Valida el recorrido
entregado y compara su coste con el de la ruta esperada de confianza.
No resuelve de forma independiente la optimización; la respuesta esperada
aporta el coste mínimo.

## Ejemplos

### Ejemplo 1

Entrada:

```
3 3
5 1 9
9 1 1
1 9 1
```

Salida:

```
2 2 3 3
```

### Ejemplo 2

Entrada:

```
1 1
7
```

Salida:

```
1
```

## Solución

**Programación dinámica por plantas.** Sea `best[i][j]` el recorrido más
barato que termina en el despacho `j` de la planta `i`. En una planta, el
camino más barato a un despacho viene de abajo, del vecino izquierdo o del
derecho, y en una misma planta un recorrido óptimo nunca da la vuelta,
porque las tarifas son positivas. Así que cada planta lleva tres pasadas:

1. desde abajo: `best[i][j] = fee[i][j] + best[i - 1][j]` (en la primera
   planta solo `fee[0][j]`);
2. de izquierda a derecha:
   `best[i][j] = min(best[i][j], best[i][j - 1] + fee[i][j])`;
3. de derecha a izquierda:
   `best[i][j] = min(best[i][j], best[i][j + 1] + fee[i][j])`.

Se recuerda para cada despacho cuál de las tres dio su valor; desde el
despacho más barato de la planta superior se siguen esas elecciones hacia
atrás hasta la primera planta y se imprimen los despachos al revés.
`O(M·N)`.

**Camino mínimo.** Los despachos con los movimientos arriba, izquierda y
derecha forman un grafo con pesos positivos en los vértices: Dijkstra desde
todos los despachos de la primera planta a la vez da la misma respuesta en
`O(M·N log(M·N))`.

Todas las implementaciones guardan `O(M·N)` estados de predecesores o
ruta; Dijkstra añade `O(M·N)` distancias y entradas del montículo, pues
la cuadrícula tiene `O(M·N)` aristas. La DP optimizada guarda filas de
`O(N)` costes/tarifas, `O(M·N)` direcciones de un byte y una ruta de
hasta `M·N` despachos. Leer toda la entrada añade `O(I)` bytes/tokens,
siendo `I` su longitud. C++ optimizado usa búferes fijos; Rust optimizado
reutiliza una línea de longitud `B`, que añade `O(B)` espacio.

Detalles a tener en cuenta:

- un recorrido óptimo nunca avanza por la primera planta: puede empezar en
  cualquiera de sus despachos y cada paso cuesta una tarifa positiva, así
  que las pasadas horizontales no cambian nada en esa planta;
- la salida enumera todos los despachos visitados, incluidos los pasos por
  la planta;
- la garantía de `10^9` limita el coste mínimo hasta cada despacho, no
  toda suma candidata temporal; los programas usan aritmética más amplia.

## Soluciones optimizadas

La revisión C++ conserva la DP por plantas y las direcciones predecesoras de un byte. Búferes fijos de 16 KB leen los costes e imprimen la ruta reconstruida; no cambian el barrido vertical, los dos horizontales ni el tiempo O(M·N).

Accepted del fuente exacto (G++ 13.2 x64, #11326645: 0.015 s / 164 KB); base didáctica `1029_dp.cpp`: 0.046 s / 1160 KB. La medición optimizada anterior era 0.046 s / 240 KB. En la comparación guardada del 20 de noviembre de 2026, el puesto de tiempo es 1/101 y de memoria 1/101; por debajo de 1 MiB la regla evalúa solo el puesto de tiempo.

Las versiones en C++ y Rust hacen las mismas tres pasadas por planta. La fila de costes se actualiza en el sitio y las tarifas de la planta actual se reutilizan en ambas pasadas horizontales. Cada oficina guarda en un byte la dirección de su predecesora. Desde la oficina más barata de la última planta se siguen las direcciones hacia atrás y se imprimen los números en orden inverso. El tiempo sigue siendo O(M·N).

Las bases aceptadas [1029_dp.go](1029_dp.go), [1029_dp.java](1029_dp.java),
[1029_dp.py](1029_dp.py) también cubren el conjunto rápido sin copias
idénticas. Según los [criterios compartidos](../../RATING_CRITERIA.md),
la auditoría actual en caché confirma Java y Python por puestos de tiempo
y memoria. Go cumple por comparación de referencia de muestra pequeña
del compilador exacto en ambas métricas, no por estar entre los diez
primeros de una muestra de tres rivales. Estas filas válidas no llevan
asterisco.

## Notas por lenguaje

Estas notas describen las implementaciones sencillas.

- **C++**, **Go**, **Python**, **Java**, **Rust**: la programación dinámica.
- **C++** tiene además Dijkstra sobre la cuadrícula.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1029_dijkstra.cpp](1029_dijkstra.cpp) | G++ 13.2 x64 | dijkstra | O(M·N log(M·N)) | AC | 0.046 s | 1156 KB | 11278329 |
| [1029_dp.cpp](1029_dp.cpp) | G++ 13.2 x64 | dp | O(M·N) | AC | 0.046 s | 1160 KB | 11278328 |
| [1029_dp.go](1029_dp.go) | Go 1.14 x64 | dp | O(M·N) | AC | 0.046 s | 4596 KB | 11278330 |
| [1029_dp.java](1029_dp.java) | Java 1.8 | dp | O(M·N) | AC | 0.125 s | 3564 KB | 11278333 |
| [1029_dp.py](1029_dp.py) | Python 3.12 x64 | dp | O(M·N) | AC | 0.140 s | 6036 KB | 11278331 |
| [1029_dp.rs](1029_dp.rs) | Rust 1.75 x64 | dp | O(M·N) | AC | 0.046 s | 2628 KB | 11278336 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1029_dp_optimized.cpp](1029_dp_optimized.cpp) | G++ 13.2 x64 | dp | O(M·N) | AC | 0.015 s | 164 KB | 11326645 |
| [1029_dp_optimized.rs](1029_dp_optimized.rs) | Rust 1.75 x64 | dp | O(M·N) | AC | 0.046 s | 372 KB | 11310382 |

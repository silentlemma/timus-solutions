# 1039. Una lista de invitados sin jefes directos

[Timus 1039](https://acm.timus.ru/problem.aspx?space=1&num=1039) · dificultad 387 · dp, trees

Problema original de Marat Bakirov, del V Campeonato por Equipos de Programación de la Universidad Estatal de los Urales, octubre de 2000.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

`N` empleados (`1 ≤ N ≤ 6000`) forman un árbol: todos salvo la raíz tienen
un jefe directo. Cada empleado tiene una valoración entera de −128 a 127. Elige un
conjunto de empleados en el que nadie esté invitado junto con su jefe
directo, con la mayor valoración total. El conjunto puede estar vacío.

Límite de tiempo: 0,5 segundos. Límite de memoria: 8 MB.

## Entrada

`N`, luego `N` líneas con las valoraciones de los empleados `1..N`, luego
líneas `L K` que indican que `K` es el jefe directo de `L`, terminadas con
la línea `0 0`.

## Salida

La mayor valoración total.

## Evaluación

La salida se compara token a token; los espacios en blanco extra no importan.

## Ejemplos

### Ejemplo 1

Entrada:

```
6
2
2
2
2
2
2
1 3
2 3
3 6
4 6
5 4
0 0
```

Salida:

```
8
```

### Ejemplo 2

Entrada:

```
4
3
-5
4
2
1 2
3 2
2 4
0 0
```

Salida:

```
9
```

## Solución

La DP clásica sobre un árbol. Para cada empleado `v` se calculan dos
valores sobre el subárbol de `v`:

En ambas sumas, `c` recorre solo los hijos directos de `v`, no todos sus descendientes.

- `take[v]`: el mejor total si `v` está invitado: `rating[v]` más
  `skip[c]` para cada subordinado `c`;
- `skip[v]`: el mejor total si `v` no está invitado: la suma de
  `max(take[c], skip[c])` sobre los subordinados.

La respuesta es `max(take[root], skip[root])`. Una valoración negativa
nunca se impone a la suma: `skip` siempre permite dejar fuera al empleado,
así que con todas las valoraciones negativas la respuesta es `0`.

El árbol puede ser una cadena de 6000 niveles, así que las soluciones no
usan recursión: un orden en anchura desde la raíz pone a cada jefe antes
que a sus subordinados, y recorrerlo al revés termina cada subárbol antes
que su raíz, sumando los dos valores en el jefe. `O(N)`.

Los padres/hijos, el orden de recorrido o cola de hojas y dos puntuaciones
por empleado requieren `O(N)` espacio auxiliar. Las versiones que guardan
toda la entrada añaden `O(I)`, siendo `I` su longitud en bytes. La cola
desde las hojas no hace constante el estado total por empleados.

Detalles a tener en cuenta:

- la profundidad llega a 6000: un DFS recursivo puede desbordar la pila;
- valoraciones negativas: se puede no invitar a nadie (total 0);
- la raíz no se da explícitamente: es el empleado sin jefe.

## Soluciones optimizadas

Go optimizado evalúa la misma DP desde las hojas. Cada empleado guarda su padre, el número de hijos pendientes y dos puntuaciones. El padre entra en la cola cuando aporta el último hijo. Los identificadores, contadores y elementos de cola caben en 16 bits dentro del límite dado. Evita listas de hijos separadas y conserva O(N) tiempo y espacio algorítmico. Los demás lenguajes reutilizan sus bases legibles que ya cumplen los criterios, sin copias.

## Notas por lenguaje

Estas notas describen las implementaciones sencillas.

- **C++**, **Go**, **Java**, **Rust**: los hijos se guardan como listas
  enlazadas en dos arreglos (`first`, `next`), lo que encaja con el límite
  de 8 MB.
- **Python**: listas de hijos; la lista del orden crece mientras se
  recorre, lo que da el orden en anchura.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1039_dp.cpp](1039_dp.cpp) | G++ 13.2 x64 | dp | O(N) | AC | 0.015 s | 296 KB | 11278499 |
| [1039_dp.go](1039_dp.go) | Go 1.14 x64 | dp | O(N) | AC | 0.031 s | 1588 KB | 11278507 |
| [1039_dp.java](1039_dp.java) | Java 1.8 | dp | O(N) | AC | 0.093 s | 656 KB | 11278510 |
| [1039_dp.py](1039_dp.py) | Python 3.12 x64 | dp | O(N) | AC | 0.093 s | 3120 KB | 11278509 |
| [1039_dp.rs](1039_dp.rs) | Rust 1.75 x64 | dp | O(N) | AC | 0.015 s | 528 KB | 11278514 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1039_dp_optimized.go](1039_dp_optimized.go) | Go 1.14 x64 | dp | O(N) | AC | 0.031 s | 1060 KB | 11311108 |

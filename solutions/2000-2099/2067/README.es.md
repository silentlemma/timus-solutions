# 2067. Parejas a las que no se suma un tercero

[Timus 2067](https://acm.timus.ru/problem.aspx?space=1&num=2067) · dificultad 326 · geometry

Problema original de Alexey Danilyuk, preparado por Alexey Danilyuk y Alexander Borzunov, del Concurso Regional por Equipos de Programación de los Urales 2015.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Se dan n puntos distintos (sᵢ, rᵢ). Para dos puntos v, u sea p(v, u) la
distancia entre ellos, y para tres puntos sea p(v, u, w) la mitad de la
suma de las tres distancias entre pares. Dos puntos distintos v, u
forman una pareja óptima si p(v, u) ≥ p(v, u, w) para todo punto w.
Hallar todas las parejas óptimas. Los límites son 2 segundos y 64 MB.

## Entrada

El número de puntos n, 2 ≤ n ≤ 2·10⁵, y después n líneas con los
enteros sᵢ y rᵢ, −10⁸ ≤ sᵢ, rᵢ ≤ 10⁸. No hay puntos repetidos.

## Salida

El número de parejas óptimas y después las parejas, una por línea, con
los números de sus puntos en el orden de entrada. Las parejas y los dos
números de cada pareja pueden ir en cualquier orden. El enunciado original garantiza como máximo 10⁵ parejas. La prueba geométrica siguiente da una cota más fuerte: cero o una para puntos distintos.

## Evaluación

Un comprobador compara el número de parejas y el conjunto de parejas,
con los dos números de cada una en cualquier orden.

## Ejemplos

### Ejemplo 1

Entrada:

```
4
1 5
-3 -3
3 9
0 3
```

Salida:

```
1
3 2
```

### Ejemplo 2

Entrada:

```
4
0 0
2 2
5 5
6 7
```

Salida:

```
0
```

## Solución

Multiplicando la condición por 2: p(v, u) ≥ p(v, u, w) significa
p(v, u) ≥ p(v, w) + p(w, u). La desigualdad triangular dice lo
contrario, así que debe darse la igualdad, y eso ocurre exactamente
cuando w está en el segmento vu (para w = v o w = u se cumple sola).
Por tanto v y u son una pareja óptima exactamente cuando todos los
puntos están en el segmento entre ellos.

Si los puntos no están todos en una recta, no hay parejas óptimas. Si lo
están, los únicos candidatos son los dos extremos de la recta, y sirven:
todos los demás puntos quedan entre ellos. Dos puntos siempre están
alineados, así que n = 2 da la única pareja 1 2.

La alineación se comprueba de forma exacta con el producto vectorial
(p₂ − p₁) × (pᵢ − p₁) = 0, cuyos términos llegan a 4·10¹⁶ y caben en
enteros de 64 bits. Los extremos son el menor y el mayor punto en el
orden por s y luego por r. Todo cuesta O(n), salvo la ordenación en Python: O(n log n).

En los ejemplos propios, los cuatro primeros puntos cumplen y=2x+3 y sus extremos son IDs 2 y 3; el orden inverso 3 2 es válido. En la segunda entrada los tres primeros están en y=x, pero(6,7) no: no existe pareja.

## Soluciones optimizadas

C++ y Go fijan la recta con los dos primeros puntos y procesan los demás al leerlos. Un producto cruzado no nulo descarta de inmediato un par óptimo. En caso contrario guardan los índices de x mínimo y máximo, o de y mínimo y máximo si la recta es vertical. El tiempo es O(n) y el espacio adicional es O(1).

Estas diferencias se observan al comparar los registros de las tablas con las versiones básicas. Un solo intervalo del reloj no demuestra una aceleración reproducible.

- **C++** — menos tiempo, menos memoria.
- **Go** — menos tiempo, menos memoria.
- **Python 3.12 x64 → PyPy 3.10 x64** — menos tiempo, menos memoria.
- **Rust** — menos tiempo, menos memoria.

## Notas por lenguaje

Python básico separa toda la entrada y ordena índices. Rust básico guarda la entrada y vectores de coordenadas. Las versiones rápidas comprueban la colinealidad y actualizan los extremos lexicográficos durante la lectura, incluso para rectas verticales. Python procesa bloques de B = 4096 bytes y conserva tokens parciales. Rust usa un iterador perezoso sobre un búfer fijo. Ambas tardan O(n) con espacio constante para tokens acotados. Python vacía la salida antes de terminar de inmediato.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2067_geometry.cpp](2067_geometry.cpp) | G++ 13.2 x64 | geometry | O(n) | AC | 0.296 s | 2864 KB | 11325661 |
| [2067_geometry.go](2067_geometry.go) | Go 1.14 x64 | geometry | O(n) | AC | 0.281 s | 8768 KB | 11294402 |
| [2067_geometry.java](2067_geometry.java) | Java 1.8 | geometry | O(n) | AC | 0.125 s | 3720 KB | 11325646 |
| [2067_geometry.py](2067_geometry.py) | Python 3.12 x64 | geometry | O(n log n) | AC | 0.421 s | 62116 KB | 11325664 |
| [2067_geometry.rs](2067_geometry.rs) | Rust 1.75 x64 | geometry | O(n) | AC | 0.046 s | 10484 KB | 11325667 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2067_geometry_optimized.cpp](2067_geometry_optimized.cpp) | G++ 13.2 x64 | geometry | O(n) | AC | 0.015 s | 96 KB | 11310454 |
| [2067_geometry_optimized.go](2067_geometry_optimized.go) | Go 1.14 x64 | geometry | O(n) | AC | 0.031 s | 900 KB | 11310455 |
| [2067_geometry_optimized.py](2067_geometry_optimized.py) | PyPy 3.10 x64 | geometry | O(n) time; O(B) space | AC | 0.203 s | 6124 KB | 11325495 |
| [2067_parsing_optimized.rs](2067_parsing_optimized.rs) | Rust 1.75 x64 | parsing | O(n) | AC | 0.031 s | 60 KB | 11329221 |

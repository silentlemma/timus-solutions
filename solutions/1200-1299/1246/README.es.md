# 1246. En qué sentido se recorre un polígono

[Timus 1246](https://acm.timus.ru/problem.aspx?space=1&num=1246) · dificultad 333 · geometry

Problema original de Evgeny Kobzev, del Concurso Individual de la Universidad Estatal de los Urales, 1 de marzo de 2003.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Dado el orden cíclico de los vértices de un polígono simple de área no nula, determine su orientación: horaria (`cw`) o antihoraria (`ccw`). Hay `3 ≤ N ≤ 200000` vértices con coordenadas enteras en `[-50000,50000]`; puede ser cóncavo. El último vértice se une al primero.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

Entero N, seguido de N líneas de coordenadas enteras x,y en el orden cíclico dado.

## Salida

`cw` o `ccw`.

## Evaluación

Las pruebas del repositorio comparan exactamente los tokens de salida; los espacios entre tokens no son significativos.

## Ejemplos

### Ejemplo 1

Entrada:

```
3
-3 -2
-1 4
5 -2
```

Salida:

```
cw
```

## Solución

Calcular el doble del área con signo `Σ (x_i·y_{i+1} − x_{i+1}·y_i)`, incluida la arista de cierre. Positivo da `ccw`, negativo `cw`; el área no nula excluye cero. Cada término tiene módulo como máximo 5·10^9; hasta 200000 términos dan cota segura 10^15, dentro de signed 64. Tiempo O(N), o O(I+N) incluyendo I bytes de entrada.

C++/Go sencillos ya leen en flujo y conservan solo primer/punto anterior y acumulador 64: estado geométrico O(1) más búferes acotados. Java sencillo guarda dos arrays long[N], O(N); Python sencillo toda la entrada entera, dos slices de coordenadas y listas rotadas temporales, O(I+N). Rust sencillo retiene cadena de entrada, vector de enteros y vector de puntos, también O(I+N). Las bases tienen costes de espacio distintos; los límites acotan los valores aritméticos.

Detalles a tener en cuenta:

- el giro en un vértice arbitrario de un polígono cóncavo puede dar una orientación errónea (pruebas 04 y 05). El área con signo evita tener que localizar un vértice estrictamente convexo.
- cada término llega a 5·10⁹, más de 32 bits, así que se usan enteros
  de 64 bits o de precisión arbitraria.

## Soluciones optimizadas

C++ optimizado mantiene el mismo estado en flujo que su base: sustituye scanf formateado por parser fread de 16384 bytes, no elimina un array de vértices. Rust optimizado sustituye cadena/enteros/puntos completos por lectura de bytes bloqueada y primer/punto anterior. Ambos usan productos y suma signed 64 y añaden una vez el cierre; estado geométrico y búferes acotados son constantes.

Estas diferencias se observan al comparar los registros de las tablas con las versiones básicas. Un solo intervalo del reloj no demuestra una aceleración reproducible.

- **C++** — menos tiempo, menos memoria.
- **Rust** — menos tiempo, menos memoria.
- **Python 3.12 x64 → PyPy 3.10 x64** — menos tiempo, menos memoria.

## Notas por lenguaje

Python procesa las aristas con enteros exactos y conserva el primer vértice y el anterior para cerrar el polígono. El lector de bloques de 65536 bytes conserva los tokens partidos. Vacía la salida antes de omitir la finalización del intérprete.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1246_geometry.cpp](1246_geometry.cpp) | G++ 13.2 x64 | geometry | O(N) | AC | 0.265 s | 128 KB | 11283934 |
| [1246_geometry.go](1246_geometry.go) | Go 1.14 x64 | geometry | O(N) | AC | 0.062 s | 4120 KB | 11283936 |
| [1246_geometry.java](1246_geometry.java) | Java 1.8 | geometry | O(N) | AC | 0.156 s | 3584 KB | 11283939 |
| [1246_geometry.py](1246_geometry.py) | Python 3.12 x64 | geometry | O(N) | AC | 0.218 s | 41236 KB | 11283937 |
| [1246_geometry.rs](1246_geometry.rs) | Rust 1.75 x64 | geometry | O(N) | AC | 0.062 s | 10468 KB | 11283943 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1246_geometry_optimized.cpp](1246_geometry_optimized.cpp) | G++ 13.2 x64 | geometry | O(n) | AC | 0.015 s | 76 KB | 11310921 |
| [1246_geometry_optimized.rs](1246_geometry_optimized.rs) | Rust 1.75 x64 | geometry | O(n) | AC | 0.031 s | 196 KB | 11310553 |
| [1246_geometry_optimized.py](1246_geometry_optimized.py) | PyPy 3.10 x64 | geometry | O(I+N) | AC | 0.187 s | 10140 KB | 11325066 |

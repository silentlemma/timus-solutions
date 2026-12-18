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

- el polígono no tiene por qué ser convexo, así que el giro en un vértice
  no dice nada; solo decide el área total (pruebas 04 y 05);
- cada término llega a 5·10⁹, más de 32 bits, así que se usan enteros
  de 64 bits o de precisión arbitraria.

## Soluciones optimizadas

C++ optimizado mantiene el mismo estado en flujo que su base: sustituye scanf formateado por parser fread de 16384 bytes, no elimina un array de vértices. Rust optimizado sustituye cadena/enteros/puntos completos por lectura de bytes bloqueada y primer/punto anterior. Ambos usan productos y suma signed 64 y añaden una vez el cierre; estado geométrico y búferes acotados son constantes.

La caché exacta y los [criterios compartidos](../../RATING_CRITERIA.md) admiten las bases Go y Java, no Python sencillo. Go 4120 KB compara ambas métricas ante el segundo de dos rivales exactos; Java 3584 KB pasa ambas clasificaciones ordinarias. Python base 0.218 s / 41236 KB falla memoria exigida y queda docente sin estrella; PyPy en flujo 0.187 s / 10140 KB pasa ambas ante el tercero de siete rivales exactos. C++ sencillo falla tiempo y lo cubre la versión rápida. Ambos Rust pasan al ampliar a todas las versiones del lenguaje: base 10468 KB exige ambas, rápido 196 KB solo tiempo. Se quitan estrellas antiguas de bases Java/Python sin declarar admitida numéricamente la Python fallida.

`1246_geometry_optimized.py`. Conserva la orientación por la fórmula del cordón, sumando cada arista al llegar el siguiente vértice y cerrando del último al primero. Solo retiene primer vértice, anterior y doble área exacta con signo: positiva da ccw, en otro caso cw como la base. El lector de 65536 bytes arrastra tokens partidos y elimina la lista de enteros, secciones de coordenadas y copias rotadas. Para B bytes y N vértices, tiempo O(B+N); espacio de bloques acotados y estado aritmético constante bajo los límites. El programa independiente para el juez vacía stdout antes de os._exit(0), omitiendo la finalización normal del intérprete. Su propio Accepted acredita la mejora de memoria. El cambio de salida por sí solo no mejora la complejidad asintótica y su beneficio de ejecución no se garantiza en otras plataformas. La versión sencilla no cambia.

Frente a `1246_geometry.py`: tiempo 0.218 s → 0.187 s; memoria 41236 KB → 10 140 KB.

## Notas por lenguaje

Los puestos PyPy del 18 de noviembre de 2026, tiempo 2/22 y memoria 7/22, quedan como clasificación histórica agrupada, no fórmula actual de referencia escasa. Ahora se usa top 10/top 15% cuando procede, o referencia prescrita con margen 15%/un tick temporal ante 1–10 rivales exactos. Memoria bajo 1024 KB no se compara. Se excluyen rivales por debajo de 0.015 s; los pares brutos propios se conservan con suelo solo al comparar. No hay primer puesto separado para no-C++ ni excepción de mejora 30%. El fuente Python flush+os._exit sigue distinto y ligado a su Accepted, sin garantía de aceleración por salida.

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
| [1246_geometry_optimized.py](1246_geometry_optimized.py) | PyPy 3.10 x64 | geometry | O(B+N) | AC | 0.187 s | 10140 KB | 11325066 |

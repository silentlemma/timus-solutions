# 1405. La cabra en el huerto 5

[Timus 1405](https://acm.timus.ru/problem.aspx?space=1&num=1405) · dificultad 709 · geometry

Problema original de Vladimir Yakovlev, del Duodécimo Campeonato por Equipos de Programación para Escolares de la Región de Sverdlovsk, 15 de octubre de 2005.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Verificación actual del código fuente.** Las tablas actuales vinculan los archivos revisados con envíos Accepted cuyo código está verificado. Las notas anteriores sobre envíos pendientes o filas históricas describen el estado previo al reenvío; sus afirmaciones de espera de Accepted quedan sustituidas por esta verificación. El tiempo y la memoria de cada fila actual proceden de su único envío indicado. Las versiones sencillas separadas se conservan por claridad y no son objetivos de optimización.

## Tarea

Un huerto tiene 2 ≤ N ≤ 1000 árboles, dados al centímetro. Dos cabras
se atan a dos árboles distintos. Una cabra no debe alcanzar ningún otro
árbol, las dos cabras no deben alcanzarse entre sí, y una cuerda mide
entre 1 y 50 metros. Hay que imprimir la mayor área total que alcanzan
las cabras, con precisión de 1 cm². Se garantiza que hay una forma
válida de atarlas.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

N (2≤N≤1000), seguido de N pares de coordenadas en metros con precisión de centímetros, |x|≤100 e |y|≤100. Se garantiza una atadura factible; los límites del huerto no añaden restricciones a una atadura permitida.

## Salida

La mayor área en m² con cuatro cifras decimales.

## Comprobación

El repositorio usa float:0.0001: compara un token numérico finito con la referencia mediante |real−esperado|≤0.0001·max(1,|esperado|). Esta tolerancia mixta absoluta/relativa de pruebas no es la precisión absoluta del enunciado, 1 cm² = 0.0001 m². Los programas imprimen cuatro decimales; la evidencia de regresión comprueba aparte casos seleccionados de fórmula cerrada con precisión absoluta de redondeo.

## Ejemplos

### Ejemplo 1

Entrada:

```
8
1 1
-2 0
5 3
-2 3
8 3.10
-2 -1
-2 2
8 4.10
```

Salida:

```
36.8060
```

## Solución

En el árbol i la cuerda no puede alcanzar el árbol más cercano, así que
con el tope de 50 metros mide a lo sumo topᵢ = min(50, distancia al
otro árbol más cercano). Para cabras en los árboles i y j a distancia d,
las cuerdas a y b deben cumplir

1 ≤ a ≤ topᵢ, 1 ≤ b ≤ topⱼ, a + b ≤ d,

y el área es π(a² + b²). Es una función convexa sobre un polígono, así
que su máximo está en un vértice: una esquina del rectángulo o un punto
donde la recta a + b = d corta un lado. Se prueban esos siete puntos, se
quedan los que están en la región y se toma el mejor sobre todos los
pares de árboles. `O(N²)`. La solución en Python recorre los árboles por
su top y corta una fila en cuanto top² de ambos árboles juntos no puede
superar al mejor.

Detalles a tener en cuenta:

- los límites de 1 y 50 metros son fáciles de pasar por alto: dos
  árboles a 141 m dan 5000π, no el cuadrado de la distancia (prueba 02);
- un árbol con un vecino a menos de 1 m no puede llevar cabra (pruebas
  03 y 06);
- los casos justos están permitidos: una cuerda de exactamente 1 m, o
  dos cuerdas que suman exactamente la distancia (prueba 05 y prueba
  generada 4);
- en el juez C++ no tiene M_PI, así que π es acos(-1).

La búsqueda de vértices se comparó con una rejilla fina sobre la región
en 3 000 casos aleatorios, y los ejemplos del foro dan las respuestas
esperadas.

## Soluciones optimizadas

Se calculan los límites de las cuerdas con distancias al cuadrado y se ordenan de mayor a menor. Se omiten los pares cuyos límites no pueden mejorar el área. Si se pueden usar ambas longitudes máximas, se toman. En otro caso se prueban los dos extremos en que se tocan.

**Envíos de las versiones optimizadas en Timus**

Go ordena los árboles por coordenada horizontal y usa esa distancia para terminar antes la búsqueda del vecino más cercano.

`1405_geometry_optimized.cpp` (G++ 13.2 x64) №11317478 · `1405_geometry_optimized.go` (Go 1.14 x64) №11322346 · `1405_geometry_optimized.java` (Java 1.8) №11317519 · `1405_geometry_optimized.py` (Python 3.12 x64) №11317508 · `1405_geometry_optimized.rs` (Rust 1.75 x64) №11323258.

Rust ordena los árboles por x para detener antes la búsqueda de vecinos y examina primero los mayores radios posibles. Rust 1.75 x64, envío 11323258. Tiempo 0,031 → 0,015 s, memoria 308 → 76 KB.

**Envíos de las versiones sencillas en Timus**

G++ 13.2 x64 №11322120 · Go 1.14 x64 №11322121 · Java 1.8 №11322122 · Python 3.12 x64 №11322132 · Rust 1.75 x64 №11322133.

## Notas por lenguaje

Todas las implementaciones conservan O(N) coordenadas y límites de radio, no una matriz de distancias O(N²); los analizadores completos guardan además bytes de entrada. El peor tiempo sigue siendo O(N²) pese a ordenación y poda. El objetivo a²+b² es convexo sobre el polígono factible y alcanza un máximo en un vértice; no es una afirmación general sobre el cuadrado de cualquier función convexa.

Python optimizada también ordena por x y explora en ambas direcciones hasta que el cuadrado de la separación horizontal no puede mejorar la cota actual de distancia mínima al cuadrado. Luego recorre límites de radio decrecientes, poda por la suma de cuadrados y prueba los dos extremos si a+b=d es activa. Go y Rust optimizados también podan vecinos por separación horizontal; C++/Java optimizados calculan primero todos los cuadrados de distancias y luego podan por radio. Todos siguen siendo cuadráticos en el peor caso. Rust usa centímetros enteros y arreglos acotados; las versiones flotantes usan distancias al cuadrado y sólo las raíces necesarias.

Los [criterios comunes](../../RATING_CRITERIA.md) ignoran memoria sólo estrictamente bajo 1024 KB; las medidas históricas siguen emparejadas. En la caché cumplen C++ optimizado tiempo 1/33, Java ambas métricas 6/13 y 9/13 y ambas versiones Python los límites de dos rivales exactos 0.87975 s / 1536.40 KB. Las bases se conservan para enseñanza aunque haya una versión rápida separada.

En `1405_geometry.py` sólo se corrige el comentario general de convexidad por la afirmación sobre la cuadrática convexa concreta; el código ejecutable y el algoritmo sencillo no cambian. Accepted #11322132 (0.625 s / 1236 KB) corresponde a los bytes exactos previos. La revisión de comentario espera Accepted propio en el próximo lote grande.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1405_geometry.cpp](1405_geometry.cpp) | G++ 13.2 x64 | geometry | O(N^2) | AC | 0.046 s | 224 KB | 11322120 |
| [1405_geometry.go](1405_geometry.go) | Go 1.14 x64 | geometry | O(N^2) | AC | 0.062 s | 1136 KB | 11322121 |
| [1405_geometry.java](1405_geometry.java) | Java 1.8 | geometry | O(N^2) | AC | 0.14 s | 5548 KB | 11322122 |
| [1405_geometry.py](1405_geometry.py) | Python 3.12 x64 | geometry | O(N^2) | AC | 0.625 s | 1328 KB | 11331091 |
| [1405_geometry.rs](1405_geometry.rs) | Rust 1.75 x64 | geometry | O(N^2) | AC | 0.031 s | 308 KB | 11322133 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1405_geometry_optimized.cpp](1405_geometry_optimized.cpp) | G++ 13.2 x64 | geometry | O(N^2) | AC | 0.015 s | 232 KB | 11317478 |
| [1405_geometry_optimized.go](1405_geometry_optimized.go) | Go 1.14 x64 | geometry | O(N^2) | AC | 0.031 s | 1016 KB | 11322346 |
| [1405_geometry_optimized.rs](1405_geometry_optimized.rs) | Rust 1.75 x64 | geometry | O(N^2) | AC | 0.015 s | 76 KB | 11323258 |
| [1405_geometry_optimized.py](1405_geometry_optimized.py) | Python 3.12 x64 | geometry | O(N^2) | AC | 0.125 s | 1064 KB | 11317508 |
| [1405_geometry_optimized.java](1405_geometry_optimized.java) | Java 1.8 | geometry | O(N^2) | AC | 0.171 s | 3204 KB | 11317519 |

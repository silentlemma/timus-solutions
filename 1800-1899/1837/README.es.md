# 1837. Distancias mediante equipos compartidos

[Timus 1837](https://acm.timus.ru/problem.aspx?space=1&num=1837) · dificultad 60 · bfs

Problema original del folclore, del XV Campeonato Abierto de los Urales de Programación Competitiva, abril de 2011.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Accepted de la revisión actual de comentarios.** `1837_bfs_optimized.py` — #11335671, 0.078 s / 560 KB. Los algoritmos ejecutables no cambian. Cada par de tiempo y memoria procede de un único envío del código exacto; las comparaciones anteriores son históricas.

**Verificación actual del código fuente.** Las tablas actuales vinculan los archivos revisados con envíos Accepted cuyo código está verificado. Las notas anteriores sobre envíos pendientes o filas históricas describen el estado previo al reenvío; sus afirmaciones de espera de Accepted quedan sustituidas por esta verificación. El tiempo y la memoria de cada fila actual proceden de su único envío indicado. Las versiones sencillas separadas se conservan por claridad y no son objetivos de optimización.

## Tarea

El número de Isenbaev vale 0 para el propio Vladislav Isenbaev, 1 para
sus compañeros de equipo, 2 para los compañeros de estos que nunca
jugaron con Isenbaev, y así sucesivamente. Dados los equipos, imprimir
el número de cada concursante, o "undefined" si no hay cadena de equipos
hasta Isenbaev.

Tiempo límite: 0.5 segundos. Memoria límite: 64 MB.

## Entrada

n (1 ≤ n ≤ 100), luego n equipos de tres apellidos (una mayúscula
seguida de minúsculas, como mucho 20 letras). El apellido de Isenbaev
es "Isenbaev".

## Salida

Cada concursante con su número, ordenados por apellido.

## Evaluación

Las pruebas locales comparan exactamente los tokens separados por blancos, en orden. Apellidos, distancias y undefined en minúscula deben coincidir; faltantes, sobrantes o reordenados fallan. Localmente pueden variar los saltos de línea. El formato solicitado sigue siendo apellido y resultado por línea, en orden lexicográfico.

## Ejemplos

### Ejemplo 1

Entrada:

```
4
Isenbaev Alder Birch
Birch Cedar Dogwood
Cedar Elm Fir
Maple Oak Pine
```

Salida:

```
Alder 1
Birch 1
Cedar 2
Dogwood 2
Elm 3
Fir 3
Isenbaev 0
Maple undefined
Oak undefined
Pine undefined
```

## Solución

Se conectan quienes comparten equipo. Una arista es un paso de compañeros: BFS desde Isenbaev calcula distancias mínimas. Se asigna distancia antes de entrar en FIFO; inducción por capas prueba que el primer descubrimiento es mínimo. Los inalcanzables son undefined. Si falta Isenbaev, no se añade un concursante extra al resultado: todos los nombres de entrada quedan undefined. Un mapa ordenado o la ordenación final garantiza orden lexicográfico.

Sean V≤3n y M entradas de adyacencia almacenadas, incluidos duplicados y autoaristas donde existan. Cada equipo aporta hasta nueve en listas sencillas o seis sin autoaristas en las compactas: M=O(n) incluso con equipos repetidos. Los sets deduplican. BFS sobre índices cuesta O(V+M); marcar al encolar impide encolar de nuevo, no evita recorrer entradas duplicadas. En el test 11, cien copias del mismo equipo encolan tres vértices pero las listas compactas recorren 600 entradas, frente a seis con una copia.

Con apellidos de hasta 20 letras, los mapas ordenados cuestan O(n log(n+1)). Las versiones hash/set tienen O(n log(n+1)) esperado, incluida ordenación o consultas al grafo ordenado, y cota conservadora O(n²) con colisiones. Son Go/Java/Python/Rust sencillos y Go/Python compactos; C++ y Java/Rust compactos usan contenedores ordenados. Grafo, mapas, distancias, colas y salida acumulada ocupan O(V+M)=O(n). Python sencillo y ambos Rust retienen además O(I) de entrada. Python compacto lee líneas: búfer de línea máxima O(B), acotado en el formato ordinario de tres apellidos. Leer cuesta O(I); tokens acotados ordinarios dan I=O(n).

En el ejemplo propio Birch tiene distancia 1, Cedar 2, Elm 3; Maple, Oak, Pine forman otra componente. Equipos duplicados o autoaristas inocuas no acortan una distancia correcta. El orden de estos apellidos ASCII coincide en bytes y cadenas.

## Soluciones optimizadas

C++, Java y Rust sustituyen nombres por ID enteros en vecinos y cola; los mapas ordenados de nombres preservan el orden de salida. C++ lee a un búfer de 21 bytes; Java usa BufferedInputStream de 1024 bytes, token de 20 caracteres y listas primitivas head/neighbor/nextEdge. Rust retiene String de entrada y usa BufWriter. Cada arreglo de aristas Java tiene 6n posiciones; la cola tiene exactamente V posiciones para los V apellidos distintos, con V ≤ 3n. Recorre aristas repetidas; cada vértice descubierto se encola una vez.

Go sustituye fmt.Fscan por escáner de palabras de 1024 bytes, usa ID hash, vecinos y distancias enteros, y ordena nombres antes de imprimir. Apellidos de hasta 20 bytes caben en el búfer de token. Python usa apellidos bytes, tokens por línea, sets que deduplican y lista creciente de descubrimientos como cola; el didáctico usa cadenas y deque. Son las mismas distancias.

**Mediciones históricas anteriores al reenvío de comentarios.** Pares elegidos: C++ 0.015 s/552 KB→0.031 s/252 KB; Go 0.031 s/1420 KB→0.031 s/964 KB; Java 0.171 s/4192 KB→0.109 s/656 KB; Rust 0.046 s/468 KB→0.031 s/264 KB; Python 0.093 s/604 KB→0.078 s/648 KB. C++ es menor pero más lento en estos datos; Rust tiene tiempos distintos y Go empata. Uno o dos ticks solos no prueban aceleración reproducible. Se conservan sencillos.

## Notas por lenguaje

Rigen los [criterios comunes](../../RATING_CRITERIA.md): diez primeros O 15% superior, solo tiempo bajo 1024 KB; cuando procede, la referencia prescrita del compilador exacto con margen mínimo de un tick sustituye los puestos. Se excluyen tiempos ajenos menores de 0.015 s antes de elegir muestra; los propios menores se elevan al límite. No hay regla separada de primer puesto ni mejora del 30%.

La muestra C++ guardada tiene 330 rivales actuales elegibles: tiempo didáctico 1/331 y 552 KB pasa. El compacto registrado, tiempo 275/331 y 252 KB, falla diez primeros y 15% (límite 50), por eso conserva asterisco. Su comentario cambió después de Accepted 11303641: la fila es una pareja histórica de mediciones, no prueba Accepted para los bytes nuevos. Hace falta reenvío exacto; el didáctico intacto ya cubre C++.

**Mediciones históricas anteriores al reenvío de comentarios.** Go tiene nueve rivales exactos. Tercera referencia 10192161, 0.031 s/1076 KB: límite temporal 0.046 s y memoria 1237.40 KB cuando cuenta. El didáctico 0.031 s/1420 KB falla memoria; compacto 0.031 s/964 KB solo necesita tiempo y pasa. Java tiene 192 rivales actuales: compacto tiempo 23/193 y 656 KB pasa 15% (límite 29); didáctico 0.171 s/4192 KB se conserva por claridad. Python tiene 105 rivales actuales de la familia: compacto tiempo 5/106 y 648 KB pasa, didáctico 32/106 y 604 KB falla objetivo rápido. Ambos registros Python usan CPython 3.12.

Rust tiene dos rivales exactos Rust 1.75. Segunda referencia prescrita 10676532 de 0.031 s/484 KB da límite max(0.03565,0.046)=0.046 s. Didáctico 0.046 s/468 KB y compacto 0.031 s/264 KB pasan solo por tiempo. Los sencillos conservados no son objetivos marcados de optimización. Se mantienen ID Accepted, compiladores y parejas tiempo/memoria; no se transfieren mediciones antiguas a bytes C++ modificados.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1837_bfs.cpp](1837_bfs.cpp) | G++ 13.2 x64 | bfs | O(n log(n+1)) time; O(n) space | AC | 0.015 s | 552 KB | 11303519 |
| [1837_bfs.go](1837_bfs.go) | Go 1.14 x64 | bfs | Expected O(n log(n+1)) time; O(n) space | AC | 0.031 s | 1420 KB | 11290519 |
| [1837_bfs.java](1837_bfs.java) | Java 1.8 | bfs | Expected O(n log(n+1)) time; O(n) space | AC | 0.171 s | 4192 KB | 11290524 |
| [1837_bfs.py](1837_bfs.py) | Python 3.12 x64 | bfs | Expected O(n log(n+1)) time; O(n+I) space | AC | 0.093 s | 604 KB | 11303521 |
| [1837_bfs.rs](1837_bfs.rs) | Rust 1.75 x64 | bfs | Expected O(n log(n+1)) time; O(n+I) space | AC | 0.046 s | 468 KB | 11290528 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1837_bfs_optimized.cpp](1837_bfs_optimized.cpp) | G++ 13.2 x64 | bfs | O(n log(n+1)) time; O(n) space | AC | 0.015 s | 240 KB | 11333976 |
| [1837_bfs_optimized.go](1837_bfs_optimized.go) | Go 1.14 x64 | bfs | Expected O(n log(n+1)) time; O(n) space | AC | 0.031 s | 964 KB | 11303796 |
| [1837_bfs_optimized.java](1837_bfs_optimized.java) | Java 1.8 | bfs | O(n log(n+1)) time; O(n) space | AC | 0.109 s | 656 KB | 11303642 |
| [1837_bfs_optimized.rs](1837_bfs_optimized.rs) | Rust 1.75 x64 | bfs | O(n log(n+1)) time; O(n+I) space | AC | 0.031 s | 264 KB | 11303643 |
| [1837_bfs_optimized.py](1837_bfs_optimized.py) | Python 3.12 x64 | bfs | Expected O(n log(n+1)) time; O(n) space | AC | 0.078 s | 560 KB | 11335671 |

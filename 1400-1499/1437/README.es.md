# 1437. Gasolinera

[Timus 1437](https://acm.timus.ru/problem.aspx?space=1&num=1437) · dificultad 493 · bfs

Problema original de Alexey Lakhtin, del Séptimo Campeonato Personal Abierto de la Universidad Estatal de los Urales, 25 de febrero de 2006.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Tres bidones caben de 0 a 255 litros cada uno. El surtidor solo puede
llenar un bidón hasta el borde, la gasolina puede pasarse de un bidón a
otro hasta que el primero se vacíe o el segundo se llene, y no se puede
derramar nada. Solo después de todos los trasvases, algunos bidones se
vacían en el depósito. ¿Cuántos volúmenes positivos distintos puede
recibir el depósito?

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

Tres capacidades enteras a, b, c, entre 0 y 255 inclusive, una por línea.

## Salida

El número de volúmenes.

## Evaluación

Las pruebas del repositorio comparan todo el texto de salida, ignorando solo el espacio en blanco final. Conserva los espacios significativos, los saltos de línea, las mayúsculas y la puntuación.

## Ejemplos

### Ejemplo 1

Entrada:

```
0
3
4
```

Salida:

```
6
```

## Solución

Se recorren todos los estados (x, y, z) de los bidones desde todos
vacíos, con tres movimientos de llenar un bidón y seis de verter uno en
otro. Tras cualquier movimiento algún bidón está vacío o lleno, así que
como mucho unos 3·2·256² de los 256³ estados son alcanzables. Cada
estado alcanzado da las sumas de sus subconjuntos no vacíos de bidones
como volúmenes para el depósito; se cuentan los positivos distintos.
Para capacidades a, b, c, sean P=(a+1)(b+1)(c+1), V=a+b+c+1 y S el número
de estados alcanzados. Incluida la inicialización de marcas, el tiempo
medio es `O(P)`, o `O(P + S log V)` en C++ con su conjunto ordenado.

El espacio auxiliar de la búsqueda sencilla es O(P+S+V): marcas, estados en cola y volúmenes distintos. Las versiones que leen toda la entrada retienen además sus I bytes. Es almacenamiento algorítmico, no la memoria medida por el juez.

Detalles a tener en cuenta:

- cero litros no cuentan (pruebas 01, 03);
- un bidón ya lleno no admite más, así que en el ejemplo no se pueden
  obtener 5 litros (prueba 01);
- tres bidones iguales siempre están vacíos o llenos (prueba 05).

## Soluciones optimizadas

`1437_bfs_optimized.java`. Conserva BFS de llenar/verter, codifica ternas en int, visitas en bits de long y cola int[]. Sea S=(a+1)(b+1)(c+1),B=S-product(max(0,capacity-1)). Cada paso deja algún bote vacío/lleno: a lo sumo B estados de frontera en cola, incluido cero con capacidades cero. boolean[] registra sumas de subconjuntos hasta C=a+b+c, sin HashSet. Evita clonar ternas, objetos de volumen y cola de objetos. Inicialización incluida O(S) tiempo, O(S/64+B+C) celdas, mostrando empaquetado. Capacidades<=255 hacen seguro int. Excluye volumen cero; búfer256bytes.

Frente a `1437_bfs.java`: tiempo 0.156 s → 0.109 s; memoria 20420 KB → 4 004 KB.

C++ y Go conservan todos los llenados y trasvases, guardando visitas solo en la superficie de la caja de capacidades. Cada paso deja un recipiente vacío o lleno. Elegir el primero como cara canónica y codificar las otras dos cantidades evita duplicar aristas y esquinas. Con U=256, seis caras U² requieren 49152 bytes de mapa de bits. Cada triple ocupa 24 bits en uint32; la cola tiene como máximo seis U² entradas (1572864 bytes). Un arreglo de 766 marcas sustituye el conjunto de volúmenes. Se comprueban las siete sumas no vacías, excluyendo cero y sin desechar gasolina durante la búsqueda. Para S estados, tiempo O(U²+S) y espacio O(U²), incluida inicialización. Se conservan todas las implementaciones sencillas.

Los cinco fuentes optimizados distintos de la tabla cubren el conjunto rápido. Java, Python y Rust sencillos siguen como versiones didácticas; sus Accepted históricos no cumplen las métricas actuales requeridas. Go sencillo también cumple en la comparación registrada con compilador antiguo, sin duplicarlo.

### Nuevas versiones aceptadas

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

`1437_bfs_optimized.py`. Conserva el BFS de llenados/trasvases y codifica sólo seis caras frontera en un arreglo de bytes. Sea Q=(a+1)(b+1)+(a+1)(c+1)+(b+1)(c+1). El arreglo contiene 2Q elementos; la cara canónica evita visitas duplicadas, por lo que S<=2Q. Incluyendo inicialización, cola de S estados codificados y V marcas de volumen, tiempo y espacio auxiliar son O(Q+S+V). Los términos +1 cubren capacidades cero, incluso tres ceros. Se vacían ambos flujos antes de os._exit(0), cambiando sólo el cierre del proceso, no la búsqueda. Se conserva el fuente sencillo.

Accepted #11328684 (Python 3.12 x64): **0.281 s / 2860 KB**. Comparación archivada: `1437_bfs.py` (Python 3.12 x64) — 0.406 s / 17212 KB (#11286238).

`1437_bfs_optimized.rs`. Se mantienen el algoritmo y los tipos enteros. Los tokens decimales se convierten directamente; los negativos se acumulan con su signo para representar también el mínimo entero con signo. No cambian el almacenamiento de entrada ni la complejidad del algoritmo.

Accepted #11328552 (Rust 1.75 x64): **0.015 s / 3092 KB**. Comparación archivada: `1437_bfs.rs` (Rust 1.75 x64) — 0.062 s / 3104 KB (#11286240).

## Notas por lenguaje

Rigen los [criterios comunes](../../RATING_CRITERIA.md). Se excluyen rivales bajo 0.015 s y sólo nuestro tiempo usa suelo; memoria se ignora sólo estrictamente bajo 1024 KB. Cohortes normales usan los diez primeros o el 15%; con 1–10 rivales del compilador exacto se usa la referencia elegida, margen del 15% y tolerancia de un tick. No hay admisión separada por primer puesto ni mejora del 30%.

La comparación guardada selecciona los cinco fuentes optimizados. C++ cumple tiempo 1/44, ignorando memoria de 332 KB. Go usa la alternativa registrada Go 1.3 por falta de rivales actuales; tiempo/memoria optimizados son 1/2 y 1/2. Java optimizado cumple ambos en 2/17; Java sencillo falla memoria 14/17. CPython optimizado 0.281 s / 2860 KB cumple límites 0.2875 s / 11044.60 KB; sencillo 0.406 s / 17212 KB falla ambos. Rust optimizado 0.015 s / 3092 KB cumple 0.046 s / 3942.20 KB; sencillo 0.062 s falla tiempo. Los límites toman medidas emparejadas de cada rival seleccionado; las métricas de las tablas mantienen evidencia Accepted del fuente exacto.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1437_bfs.cpp](1437_bfs.cpp) | G++ 13.2 x64 | bfs | O(P + S log V) | AC | 0.031 s | 16164 KB | 11286236 |
| [1437_bfs.go](1437_bfs.go) | Go 1.14 x64 | bfs | O(P) | AC | 0.046 s | 10572 KB | 11286237 |
| [1437_bfs.java](1437_bfs.java) | Java 1.8 | bfs | O(P) | AC | 0.156 s | 20420 KB | 11286239 |
| [1437_bfs.py](1437_bfs.py) | Python 3.12 x64 | bfs | O(P) | AC | 0.406 s | 17212 KB | 11286238 |
| [1437_bfs.rs](1437_bfs.rs) | Rust 1.75 x64 | bfs | O(P) | AC | 0.062 s | 3104 KB | 11286240 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1437_bfs_optimized.cpp](1437_bfs_optimized.cpp) | G++ 13.2 x64 | bfs | O(U² + S) | AC | 0.015 s | 332 KB | 11315367 |
| [1437_bfs_optimized.go](1437_bfs_optimized.go) | Go 1.14 x64 | bfs | O(U² + S) | AC | 0.015 s | 1140 KB | 11315371 |
| [1437_bfs_optimized.java](1437_bfs_optimized.java) | Java 1.8 | bfs | O(S) time; O(S/64+B+C) space | AC | 0.109 s | 4004 KB | 11325435 |
| [1437_bfs_optimized.py](1437_bfs_optimized.py) | Python 3.12 x64 | bfs | O(Q+S+V) time and space | AC | 0.281 s | 2860 KB | 11328684 |
| [1437_bfs_optimized.rs](1437_bfs_optimized.rs) | Rust 1.75 x64 | bfs | O(P) | AC | 0.015 s | 3092 KB | 11328552 |

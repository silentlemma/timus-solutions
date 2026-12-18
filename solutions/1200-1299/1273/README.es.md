# 1273. Traviesas

[Timus 1273](https://acm.timus.ru/problem.aspx?space=1&num=1273) · dificultad 464 · dp

Problema original de Magaz Asanov (preparado por Leonid Volkov), del Campeonato de la Universidad Estatal de los Urales, 25 de octubre de 2003.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

K segmentos, 0≤K≤100, unen(0, Y1) con(1, Y2) en raílesx=0 yx=1. Coordenadas enteras−1000..1000, extremos izquierdos distintos y derechos distintos. Quitar mínimo de segmentos para que restantes no crucen.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

Primero K, 0≤K≤100, luego K líneas Y1 Y2 con|Y1|,|Y2|≤1000. Izquierdas distintas, derechas distintas, orden arbitrario.

## Salida

El menor número de traviesas que hay que quitar.

## Evaluación

`tests/tests.json` usa`tokens` exactos: un entero decimal 0..K, mínimo eliminado. Ignora blancos/saltos alrededor; tokens extra u otra escritura fallan. Emitir K−longitud LIS, no número conservado. Subsecuencia conservada puede saltar posiciones tras ordenar, no requiere intervalo continuo.

## Ejemplos

### Ejemplo 1

Entrada:

```
6
4 3
-5 1
8 6
-1 2
-3 4
2 5
```

Salida:

```
2
```

## Solución

Como los extremos nunca coinciden, dos traviesas se cruzan justo cuando
sus extremos izquierdos y derechos van en orden opuesto. Ordenando las
traviesas por el extremo izquierdo, un conjunto sin cruces es uno con
extremos derechos crecientes, y lo más que se puede conservar es la
subsecuencia creciente más larga de los extremos derechos. La respuesta
es K menos su longitud, hallada con la DP cuadrática sobre la última
traviesa conservada. `O(K²)`.

Detalles a tener en cuenta:

- la entrada no está ordenada por ningún extremo (prueba 06);
- K puede ser 0 (prueba 02);
- las coordenadas pueden ser negativas.

Las respuestas se compararon con probar todos los subconjuntos de
traviesas en 119 casos aleatorios de hasta 12 traviesas.

I bytes entrada, B búferes acotados. Bases C++/Go/Java guardan K pares y K longitudesDP:O(K+B) con ordenación auxiliar; Java objetos puede usarO(K) referencias temporales. Python entrada completa dividida/pares/DP/ordenación, Rust String/vectores/ordenación estable:O(I+K). Tiempo cuadrático es DP, lectura añade bytes lineales. Java rápido K ints empaquetados/Kcolas y 256 bytes entrada O(K+B); ambos Python rápidos entrada completa/Kpares/colas O(I+K). C++/Go/Rust rápidos reservan W=100 pares/empaquetados y W colas aun K=0, búferes/pila O(W+B), no arrays que se reduzcan con K.

## Soluciones optimizadas

Tras ordenar izquierdas, sustituir DP cuadrático por colas LIS: tails[i] menor extremo derecho posible de subsecuencia estricta de longitud i+1. Reemplazar primera cola no menor que extremo actual, o extender. Colas menores conservan continuaciones, longitud ocupada óptima. Respuesta K menos longitud, con saltos entre posiciones. Ordenar/buscar O(K log(K+1)), colas conceptualesO(K), capacidad fija real abajo. K=0 devuelve 0.

El envío aceptado en Rust 1.75 x 64 tarda 0.031 s frente a 0.015 s de la base y usa 56 KB frente a 232 KB.

### Nuevas versiones aceptadas

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

`1273_dp_binary_search_optimized.py`. Se busca la posición de cada cola con bisect_left; se mantienen el invariante de subsecuencia estrictamente creciente y el tiempo O(n log n). El programa independiente vacía ambos flujos de salida antes de os._exit(0), evitando la limpieza del intérprete tras escribir la respuesta completa. Cambia el cierre del proceso, no el algoritmo matemático; se conserva la versión sencilla.

Accepted #11328532 (Python 3.12 x 64): **0.078 s / 712 KB**. Comparación archivada: `1273_dp.py` (Python 3.12 x 64) — 0.093 s / 392 KB (#11284283).

## Notas por lenguaje

Las versiones sencillas conservan la DP cuadrática en todos los lenguajes. Go y Java empaquetan las dos coordenadas desplazadas en un entero: cada una está entre 0 y 2000 y cabe en 11 bits. Ordenar esos enteros ordena los extremos izquierdos, y una máscara recupera el derecho. C++ y Rust usan arreglos para K ≤ 100; Python usa bisect_left. Go emplea manejadores estándar y Rust E/S acotada del C runtime con entrada C.

La revisión sencilla de Go tiene Accepted #11331031, 0.031 s / 1120 KB, frente al histórico #11284281 de 0.015 s / 1140 KB. Este intento es más lento y no se marca como ausencia de regresión. La fuente Go optimizada y la referencia C++ no cambiaron y siguen vinculadas a #11314678 y #11314674: Go optimizado conserva 0.015 s / 260 KB para la fuente exacta y la aprobación cualitativa de la posición sin rivales. Se mantiene el DP sencillo como versión didáctica.

Las seis revisiones sólo de comentarios ya tienen Accepted nuevos para las fuentes exactas del lote de 160 archivos, reflejados en las tablas. Se conservan código ejecutable y demás comentarios sustanciales. Las otras cinco fuentes rápidas no cambiaron y conservan sus Accepted exactos.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1273_dp.cpp](1273_dp.cpp) | G++ 13.2 x64 | dp | O(K²) | AC | 0.015 s | 180 KB | 11331151 |
| [1273_dp.go](1273_dp.go) | Go 1.14 x64 | dp | O(K²) | AC | 0.031 s | 1120 KB | 11331031 |
| [1273_dp.java](1273_dp.java) | Java 1.8 | dp | O(K²) | AC | 0.156 s | 2776 KB | 11331054 |
| [1273_dp.py](1273_dp.py) | Python 3.12 x64 | dp | O(K²) | AC | 0.093 s | 484 KB | 11331084 |
| [1273_dp.rs](1273_dp.rs) | Rust 1.75 x64 | dp | O(K²) | AC | 0.031 s | 220 KB | 11331128 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1273_binary_search_sorting.cpp](1273_binary_search_sorting.cpp) | G++ 13.2 x64 | binary_search, sorting | O(K log K) | AC | 0.001 s | 116 KB | 11314674 |
| [1273_binary_search_sorting.go](1273_binary_search_sorting.go) \* | Go 1.14 x64 | binary_search, sorting | O(K log K) | AC | 0.015 s | 260 KB | 11314678 |
| [1273_binary_search_sorting.java](1273_binary_search_sorting.java) | Java 1.8 | binary_search, sorting | O(K log K) | AC | 0.109 s | 392 KB | 11314681 |
| [1273_binary_search_sorting.py](1273_binary_search_sorting.py) | Python 3.12 x64 | binary_search, sorting | O(K log K) | AC | 0.093 s | 384 KB | 11314686 |
| [1273_binary_search_sorting.rs](1273_binary_search_sorting.rs) | Rust 1.75 x64 | binary_search, sorting | O(K log K) | AC | 0.031 s | 56 KB | 11314875 |
| [1273_dp_binary_search_optimized.py](1273_dp_binary_search_optimized.py) | Python 3.12 x64 | dp, binary_search | O(K log K) time; O(K) space | AC | 0.078 s | 716 KB | 11331085 |

\* Marcador Go heredado: referencia numérica desconocida en caché. Revisión cualitativa anterior separada; marcador no demuestra fallo del umbral numérico.

# 1213. El menor número de mamparas para llevar las cucarachas a la esclusa

[Timus 1213](https://acm.timus.ru/problem.aspx?space=1&num=1213) · dificultad 170 · graphs

Problema original de Evgeny Krokhalev, del USU Open Collegiate Programming Contest, octubre de 2002, Junior Session.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un módulo de carga tiene hasta 30 compartimentos unidos por mamparas, y
todos están llenos de cucarachas. Llenar un compartimento de gas y abrir
una de sus mamparas hace que todas sus cucarachas pasen al compartimento
vecino. Todos los compartimentos están conectados con la esclusa. Hay que
hallar el menor número de aperturas de mamparas que reúnen todas las
cucarachas en la esclusa.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

El nombre de la esclusa, luego una mampara por línea como dos nombres de
compartimento unidos por `-`, y luego una línea `#`. Los nombres tienen
hasta 20 letras latinas y cifras, y las mayúsculas importan.

## Salida

El menor número de aperturas.

## Evaluación

Las pruebas del repositorio comparan exactamente los tokens de salida; los espacios entre tokens no son significativos.

## Ejemplos

### Ejemplo 1

Entrada:

```
Dock
Dock-A1
A1-a1
a1-B2
Dock-B2
#
```

Salida:

```
3
```

## Solución

Cada compartimento que no es la esclusa empieza con cucarachas y debe
acabar vacío, y un compartimento solo se vacía cuando se abre una de sus
propias mamparas, así que hace falta al menos una apertura por
compartimento. Con eso basta: se toma un árbol de mamparas que lleve a
la esclusa desde cada compartimento y se vacían los compartimentos desde
el más lejano hacia la esclusa, cada uno por su mampara de camino. La
respuesta es el número de nombres de compartimento distintos menos uno.

Sean P los registros de tabiques, U≤30 los nombres distintos, A≤20 la longitud máxima del nombre, I los bytes de entrada y H la línea más larga. C++ sencillo usa `std::set` ordenado: tiempo `O(I + P A log(U+1))`, nombres `O(U A)` más búferes. Go/Java/Python/Rust usan hashing: tiempo esperado `O(I + P A)`, no un algoritmo común de árbol comparativo `O(P log P)`. Python sencillo retiene todos los tokens separados y Rust todo su String de entrada: espacio `O(I + U A)`. Go/Java leen flujos y guardan nombres `O(U A)` más búferes/tokens actuales. Java/Python optimizados guardan línea/tokens actuales y nombres: `O(U A + H + B)` con búfer B. C++/Rust optimizados buscan nombres linealmente: peor tiempo `O(I + P U A)`. C++ reserva realmente tabla fija de 30×21 bytes y token de 42 bytes; Rust optimizado usa `O(U A + H + B)` espacio. Con U y A acotados el tiempo es lineal en la entrada, pero difieren estructuras y entrada retenida.

Detalles a tener en cuenta:

- `Engine` y `engine` son compartimentos distintos;
- puede que la esclusa no tenga ninguna mampara en la lista, y entonces
  la respuesta es 0;
- la disposición de las mamparas no importa, solo cuántos compartimentos
  hay.

Las respuestas se compararon con una solución escrita aparte en 100
módulos aleatorios.

## Soluciones optimizadas

`1213_graphs_optimized.py` lee tabiques línea a línea en un conjunto hash en vez de retener todos los tokens. Mantiene la prueba U−1. Vacía la salida antes de terminar directamente PyPy; el análisis de tiempo y espacio figura arriba.

Frente a `1213_graphs.py`: tiempo 0.078 s → 0.125 s; memoria 384 KB → 268 KB.

La solución optimizada en C++ lee los tabiques con `scanf` en un búfer
de 42 bytes, suficiente para dos nombres de como mucho 20 caracteres y
el guion, y guarda los nombres distintos en una tabla estática de
30 nombres de 21 bytes, buscados con `strcmp`: hay como mucho
30 compartimentos, así que la búsqueda lineal es barata. Esto sustituye
a `iostream`, `std::string` y los nodos de `std::set`:
{1213_graphs_optimized.cpp}.

La solución optimizada en Java lee los tokens con `BufferedReader` y
`StringTokenizer` en lugar de `Scanner`, cuyas expresiones regulares son
caras de preparar. Busca el guion con `indexOf` y añade directamente los
dos nombres, sin el arreglo temporal ni la lista envoltorio que crean
`split` y `Arrays.asList`: {1213_graphs_optimized.java}.

La solución optimizada en Rust lee la entrada línea a línea en lugar de
leerla entera en una cadena, y guarda los nombres distintos en un vector
pequeño con búsqueda lineal en lugar de un conjunto hash: hay como mucho
30 compartimentos, así que se guardan como mucho 30 nombres, sea cual
sea el número de tabiques: {1213_graphs_optimized.rs}.

### Mejora medida

Son diferencias históricas entre mediciones Accepted emparejadas, no admisión universal por mejora del 30%. Se conservan todas las bases significativas. Reducción negativa indica aumento; un tick aislado no garantiza aceleración.

- `1213_graphs_optimized.cpp`: reducción de tiempo +0.00%; reducción de
  memoria +74.49%; base: `1213_graphs.cpp`.

- `1213_graphs_optimized.java`: reducción de tiempo +28.44%; reducción
  de memoria +72.07%; base: `1213_graphs.java`.

- `1213_graphs_optimized.rs`: reducción de tiempo +50.00%; reducción de
  memoria +50.96%; base: `1213_graphs.rs`.

## Notas por lenguaje

Rigen los [criterios compartidos](../../RATING_CRITERIA.md) y la caché de fuentes exactos. Cumplen ambos C++, Go sencillo, Java optimizado, CPython sencillo y ambos Rust. Java sencillo queda didáctico sin estrella; PyPy distinto de 0.125 s / 268 KB falla tiempo y mantiene marca, mientras CPython sencillo de 0.078 s / 384 KB cubre Python rápido. Bajo 1024 KB solo cuenta tiempo; Go con 1064 KB exige ambas frente a su único rival de compilador exacto. Rust usa el grupo del mismo lenguaje. Ahorrar memoria no admite por sí solo la alternativa PyPy.

Todos cuentan nombres distintos sensibles a mayúsculas, incluida la esclusa, e imprimen U−1. C++ sencillo usa conjunto ordenado; Go/Java/Python/Rust, hashing. C++/Rust optimizados buscan linealmente; Java/Python optimizados mantienen hashing. Ninguno guarda el grafo aunque la prueba use un árbol de expansión.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1213_graphs.cpp](1213_graphs.cpp) | G++ 13.2 x64 | graphs | O(I + P A log(U+1)) time; O(U A) space | AC | 0.015 s | 392 KB | 11283651 |
| [1213_graphs.go](1213_graphs.go) | Go 1.14 x64 | graphs | O(I + P A) expected time; O(U A + B) space | AC | 0.015 s | 1064 KB | 11283652 |
| [1213_graphs.java](1213_graphs.java) | Java 1.8 | graphs | O(I + P A) expected time; O(U A + B) space | AC | 0.109 s | 1876 KB | 11283654 |
| [1213_graphs.py](1213_graphs.py) | Python 3.12 x64 | graphs | O(I + P A) expected time; O(I + U A) space | AC | 0.078 s | 384 KB | 11283653 |
| [1213_graphs.rs](1213_graphs.rs) | Rust 1.75 x64 | graphs | O(I + P A) expected time; O(I + U A) space | AC | 0.062 s | 416 KB | 11283655 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1213_graphs_optimized.cpp](1213_graphs_optimized.cpp) | G++ 13.2 x64 | graphs | O(I + P U A) time; fixed name table | AC | 0.015 s | 100 KB | 11307251 |
| [1213_graphs_optimized.java](1213_graphs_optimized.java) | Java 1.8 | graphs | O(I + P A) expected time; O(U A + H + B) space | AC | 0.078 s | 524 KB | 11307254 |
| [1213_graphs_optimized.rs](1213_graphs_optimized.rs) | Rust 1.75 x64 | graphs | O(I + P U A) time; O(U A + H + B) space | AC | 0.031 s | 204 KB | 11307256 |
| [1213_graphs_optimized.py](1213_graphs_optimized.py) \* | PyPy 3.10 x64 | graphs | O(I + P A) expected time; O(U A + H + B) space | AC | 0.125 s | 268 KB | 11325706 |

\* Accepted; aún no se alcanza la meta de clasificación. Esta versión admite más optimización.

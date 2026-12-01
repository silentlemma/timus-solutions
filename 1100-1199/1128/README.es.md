# 1128. Dividir un grafo de grado tres de modo que cada vértice tenga como mucho un vecino en su lado

[Timus 1128](https://acm.timus.ru/problem.aspx?space=1&num=1128) · dificultad 412 · greedy

Problema original de Dmitry Filimonenkov, del sexto concurso universitario de programación de la Universidad Estatal de los Urales, 21 de octubre de 2001.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Hay `1 ≤ N ≤ 7163` niños; cada niño tiene como mucho tres enemigos, y la
enemistad es mutua. Divide a los niños en dos grupos de modo que cada
niño tenga como mucho un enemigo en su propio grupo. Imprime el grupo
menor (a igual tamaño, el que tiene al niño 1): su tamaño y luego sus
niños. Imprime `NO SOLUTION` si no hay división posible.

Límite de tiempo: 0,5 segundos. Límite de memoria: 64 MB.

## Entrada

`N` y luego `N` líneas: el número de enemigos de un niño y luego sus
números.

## Salida

El tamaño del grupo menor y luego sus niños separados por espacios, o
`NO SOLUTION`.

## Evaluación

Se acepta cualquier división válida. El comprobador verifica el tamaño,
que el grupo listado es el menor (o contiene al niño 1 a igual tamaño), y
que cada niño, listado o no, tiene como mucho un enemigo en su lado.

## Ejemplos

### Ejemplo 1

Entrada:

```
8
3 2 3 7
3 1 3 7
3 1 2 7
1 6
0
2 4 8
3 1 2 3
1 6
```

Salida:

```
3
3 6 7
```

## Solución

Siempre existe una división, y una búsqueda local sencilla la encuentra.
Se empieza con todos en un grupo. Mientras algún niño tenga dos o más
enemigos en su propio grupo, se le pasa al otro grupo: como tiene como
mucho tres enemigos, en el otro lado tiene como mucho uno, así que el
número de parejas de enemigos que comparten grupo baja al menos en uno.
Ese número empieza como mucho en `3N/2`, así que los cambios paran tras
como mucho esos pasos, y cuando paran, cada niño tiene como mucho un
enemigo en su lado. Una lista de trabajo guarda los niños por revisar, y
tras un cambio solo se añaden el niño movido y sus enemigos. `O(N)`.

Las adyacencias ocupan O(N) palabras por grado máximo tres; marcas
y dos grupos candidatos también O(N). La pila básica admite repetidos,
pero hay N inserciones iniciales y como máximo cuatro por movimiento.
Con hasta 3N/2 movimientos, inserciones totales y espacio máximo son
O(N). Todas las bases y optimizadas usan O(N) palabras algorítmicas.
Python retiene tokens de entrada y Rust el String completo: I bytes
adicionales en el pico de lectura/split. La respuesta formateada añade
P bytes donde se retiene, P=O(N log(N+1)) sin acotar ancho de IDs.
Aquí N<=7163 limita a cuatro cifras. La cola circular C++ optimizada
tiene N posiciones sin cambiar la cota asintótica de espacio.

Detalles a tener en cuenta:

- `NO SOLUTION` nunca es la respuesta: con grado como mucho tres siempre
  hay división;
- el grupo impreso debe ser el menor de la división, y a igual tamaño el
  que contiene al niño 1;
- el grupo menor puede estar vacío: se imprime `0` y una línea vacía.

Las respuestas se comprobaron con el comprobador en todas las pruebas y en
60 grafos aleatorios, entre ellos grupos de cuatro niños que se pelean
todos entre sí.

## Soluciones optimizadas

C++ mantiene el número de enemigos de cada vértice en su mismo lado. Si hay al menos dos, mueve el vértice y actualiza solo sus hasta tres vecinos. Cada movimiento reduce estrictamente las aristas internas; el vértice movido queda con como máximo un enemigo del mismo lado. Hay O(N) movimientos y trabajo total O(N). Una marca de pertenencia limita la cola circular a N entradas. Los identificadores caben en uint16_t para N≤7163; conteos, grados y lados, en bytes. Se elige el lado menor; en empate, el que contiene al niño 1. Se conservan las bases y las otras cuatro también cubren el conjunto rápido.

La caché de fuentes exactos confirma bases Go/Java/Python/Rust y las
tres optimizadas. Java simple cumple puestos ordinarios de tiempo y
memoria; Go, Python y Rust usan la referencia aplicable de muestra
pequeña para ambas métricas, no top diez/top 15% universalmente. C++
simple falla tiempo; C++ optimizado lo cubre solo por tiempo bajo
1 MiB. Las demás versiones listadas usan al menos 1024 KB y comparan
ambas métricas. Rigen los [criterios compartidos](../../RATING_CRITERIA.md);
se reutilizan bases aptas y se guardan las didácticas sin asteriscos.

### Nuevas versiones aceptadas

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

`1128_greedy_optimized.py`. Los vecinos del mismo lado se cuentan con un bucle directo en lugar de un generador para sum. Se mantienen los cambios de partición y su demostración. El programa independiente vacía ambos flujos de salida antes de os._exit(0), evitando la limpieza del intérprete tras escribir la respuesta completa. Cambia el cierre del proceso, no el algoritmo matemático; se conserva la versión sencilla.

Accepted #11328664 (Python 3.12 x64): **0.078 s / 4024 KB**. Comparación archivada: `1128_greedy.py` (Python 3.12 x64) — 0.109 s / 3948 KB (#11279352).

`1128_greedy_optimized.rs`. Se mantienen el algoritmo y los tipos enteros. Los tokens decimales se convierten directamente; los negativos se acumulan con su signo para representar también el mínimo entero con signo. No cambian el almacenamiento de entrada ni la complejidad del algoritmo.

Accepted #11328503 (Rust 1.75 x64): **0.031 s / 1036 KB**. Comparación archivada: `1128_greedy.rs` (Rust 1.75 x64) — 0.046 s / 1048 KB (#11279359).

## Notas por lenguaje

Estas notas describen las implementaciones sencillas.

- Todos los lenguajes hacen la misma búsqueda con lista de trabajo.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1128_greedy.cpp](1128_greedy.cpp) | G++ 13.2 x64 | greedy | O(N) | AC | 0.031 s | 500 KB | 11279347 |
| [1128_greedy.go](1128_greedy.go) | Go 1.14 x64 | greedy | O(N) | AC | 0.031 s | 2704 KB | 11279348 |
| [1128_greedy.java](1128_greedy.java) | Java 1.8 | greedy | O(N) | AC | 0.109 s | 2072 KB | 11279358 |
| [1128_greedy.py](1128_greedy.py) | Python 3.12 x64 | greedy | O(N) | AC | 0.109 s | 3948 KB | 11279352 |
| [1128_greedy.rs](1128_greedy.rs) | Rust 1.75 x64 | greedy | O(N) | AC | 0.046 s | 1048 KB | 11279359 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1128_greedy_optimized.cpp](1128_greedy_optimized.cpp) | G++ 13.2 x64 | greedy | O(N) | AC | 0.015 s | 176 KB | 11314894 |
| [1128_greedy_optimized.py](1128_greedy_optimized.py) | Python 3.12 x64 | greedy | O(N) | AC | 0.078 s | 4024 KB | 11328664 |
| [1128_greedy_optimized.rs](1128_greedy_optimized.rs) | Rust 1.75 x64 | greedy | O(N) | AC | 0.031 s | 1036 KB | 11328503 |

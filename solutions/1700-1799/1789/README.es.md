# 1789. Atrapar un objetivo móvil con dos barridos

[Timus 1789](https://acm.timus.ru/problem.aspx?space=1&num=1789) · dificultad 220 · constructive

Problema original de Mikhail Rubinchik, del Concurso Regional por Equipos de Programación de los Urales 2010.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un artefacto está sobre uno de n pedestales en fila, y en los demás hay
copias. En cada turno se toca un pedestal. Si el artefacto está allí,
se encuentra; si no, el artefacto pasa a un pedestal vecino, izquierdo
o derecho, a su elección. Imprimir una secuencia de a lo sumo 1000
toques que encuentre el artefacto dondequiera que empiece y como sea
que se mueva.

Límite de tiempo: 1.0 segundo. Memoria: 64 MB.

## Entrada

n (2 ≤ n ≤ 100).

## Salida

Primero imprimir un entero no negativo m≤1000 y en la segunda línea exactamente m etiquetas 1..n en orden. Debe garantizar descubrir el objeto para cualquier posición inicial y movimiento legal tras cada fallo. Se permite cualquier secuencia garantizada, no necesariamente la más corta.

## Evaluación

El verificador constructivo lee tokens no negativos de solo dígitos, exige un contador y exactamente m etiquetas, m≤1000 y rango 1..n. Parte de todas las posiciones posibles; cada toque elimina esa posición y cada superviviente se mueve una arista a izquierda/derecha dentro de la fila. El conjunto final debe quedar vacío. Se permiten espacios y ceros iniciales; se rechazan signos explícitos, fracciones, recuentos incorrectos y etiquetas fuera de rango. Ignora el archivo esperado: otras secuencias válidas y toques redundantes pueden pasar sin coincidir en tokens.

## Ejemplos

### Ejemplo 1

Entrada:

```
5
```

Salida:

```
7
1 4 3 2 2 3 4
```

## Solución

Cada fallo obliga a mover una arista y cambia la paridad. Con n>2 tocar 2, 3, …, n−1. Un objetivo inicialmente par coincide en paridad con cada toque y empieza a su derecha o allí. Tras fallar, la distancia a ese lado es al menos dos; un paso no lo lleva a la izquierda del siguiente toque. En n−1, misma paridad y límite de fila no dejan posición sin capturar a la derecha.

Un objetivo inicialmente impar que sobrevive n−2 fallos tiene ahora la paridad de n−1. Tocar n−1, n−2, …, 2 desde la derecha; empieza a la izquierda o allí y el invariante simétrico lo captura antes de terminar. Repetir el punto de giro cambia la relación de paridades; otra pasada en la misma dirección no sustituye en general la vuelta. Con n=2 usar 1, 1. Así m=2(n−2)≤196 para n>2, o m=2, siempre bajo 1000; construcción O(n).

El ejemplo propio n=5 toca primero extremo 1 y después barrido espejo 4, 3, 2, 2, 3, 4. Siete toques son válidos aunque las fuentes producen seis; cualquier superviviente del primer toque queda cubierto por la construcción completa. Una prueba independiente sigue las posiciones posibles tras cada toque indicado por la solución en Python para los 99 valores válidos de n. La búsqueda BFS de máscaras solo verifica mínimos para n=2..12. Esa observación finita no es requisito del verificador ni prueba óptima para todo n mayor.

## Soluciones optimizadas

La longitud de los dos recorridos se conoce de antemano. Se imprime el total y se generan las posiciones al escribir. C++ usa stdio, Go añade números decimales a un búfer acotado, Java almacena bytes en un búfer y Rust emite los rangos directo e inverso. Para n = 2 se toca dos veces el puesto 1.

## Notas por lenguaje

Con etiquetas acotadas la construcción tarda O(n). Las versiones básicas guardan O(n) etiquetas o cadenas. Python y Rust básico leen los I bytes de entrada, lo que añade O(I) espacio. Las variantes en flujo usan estado O(1) y búferes acotados. Todas redujeron memoria. Rust empató en tiempo y las demás fueron más rápidas.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1789_constructive.cpp](1789_constructive.cpp) | G++ 13.2 x64 | constructive | O(n) | AC | 0.031 s | 380 KB | 11308929 |
| [1789_constructive.go](1789_constructive.go) | Go 1.14 x64 | constructive | O(n) | AC | 0.031 s | 1108 KB | 11289832 |
| [1789_constructive.java](1789_constructive.java) | Java 1.8 | constructive | O(n) | AC | 0.125 s | 1604 KB | 11308930 |
| [1789_constructive.py](1789_constructive.py) | Python 3.12 x64 | constructive | O(n) | AC | 0.062 s | 396 KB | 11289833 |
| [1789_constructive.rs](1789_constructive.rs) | Rust 1.75 x64 | constructive | O(n) | AC | 0.046 s | 204 KB | 11289836 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1789_constructive_optimized.cpp](1789_constructive_optimized.cpp) | G++ 13.2 x64 | constructive | O(n) | AC | 0.015 s | 108 KB | 11308552 |
| [1789_constructive_optimized.java](1789_constructive_optimized.java) | Java 1.8 | constructive | O(n) time; O(1) auxiliary storage | AC | 0.093 s | 336 KB | 11341876 |
| [1789_constructive_optimized.rs](1789_constructive_optimized.rs) | Rust 1.75 x64 | constructive | O(n) | AC | 0.046 s | 52 KB | 11325112 |
| [1789_parsing_optimized.go](1789_parsing_optimized.go) | Go 1.14 x64 | parsing | O(n) time; O(1) state + bounded I/O buffers | AC | 0.015 s | 812 KB | 11329343 |

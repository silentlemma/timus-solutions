# 1789. En busca del Dodecaedro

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

Las cinco bases retienen O(n) posiciones o cadenas decimales, Java además todo StringBuilder y Rust cadenas/join. Python/Rust leen toda entrada física O(I), aunque n tiene hasta tres cifras. Las compactas nativas emiten con almacenamiento fijo. Python compacto también emite en flujo pero lee toda entrada: O(1) estado de construcción no implica memoria constante con relleno arbitrario. Etiquetas≤99 y contador≤196 dan hasta 593 bytes de salida con posible espacio final; un búfer fijo puede vaciarse sin guardar todo.

El ejemplo propio n=5 toca primero extremo 1 y después barrido espejo 4, 3, 2, 2, 3, 4. Siete toques son válidos aunque las fuentes producen seis; cualquier superviviente del primer toque queda cubierto por la construcción completa. Alcanzabilidad independiente cubre los 99 n legales; BFS de máscaras solo verifica mínimos para n=2..12. Esa observación finita no es requisito del verificador ni prueba óptima para todo n mayor.

## Soluciones optimizadas

Se conservan cinco fuentes docentes y comentarios sustantivos. C++ emite con scanf/printf sin vector: #11308552, 0.015 s /108 KB, frente a #11308929, 0.031 s /380 KB (cambios mostrados −51.6% tiempo, −71.6% memoria). Rust usa getchar/putchar de C, 20 bytes decimales y barridos en flujo: #11325112, 0.046 s /52 KB, frente a #11289836, 0.046 s /204 KB. Igual tiempo mostrado no prueba aceleración.

Java consume su única entrada numérica antes de emitir y reutiliza seguramente un arreglo de 256 bytes; no queda campo numérico sin leer. Reserva 12 bytes por int, usa long para magnitud y revierte solo cifras recién escritas. Vacía al llenarse y finish escribe el resto. Actual exacto #11327766, 0.078 s /368 KB, frente a docente #11308930, 0.125 s /1604 KB; anterior distinto #11324970, 0.109 s /504 KB, no corresponde a los bytes actuales.

Go lee n con analizador recargable 256 bytes y genera barridos en slice de capacidad fija 4096 bytes, vaciando antes de crecer. La salida legal es menor de 593 bytes sin listas de posiciones/cadenas. Emite contador aparte con 24 bytes numéricos y escrituras completas. Exacto #11329343, 0.015 s /812 KB, frente a base #11289832, 0.031 s /1108 KB.

La otra fuente Python emite un número cada vez sin lista de toques, pero retiene toda entrada. PyPy #11309701, 0.156 s /240 KB, frente a CPython docente #11289833, 0.062 s /396 KB: tiempo+151.6%, memoria−39.4%. La alternativa más lenta conserva estrella; CPython sencillo ya cubre rapidez y menor memoria sola no es admisión actual.

## Notas por lenguaje

Los [criterios comunes](../../RATING_CRITERIA.md) usan diez primeros O 15% para toda familia, solo tiempo bajo 1024 KB, referencia escasa prevista con 1–10 rivales exactos y mayor límite relativo/de un tick. Se excluyen tiempos ajenos bajo 0.015 s. No hay meta separada de primer puesto o mejora 30%.

Caché C++: 51 rivales, optimizada 1/52 pasa, base 50/52 no. Java: 34, actual #11327766 tiempo 1/35 y memoria 1/35, solo tiempo necesario con 368 KB. Los viejos puestos chinos sin etiqueta 14/35 y 5/35 son obsoletos y no describen este Accepted. Base Java falla tiempo 24/35 y memoria 29/35, pero permanece docente.

Python tiene 15 rivales de familia, pero referencias EXACTAS: 8 CPython, tercero #11196304, 0.062 s /692 KB, límite 0.078 s admite base 0.062 s.7 PyPy, tercero #10682697, 0.109 s /308 KB, límite max(relativo 0.12535, tick 0.125)=0.12535 s; alternativa 0.156 s falla y conserva estrella. Ambas ignoran memoria bajo 1024 KB; puestos de familia 1/16 y 16/16 no son fórmula de admisión.

Go: un rival exacto #10220551, 0.015 s /1060 KB, límites 0.031 s /1219 KB admiten base 0.031 s /1108 KB en AMBAS, compacta 0.015 s /812 KB solo tiempo. Rust: no hay actual, pero ampliación tiene un Rust 1.58: ambas tiempo 2/2 pasan por puesto ignorando memoria. Esa ampliación antigua no usa referencia relativa del compilador exacto. Rust se admite numéricamente, no es desconocido ni por ahorro de memoria. Puestos de caché, pares Accepted originales.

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
| [1789_constructive_optimized.cpp](1789_constructive_optimized.cpp) | G++ 13.2 x64 | constructive | O(N) | AC | 0.015 s | 108 KB | 11308552 |
| [1789_constructive_optimized.py](1789_constructive_optimized.py) \* | PyPy 3.10 x64 | constructive | O(N) | AC | 0.156 s | 240 KB | 11309701 |
| [1789_constructive_optimized.java](1789_constructive_optimized.java) | Java 1.8 | constructive | O(N) time; O(1) auxiliary storage | AC | 0.078 s | 368 KB | 11327766 |
| [1789_constructive_optimized.rs](1789_constructive_optimized.rs) | Rust 1.75 x64 | constructive | O(n) | AC | 0.046 s | 52 KB | 11325112 |
| [1789_parsing_optimized.go](1789_parsing_optimized.go) | Go 1.14 x64 | parsing | O(n) time; O(1) state + bounded I/O buffers | AC | 0.015 s | 812 KB | 11329343 |

\* Accepted; aún no se alcanza la meta de clasificación. Esta versión admite más optimización.

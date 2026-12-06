# 1935. Mínimo de hojas con separaciones reordenables

[Timus 1935](https://acm.timus.ru/problem.aspx?space=1&num=1935) · dificultad 80 · greedy

Original problem from Open Ural FU Championship 2012 | by Tatiana Sharypova (prepared by Oleg Dolgorukov).

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Colocar n objetos finos entre las hojas de un libro, en cualquier orden.
El objeto i necesita al menos a_i hojas hasta cada objeto vecino o tapa.
Un hueco compartido debe satisfacer ambos extremos. Hallar el número
mínimo total de hojas. Límites: 1 segundo, 64 MB.

## Entrada

La primera línea contiene n, 1≤n≤100. La segunda contiene los n enteros a_i, 1≤a_i≤100, separados por espacios.
El orden de entrada no obliga al orden de colocación.

## Salida

Un entero: la cantidad mínima suficiente de hojas.

## Evaluación

Las salidas se comparan token a token.

## Ejemplos

```
4
2 7 3 6
```

```
25
```

## Solución

La respuesta es la suma de todos los requisitos más el mayor de ellos,
S + M.

No puede ser menos: tómese un objeto con el requisito mayor M. Cada
objeto a su izquierda necesita su propio hueco a la izquierda, cada
objeto a su derecha su propio hueco a la derecha, y el objeto mayor
necesita sus dos huecos. Son n + 1 huecos distintos, y juntos tienen al
menos S + M hojas.

Basta con eso: se ordenan los requisitos a₁ ≤ … ≤ aₙ y se colocan los
objetos en este orden, con a₁ hojas antes del primero, a_(i+1) hojas
entre los objetos i e i + 1, y aₙ después del último. Cada hueco tiene
lo que pide el mayor de sus vecinos, y el total es S + M. `O(n)`; el
programa no necesita ordenar.

Detalles a tener en cuenta:

- los vecinos comparten un hueco: hace falta el requisito mayor, no la
  suma;
- el orden de la entrada no importa: 100, 1, 100 necesita 301 hojas, no
  400;
- un solo objeto necesita 2a₁ hojas.

## Soluciones optimizadas

versión optimizada en Java conserva la fórmula de suma más máximo, pero sustituye el Scanner de la versión sencilla por un lector decimal propio con búfer recargable de 512 bytes. También escribe el resultado no negativo directamente en un arreglo de 21 bytes para cifras y salto de línea, evitando el formato general de enteros. Cambian tanto la entrada como la salida respecto a Java sencillo, no solo la salida. El tiempo es O(L + n), con búferes auxiliares fijos. Como n y cada requisito son como máximo 100, la respuesta no supera 10100, cabe en int y queda muy por debajo de la capacidad de salida. Dos comentarios breves en el fuente explican estas decisiones de entrada y salida.

La alternativa C++ lee con scanf en vez de iostream y acumula suma y máximo sin arreglo de requisitos. Conserva la misma fórmula.

## Notas por lenguaje

La fórmula requiere O(n) tiempo y O(1) estado para suma y máximo, sin ordenar realmente. Los programas sencillos de C++ y Go conservan n requisitos y usan O(n) espacio auxiliar. Ambas versiones de Python primero dividen toda la entrada en tokens y construyen una lista de enteros; los bytes originales y la secuencia temporal de tokens dejan de ser necesarios tras la conversión. Durante la reducción coexisten la lista de enteros y su copia parcial de requisitos; el momento de recuperar los temporales sin referencias depende del entorno; Rust sencillo conserva la String de entrada y un vector. Su espacio es O(L + n), donde L cuenta los bytes de entrada. Con números de una a tres cifras y espacios habituales, L = O(n). Java sencillo acumula al leer, sin un arreglo de requisitos: O(1) estado del algoritmo más el búfer de entrada y tokens de Scanner. Contando la lectura, el tiempo es O(L + n). Los C++ y Java optimizados leen en flujo con búferes fijos y O(1) espacio auxiliar.

La alternativa Python conserva suma más máximo y vacía la respuesta antes de os._exit(0). Cambia finalización, no algoritmo, sin garantía portable. La base CPython legible ya cumple; la alternativa PyPy distinta sigue Accepted con asterisco según los criterios comunes.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1935_greedy.cpp](1935_greedy.cpp) | G++ 13.2 x64 | greedy | O(n) | AC | 0.015 s | 428 KB | 11291786 |
| [1935_greedy.go](1935_greedy.go) | Go 1.14 x64 | greedy | O(n) | AC | 0.015 s | 1092 KB | 11291790 |
| [1935_greedy.java](1935_greedy.java) | Java 1.8 | greedy | O(n) | AC | 0.109 s | 1720 KB | 11303361 |
| [1935_greedy.py](1935_greedy.py) | Python 3.12 x64 | greedy | O(n) | AC | 0.078 s | 332 KB | 11291793 |
| [1935_greedy.rs](1935_greedy.rs) | Rust 1.75 x64 | greedy | O(n) | AC | 0.015 s | 236 KB | 11291800 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1935_greedy_optimized.cpp](1935_greedy_optimized.cpp) | G++ 13.2 x64 | greedy | O(n) | AC | 0.015 s | 124 KB | 11303651 |
| [1935_greedy_optimized.java](1935_greedy_optimized.java) | Java 1.8 | greedy | O(N) time; fixed buffers | AC | 0.078 s | 356 KB | 11334109 |
| [1935_greedy_optimized.py](1935_greedy_optimized.py) \* | PyPy 3.10 x64 | greedy | O(n) | AC | 0.140 s | 200 KB | 11324646 |

\* Accepted; el envío marcado aún no alcanza el objetivo de clasificación y puede mejorarse.

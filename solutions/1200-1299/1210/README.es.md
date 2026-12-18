# 1210. El ascenso más barato por niveles de planetas

[Timus 1210](https://acm.timus.ru/problem.aspx?space=1&num=1210) · dificultad 169 · dp

Problema original de Leonid Volkov, del USU Open Collegiate Programming Contest, octubre de 2002, Junior Session.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un grafo dirigido tiene capas enteras de 0 a N, 1≤N≤29, con entre 1 y 30 vértices por capa. La capa 0 solo contiene el inicio. Cada arista va de la capa i−1 a la i y tiene peso entero entre −32768 y 32767. Busca el menor peso total de un camino desde el inicio hasta cualquier vértice de la capa N. Existe al menos uno y el total puede ser negativo. Límites: 1 segundo, 64 MB.

## Entrada

`N` y luego `N` bloques separados por líneas con `*`. El bloque `i`
empieza con el número `K_i` de planetas del nivel `i`, numerados de 1 a
`K_i`; después, para cada uno en ese orden, una línea de pares «planeta
del nivel `i − 1`, coste» terminada en `0`.

## Salida

El menor coste total.

## Evaluación

`tests/tests.json` usa `tokens`: compara el único entero ignorando espacios y saltos de línea; fallan tokens extra o ausentes. El ejemplo propio incluye una rama inalcanzable con enlaces negativos tentadores. Los demás casos cubren extremos de costes, empates de cero, callejones sin salida, enlaces desordenados y máximo de niveles.


## Ejemplos

### Ejemplo 1

Entrada:

```
3
3
1 8 0
1 3 0
0
*
2
1 -4 2 7 0
3 -100 0
*
2
1 2 2 -30000 0
1 -9 0
```

Salida:

```
-5
```

## Solución

Sea d[v] el mínimo coste desde el inicio hasta v de la capa actual; inicialmente solo hay coste 0. Para cada vértice siguiente toma el mínimo d[u]+w sobre aristas entrantes con u alcanzable; el conjunto vacío conserva inalcanzabilidad. Todo camino termina con una de esas aristas y todo camino al predecesor puede prolongarse por ella. La inducción por capas demuestra alcanzabilidad y optimalidad. Cada arista avanza una capa, así que no hay ciclos y los pesos negativos son seguros. La respuesta es el mínimo alcanzable de la última capa.

P cuenta vértices fuera de la capa 0, L aristas, W≤30 anchura máxima e I bytes físicos de entrada. Tiempo completo O(I+N+P+L): incluso un vértice sin entrada debe inicializarse y consumir su cero final. Solo se guardan dos capas de costes, O(W) espacio DP, sin el grafo entero. Cada camino usa N≤29 aristas, con valor absoluto como máximo 29·32768=950272, menor que el centinela compacto 1000000. Las versiones enteras saltan predecesores inalcanzables antes de sumar; Python usa infinito matemático. Una arista negativa desde un vértice inalcanzable no crea camino.

El ejemplo propio tiene coste final alcanzable −5, mientras la rama con aristas muy negativas sigue inalcanzable. Las líneas separadoras `*` no contienen aristas y se omiten al leer.

## Soluciones optimizadas

Las optimizaciones conservadas usan la misma DP de dos capas. C++ y Java analizan enteros con signo con búferes recargables de 4096 bytes, omitiendo separadores no numéricos como `*`; evitan conversión general de tokens y la reducción final por stream Java. Rust usa lectura estándar recargable en vez del String completo. Python conserva el token incompleto entre bloques de 4096 bytes y descarta tokens literales`*`. Todos preservan números partidos por la recarga.

El tiempo emparejado mostrado de C++/Java/Python mejora la base; Rust iguala tiempo con menos memoria. Son mediciones reales, sin garantía universal de aceleración. Se mantienen todas las bases, incluido Go apto; no necesita copia optimizada.

## Notas por lenguaje

Las cinco familias tienen cobertura apta con fuentes coincidentes según los [criterios compartidos](../../RATING_CRITERIA.md); solo se ignora memoria estrictamente bajo 1024 KB. Las métricas brutas no cambian aunque el ranking aplique un suelo a tiempos históricos inferiores a un tic. No hay secuencia pregenerada.

Python legible retiene tokens completos y Rust legible el String de entrada, añadiendo O(I) a O(W). Java legible conserva línea/tokenizador, O(H+B+W) para longitud máxima H y búfer de biblioteca B. C++/Go legibles usan entrada acotada, tokens actuales y arreglos de costes. C++/Java/Rust optimizados añaden 4096 bytes fijos; Python por bloques añade O(B+T), con bloque B y token incompleto T. Los tokens numéricos válidos son acotados y los tipos enteros elegidos, incluidos los de Python, cubren los costes.

`tests/test_paths.py` enumera independientemente caminos completos en 300 mapas pequeños válidos, con vértices inalcanzables, frente a Python legible. Un oráculo general de relajación de aristas valida toda respuesta guardada, sin depender de la DP por capas. Las pruebas completas cubren pesos límite positivos/negativos, ramas muertas, empates cero, enlaces entrantes sin ordenar, anchuras máximas y las 29 transiciones.


## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1210_dp.cpp](1210_dp.cpp) | G++ 13.2 x64 | dp | O(I+N+P+L) time; see storage analysis | AC | 0.031 s | 384 KB | 11283629 |
| [1210_dp.go](1210_dp.go) | Go 1.14 x64 | dp | O(I+N+P+L) time; see storage analysis | AC | 0.031 s | 1220 KB | 11283633 |
| [1210_dp.java](1210_dp.java) | Java 1.8 | dp | O(I+N+P+L) time; see storage analysis | AC | 0.140 s | 5668 KB | 11283635 |
| [1210_dp.py](1210_dp.py) | Python 3.12 x64 | dp | O(I+N+P+L) time; see storage analysis | AC | 0.125 s | 3276 KB | 11283634 |
| [1210_dp.rs](1210_dp.rs) | Rust 1.75 x64 | dp | O(I+N+P+L) time; see storage analysis | AC | 0.046 s | 732 KB | 11283636 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1210_dp_optimized.cpp](1210_dp_optimized.cpp) | G++ 13.2 x64 | dp | O(I+N+P+L) time; see storage analysis | AC | 0.001 s | 132 KB | 11307238 |
| [1210_dp_optimized.java](1210_dp_optimized.java) | Java 1.8 | dp | O(I+N+P+L) time; see storage analysis | AC | 0.109 s | 412 KB | 11307239 |
| [1210_dp_optimized.py](1210_dp_optimized.py) | Python 3.12 x64 | dp | O(I+N+P+L) time; see storage analysis | AC | 0.093 s | 552 KB | 11307241 |
| [1210_dp_optimized.rs](1210_dp_optimized.rs) | Rust 1.75 x64 | dp | O(I+N+P+L) time; see storage analysis | AC | 0.046 s | 184 KB | 11307240 |

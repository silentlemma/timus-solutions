# 1603. Erudito

[Timus 1603](https://acm.timus.ru/problem.aspx?space=1&num=1603) · dificultad 255 · implementation

Problema original de Vladimir Yakovlev, del IX Campeonato Abierto Individual de la Universidad Estatal de los Urales, 1 de marzo de 2008.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Una cuadrícula de 4 × 4 contiene letras minúsculas. Una palabra puede
escribirse en ella a lo largo de un camino de casillas vecinas en
horizontal o vertical, que puede girar en ángulo recto en cualquier
punto pero no pasa dos veces por la misma casilla. Para cada una de hasta
100 palabras de 1 a 16 letras hay que decir si se puede encontrar.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

Las primeras cuatro líneas contienen cuatro letras latinas minúsculas `a`–`z` cada una. Siguen n≤100 y n palabras latinas minúsculas de longitud 1..16, una por línea. Puede haber duplicados; conservar cada aparición en la salida.

## Salida

`word: YES` o `word: NO` para cada palabra.

## Evaluación

El modo `exact` compara toda la salida quitando solo blancos finales. Importan espacios iniciales/internos, saltos, palabras originales y `YES`/`NO` mayúsculos. Emitir una línea `word: YES` o `word: NO` por cada aparición, en orden original, incluidos duplicados.

## Ejemplos

### Ejemplo 1

Entrada:

```
abcd
efgh
ijkl
mnop
5
abcg
af
abca
abcdhgfeijklponm
abcg
```

Salida:

```
abcg: YES
af: NO
abca: NO
abcdhgfeijklponm: YES
abcg: YES
```

El camino `abcg` gira hacia abajo en c; `af` sería diagonal, `abca` reutilizaría a y la palabra de 16 letras recorre todas las celdas en serpiente. El duplicado se imprime de nuevo. El ejemplo previo queda en prueba 08.

## Solución

Se busca en profundidad desde cada casilla con la primera letra,
pasando a una casilla vecina no usada con la letra siguiente. Las
casillas usadas forman una máscara de 16 bits. Las letras repetidas
pueden hacer que la búsqueda vuelva muchas veces a la misma situación:
el mismo conjunto de casillas usadas, la misma última casilla y el mismo
resto de palabra. Así que un par (máscara, casilla) fallido se recuerda
y no se vuelve a explorar; hay como mucho 16·2¹⁶ pares así, y en la
práctica muchos menos alcanzables. Una comprobación rápida descarta
antes la palabra que necesita más de alguna letra de las que hay.

Los resultados se compararon con una implementación independiente en
cuadrículas generadas, incluidas cuadrículas de una sola letra repetida
con palabras largas.

Detalles a tener en cuenta:

- contar las letras permite descartar una palabra antes de buscar:
  quince casillas `a` no bastan para dieciséis letras `a`, y la única
  casilla `b` no puede usarse en ambos extremos de una palabra (prueba 04);
- las letras repetidas pueden llevar a explorar estados repetidos, por
  lo que se recuerdan los pares (máscara, casilla) fallidos; la prueba 07
  tiene catorce casillas `a` y una de cada letra `b` y `c`, y su palabra
  más larga supera la comprobación de cantidades de letras;
- ese NO puede deberse solo a la paridad: si se colorea la cuadrícula
  como un tablero de ajedrez, un camino de 16 casillas siempre termina en
  el otro color, así que una palabra que empieza y acaba en casillas del
  mismo color no puede ocupar las 16 (prueba 07);
- una casilla no puede usarse dos veces, y los pasos son solo
  horizontales o verticales (prueba 03).

Sean C=16, L≤16, n≤100, D cadenas de consulta distintas, I tamaño del texto de entrada/salida y S=C·2^C. Las bases buscan cada aparición: tiempo esperado O(I+nS) con operaciones hash esperadas O(1), O(S) entradas y profundidad máxima L. Es una cota exponencial de subconjuntos, no polinómica en C. Java/Python y Rust base además acumulan O(nL) salida; Python/Rust retienen O(I) entrada completa. Tablero/letras/adyacencia son fijos aquí. Son cotas de datos vivos de búsqueda, no del pico de memoria cuando se retrasa la recolección.

El cierre recursivo de Python base se refiere a sí mismo: su conjunto descartado puede quedar en un ciclo inalcanzable hasta la recolección cíclica. Si se demora, la memoria retenida puede llegar a O(nS), aunque la búsqueda actual necesita O(S). Python optimizado comparte una tabla grande entre búsquedas; los cierres anteriores no capturan tablas grandes independientes. La base se conserva.

## Soluciones optimizadas

Los optimizados pueden invertir la palabra para empezar por su extremo más raro: la cuadrícula no es dirigida e invertir el camino conserva existencia. Las capacidades por color descartan demandas de paridad imposibles. Los dominios de sufijos hacia atrás permiten reutilizar celdas al probar adyacencia: solo son condición necesaria, el DFS final prohíbe repetirlas. Se reinician estados para cada palabra no cacheada. C++/Go/Java/Rust eliminan el bit del extremo, ya conocido presente: 16·2^15 bits = 65536 bytes. Python comparte 65536 máscaras de extremos sin signo de 16 bits, 131072 bytes; al reiniciar crea temporalmente otro array igual. Profundidad≤L.

Buscar duplicados cuesta: C++, Java y Rust recorren cadenas anteriores linealmente, O(n²L) en el peor caso, reteniendo hasta n cadenas/resultados (C++ reserva 100). Go/Python usan mapas hash, normalmente O(nL) esperado en hash/igualdad, con cota conservadora O(n²L) por colisiones. Cada palabra distinta se busca una vez; reserva/reinicio de tabla densa y DFS cuestan O((D+1)S). Toda la tanda optimizada se acota por O(I+(D+1)S+n²L), con duplicados y salida. Espacio O(S+nL+I), con tamaños concretos anteriores; S se reutiliza, no se multiplica por D. La prueba 09 repite aciertos/fallos; prueba 10 incluye 100 palabras distintas de 16 letras con prefijo común de 14.

- `1603_implementation_optimized.cpp`: 0.015 s / 176 KB; base `1603_implementation.cpp`: 0.031 s / 452 KB; cambio respecto a la base: tiempo -51.6%, memoria -61.1%.
- `1603_implementation_optimized.go`: 0.031 s / 988 KB; base `1603_implementation.go`: 0.031 s / 5708 KB; cambio respecto a la base: tiempo -0.0%, memoria -82.7%.
- `1603_implementation_optimized.java`: 0.093 s / 620 KB; base `1603_implementation.java`: 0.109 s / 5228 KB; cambio respecto a la base: tiempo -14.7%, memoria -88.1%.
- `1603_implementation_optimized.py`: 0.093 s / 1128 KB; base `1603_implementation.py`: 0.359 s / 21264 KB; cambio respecto a la base: tiempo -74.1%, memoria -94.7%.
- `1603_implementation_optimized.rs`: 0.031 s / 292 KB; base `1603_implementation.rs`: 0.062 s / 420 KB; cambio respecto a la base: tiempo -50.0%, memoria -30.5%.

## Notas por lenguaje

Los cinco optimizados con Accepted exacto cumplen los [criterios actuales compartidos](../../RATING_CRITERIA.md); C++ base también. Las demás bases se conservan para corrección/enseñanza, sin exigirles clasificación rápida. Go se cubre con `1603_implementation_optimized.go` (#11309252, 0.031 s / 988 KB), no con base (#11288126, 0.031 s / 5708 KB): mismo tiempo medido, pero solo el optimizado queda bajo 1024 KB y se evalúa únicamente por tiempo. Python optimizado con 1128 KB mantiene ambas métricas aplicables. No hay requisito separado de primer puesto por lenguaje ni admisión numérica demostrada por una muestra vacía.

Instantánea histórica del 1–2 de noviembre de 2026: antiguos puestos tiempo/memoria C++ 1/1 (59/59 entradas ajenas), Go 1/1 (0/0), Java 1/2 (2/2), Python 1/1 (3/3), Rust 1/1 (1/1). Son observaciones archivadas del perfil anterior, no puestos ni admisión actuales; el antiguo conjunto Go vacío no demuestra su cobertura actual. Todas las parejas fuente/compilador/Accepted/métricas de tablas siguen intactas.

## Soluciones

La tabla sencilla incluye las fuentes didácticas preferidas y las alternativas Accepted conservadas. Las notas identifican la base preferida de cada familia.

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1603_implementation.cpp](1603_implementation.cpp) | G++ 13.2 x64 | implementation | O(I + nS), expected | AC | 0.031 s | 452 KB | 11288124 |
| [1603_implementation.go](1603_implementation.go) | Go 1.14 x64 | implementation | O(I + nS), expected | AC | 0.031 s | 5708 KB | 11288126 |
| [1603_implementation.java](1603_implementation.java) | Java 1.8 | implementation | O(I + nS), expected | AC | 0.109 s | 5228 KB | 11288130 |
| [1603_implementation.py](1603_implementation.py) | Python 3.12 x64 | implementation | O(I + nS), expected | AC | 0.359 s | 21264 KB | 11288128 |
| [1603_implementation.rs](1603_implementation.rs) | Rust 1.75 x64 | implementation | O(I + nS), expected | AC | 0.062 s | 420 KB | 11288131 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1603_implementation_optimized.cpp](1603_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(I + (D+1)S + n²L) | AC | 0.015 s | 176 KB | 11309250 |
| [1603_implementation_optimized.go](1603_implementation_optimized.go) | Go 1.14 x64 | implementation | O(I + (D+1)S + n²L) | AC | 0.031 s | 988 KB | 11309252 |
| [1603_implementation_optimized.java](1603_implementation_optimized.java) | Java 1.8 | implementation | O(I + (D+1)S + n²L) | AC | 0.093 s | 620 KB | 11309251 |
| [1603_implementation_optimized.py](1603_implementation_optimized.py) | Python 3.12 x64 | implementation | O(I + (D+1)S + n²L) | AC | 0.093 s | 1128 KB | 11309249 |
| [1603_implementation_optimized.rs](1603_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(I + (D+1)S + n²L) | AC | 0.031 s | 292 KB | 11309253 |

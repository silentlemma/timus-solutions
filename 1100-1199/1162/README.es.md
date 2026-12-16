# 1162. Cambio de divisas rentable

[Timus 1162](https://acm.timus.ru/problem.aspx?space=1&num=1162) · dificultad 185 · shortest_paths

Problema original de Nick Durov, de la subregión norte del concurso regional ACM ICPC del noreste de Europa 2001.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Hay `N ≤ 100` divisas y `M ≤ 100` casas de cambio, cada una entre dos
divisas en ambos sentidos con su propio tipo y comisión por sentido:
cambiar `x` da `(x − comisión)·tipo`, y la cantidad nunca puede ser
negativa. Empezando con `V` unidades de la divisa `S`, decide si alguna
secuencia de cambios termina en la divisa `S` con más de `V`.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

Primero N, M, S, V; siguen M líneas en orden
A B R_AB C_AB R_BA C_BA. A,B son monedas en 1..N; R_AB,C_AB
son tipo/comisión A→B y R_BA,C_BA los inversos. La comisión se
paga en moneda origen. Varios puntos pueden servir la misma pareja.

`1 ≤ S ≤ N ≤ 100`, `1 ≤ M ≤ 100` y `0 ≤ V ≤ 1000`.
Los tipos están en `[0.01, 100]` y las comisiones en `[0, 100]`, ambos con
un máximo de dos decimales. Los decimales de `V` no están limitados.
Para cualquier secuencia que utilice cada casa de cambio como máximo una
vez, la razón entre la cantidad final y la inicial es menor que `10000`.

## Salida

`YES` o `NO`.

## Evaluación

Se compara una sola palabra. Las pruebas incluyen saldo cero, puntos paralelos, ganancias diminutas y un ciclo rentable lejano. El generador limita las tasas a 1,09. Incluso con 100 puntos distintos el factor no supera 1,09¹⁰⁰ < 10⁴.

## Ejemplos

### Ejemplo 1

Entrada:

```
3 2 1 7.00
1 2 1.00 0.50 1.00 0.50
2 3 1.25 1.00 1.00 1.00
```

Salida:

```
NO
```

### Ejemplo 2

Entrada:

```
3 2 1 20.00
1 2 1.00 0.50 1.00 0.50
2 3 1.25 1.00 1.00 1.00
```

Salida:

```
YES
```

## Solución

Cada moneda es un vértice y cada dirección una arista. Si `x≥fee`,
el cambio da `(x−fee)·rate`. Las cinco bases usan Bellman–Ford síncrono:
tras `j` rondas, `best[c]` maximiza el capital con hasta `j` cambios; la
siguiente ronda solo lee ese vector y escribe otro. Las tasas positivas
hacen monótono todo sufijo: basta el máximo por moneda. Diferenciar un
estado inalcanzable de un cero alcanzable.

La aritmética es exacta. Sea `P=max(2, cifras fraccionarias de V)` y
`D=10^P` el denominador inicial. Tasas/comisiones son centésimas enteras
`R,C`. Omitir si el numerador `x<C·D/100`; si no, el nuevo numerador es
`(x−C·D/100)·R`, con denominador `100D`. Escalar también por 100 los
importes conservados y el capital inicial en cada ronda. No se truncan
decimales de V ni se usan flotantes o epsilon.

Responder YES al superar el capital inicial en S. Una ronda sin mejoras
es un punto fijo y prueba NO. Una mejora en la ronda N revela un ciclo
rentable: si todos los segmentos repetidos de la ruta no aumentasen su
capital de entrada, eliminarlos conservaría la viabilidad y no empeoraría
el sufijo monótono. Quedaría una ruta simple de como máximo N−1 aristas,
contradicción. El ciclo es `A·x−B`, `B≥0`; una mejora estricta con `x≥0`
implica `A>1`, y repetirlo crece sin límite. Cada punto tiene dirección
inversa de tasa positiva; con suficiente dinero se paga el regreso a S
y se supera V. Un capital inicial cero no puede crecer.

## Soluciones optimizadas

C++, Java y Rust agrupan nueve cifras por bloque y reutilizan memoria. C++ y Java limitan las rondas a la componente conexa de S. Si contiene K divisas, bastan K rondas por el mismo argumento del ciclo. Go lee tasas y comisiones en centésimas enteras y reutiliza enteros temporales independientes. Los registros muestran menos tiempo y memoria en C++, Java y Go, y menos memoria con el mismo tiempo en Rust. Al comparar tiempos se aplica un mínimo de 0,015 s.

## Notas por lenguaje

Las versiones básicas de C++ y Rust usan base 100. Go usa `big.Int`, Java usa `BigInteger` y Python usa enteros nativos. La solución básica de CPython cumple el objetivo de clasificación.

Con I bytes de entrada y P decimales (al menos dos), cada importe tiene O(P+N) cifras. Cada ronda copia N estados y recorre 2M direcciones con multiplicadores acotados. Incluida la conversión decimal, todas las versiones usan a lo sumo O(I + P² + N(N+M)(P+N)) operaciones de dígito y O(I + M + N(P+N)) de espacio.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1162_shortest_paths.cpp](1162_shortest_paths.cpp) | G++ 13.2 x64 | shortest_paths | O(I + P² + N(N+M)(P+N)) | AC | 0.046 s | 676 KB | 11308458 |
| [1162_shortest_paths.go](1162_shortest_paths.go) | Go 1.14 x64 | shortest_paths | O(I + P² + N(N+M)(P+N)) | AC | 0.031 s | 5436 KB | 11308459 |
| [1162_shortest_paths.java](1162_shortest_paths.java) | Java 1.8 | shortest_paths | O(I + P² + N(N+M)(P+N)) | AC | 0.125 s | 4932 KB | 11308466 |
| [1162_shortest_paths.py](1162_shortest_paths.py) | Python 3.12 x64 | shortest_paths | O(I + P² + N(N+M)(P+N)) | AC | 0.078 s | 708 KB | 11308471 |
| [1162_shortest_paths.rs](1162_shortest_paths.rs) | Rust 1.75 x64 | shortest_paths | O(I + P² + N(N+M)(P+N)) | AC | 0.046 s | 300 KB | 11308481 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1162_shortest_paths_optimized.cpp](1162_shortest_paths_optimized.cpp) | G++ 13.2 x64 | shortest_paths | O(I + P² + N(N+M)(P+N)) | AC | 0.001 s | 248 KB | 11326984 |
| [1162_shortest_paths_optimized.java](1162_shortest_paths_optimized.java) | Java 1.8 | shortest_paths | O(I + P² + N(N+M)(P+N)) | AC | 0.093 s | 524 KB | 11327477 |
| [1162_shortest_paths_optimized.rs](1162_shortest_paths_optimized.rs) | Rust 1.75 x64 | shortest_paths | O(I + P² + N(N+M)(P+N)) | AC | 0.046 s | 128 KB | 11325629 |
| [1162_parsing_optimized.go](1162_parsing_optimized.go) | Go 1.14 x64 | parsing | O(I + P² + N(N+M)(P+N)) | AC | 0.015 s | 1180 KB | 11331010 |

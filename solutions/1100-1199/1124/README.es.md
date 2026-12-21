# 1124. Devolver piezas de colores a sus cajas con el menor número de movimientos de mano

[Timus 1124](https://acm.timus.ru/problem.aspx?space=1&num=1124) · dificultad 297 · dsu

Problema original de Stanislav Vasiliev, del sexto concurso universitario de programación de la Universidad Estatal de los Urales, 21 de octubre de 2001.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Hay `M` colores (`2 ≤ M ≤ 500`), `N` piezas de cada uno (`2 ≤ N ≤ 50`) y
`M` cajas, la caja `i` destinada al color `i`; ahora cada caja tiene `N`
piezas de colores cualesquiera. Un movimiento de mano lleva una pieza de
la caja donde está la mano a otra caja (la mano acaba allí) o mueve la
mano vacía a otra caja. La mano puede empezar gratis en cualquier caja.
Halla el menor número de movimientos que deja cada pieza en su caja.

Límite de tiempo: 0,25 segundos. Límite de memoria: 64 MB.

## Entrada

La primera línea contiene M y N. Cada una de las M líneas siguientes da los N colores de una caja como enteros entre 1 y M.

## Salida

El menor número de movimientos de mano.

## Evaluación

La salida se compara token a token; los espacios en blanco de más no
importan.

## Ejemplos

### Ejemplo 1

Entrada:

```
5 2
2 1
1 2
4 4
5 5
3 3
```

Salida:

```
9
```

## Solución

Por cada pieza mal colocada se traza una arista desde su caja hasta la de su color. Sean E el número de aristas y G el de componentes débilmente conexas con aristas. Cada caja empieza y termina con N piezas, por lo que su grado de entrada iguala al de salida. Cada componente admite un circuito euleriano. Se lleva una pieza por arista y se mueve la mano vacía entre circuitos consecutivos.

Para la cota inferior se cuenta el último traslado de cada una de las E piezas mal colocadas. La mano empieza gratis en una sola componente como máximo. Al entrar por primera vez en cada otra componente original, llega vacía o con una pieza destinada a otra componente. Todas las piezas destinadas a ella empezaron dentro y ninguna pudo salir antes de la primera visita. Esa entrada no puede ser una entrega final. Hacen falta G−1 movimientos adicionales, aunque pueden llevar carga. En la prueba 04 bastan cinco traslados por 1→3→4→3→2→1, dejando temporalmente una pieza de color 2 en la caja 3. La respuesta es E+G−1 si E>0 y cero en otro caso. Se cuentan las componentes con conjuntos disjuntos.

Las cinco bases usan path halving con enlaces arbitrarios de raíces.
Para F=O(MN+M) operaciones la cota logarítmica es amortizada, no altura
por find; véase [Tarjan–van Leeuwen](https://doi.org/10.1145/62.2160).
Así O(MN log M) no exige rango/tamaño. Deduplicar raíces añade
O(M log M) con árbol C++ o O(M) esperado con hash. Padres, marcas
y raíces ocupan O(M) palabras; Python/Rust añaden I bytes de entrada
y Python tokens separados. No se conserva la matriz M×N de piezas.

En las versiones básicas de Go, Java, Python y Rust el tiempo total O(MN log M) es amortizado esperado. La cota de los conjuntos disjuntos es independiente de las tablas hash. Eliminar duplicados entre a lo sumo M raíces requiere O(M) en promedio o hasta O(M²) con sondeos lineales. Python básico también inserta en un conjunto hasta dos índices de caja por pieza mal colocada. Esto añade O(MN) en promedio o hasta O(M²N) con sondeos lineales. Para las otras tres versiones con tablas hash la cota conservadora total es O(MN log M + M²).

Detalles a tener en cuenta:

- las cajas ya correctas no forman grupo y no hace falta visitarlas;
- la primera colocación de la mano es gratis, de ahí el `− 1`;
- sin piezas mal colocadas la respuesta es 0, no `−1`.

La fórmula se comprobó con una búsqueda en anchura sobre el estado
completo (el contenido de cada caja y la posición de la mano) en 150
mosaicos diminutos; las pruebas grandes se comprobaron con la fórmula
calculada aparte.

## Soluciones optimizadas

Go usa un arreglo de enteros de 16 bits con signo para las componentes activas. Cero indica una caja inactiva, un valor negativo codifica el tamaño negado en la raíz y uno positivo apunta al padre. Al activar una caja se suma un grupo y al unir dos raíces se resta uno. La unión por tamaño y la reducción del camino a la mitad dan tiempo amortizado O(MN α(M)) y espacio O(M) para los conjuntos.

Estas diferencias se observan al comparar los registros de las tablas con las versiones básicas. Un solo intervalo del reloj no demuestra una aceleración reproducible.

- **Go** — menos tiempo, menos memoria.
- **Java** — menos tiempo, menos memoria.

## Notas por lenguaje

Go lee palabras y analiza enteros. Java usa un lector de bytes y marcas de raíces contadas para evitar objetos de clave. Conserva la unión arbitraria con reducción del camino a la mitad y cuesta O(MN log M) amortizado. Los búferes de entrada de ambos están acotados.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1124_dsu.cpp](1124_dsu.cpp) | G++ 13.2 x64 | dsu | O(M·N·log M) amortized | AC | 0.015 s | 208 KB | 11279302 |
| [1124_dsu.go](1124_dsu.go) | Go 1.14 x64 | dsu | O(M·N·log M) expected amortized | AC | 0.046 s | 1520 KB | 11279303 |
| [1124_dsu.java](1124_dsu.java) | Java 1.8 | dsu | O(M·N·log M) expected amortized | AC | 0.125 s | 480 KB | 11279306 |
| [1124_dsu.py](1124_dsu.py) | Python 3.12 x64 | dsu | O(M·N·log M) expected amortized | AC | 0.078 s | 1860 KB | 11279305 |
| [1124_dsu.rs](1124_dsu.rs) | Rust 1.75 x64 | dsu | O(M·N·log M) expected amortized | AC | 0.015 s | 652 KB | 11279308 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1124_dsu_optimized.go](1124_dsu_optimized.go) | Go 1.14 x64 | dsu | O(M·N·α(M)) | AC | 0.031 s | 972 KB | 11311105 |
| [1124_dsu_optimized.java](1124_dsu_optimized.java) | Java 1.8 | dsu | O(M·N·log M) amortized | AC | 0.093 s | 472 KB | 11325122 |

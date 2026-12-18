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

`M N` y luego `M` líneas de `N` colores: las piezas de cada caja.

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

Se traza una arista dirigida de la caja `b` a la caja `c` por cada pieza
de color `c` que esté en la caja `b ≠ c`. Cada pieza mal colocada necesita
al menos un movimiento que la lleve, y cada movimiento así arregla como
mucho una pieza. Cada caja tiene `N` piezas y debe acabar con `N`, así que
cada caja tiene tantas aristas de entrada como de salida, y cada grupo
conexo de cajas tiene un circuito euleriano: la mano puede seguirlo,
llevando una pieza por cada arista y terminando cada traslado donde
empieza el siguiente. Entre dos grupos la mano necesita un movimiento en
vacío. Así que con `E` piezas mal colocadas en `G` grupos la respuesta es
`E + G − 1`, y 0 si no hay ninguna mal colocada. Una unión de conjuntos
disjuntos sobre las cajas halla los grupos. `O(M·N·log M) amortized`.

Las cinco bases usan path halving con enlaces arbitrarios de raíces.
Para F=O(MN+M) operaciones la cota logarítmica es amortizada, no altura
por find; véase [Tarjan–van Leeuwen](https://doi.org/10.1145/62.2160).
Así O(MN log M) no exige rango/tamaño. Deduplicar raíces añade
O(M log M) con árbol C++ o O(M) esperado con hash. Padres, marcas
y raíces ocupan O(M) palabras; Python/Rust añaden I bytes de entrada
y Python tokens separados. No se conserva la matriz M×N de piezas.

Detalles a tener en cuenta:

- las cajas ya correctas no forman grupo y no hace falta visitarlas;
- la primera colocación de la mano es gratis, de ahí el `− 1`;
- sin piezas mal colocadas la respuesta es 0, no `−1`.

La fórmula se comprobó con una búsqueda en anchura sobre el estado
completo (el contenido de cada caja y la posición de la mano) en 150
mosaicos diminutos; las pruebas grandes se comprobaron con la fórmula
calculada aparte.

## Soluciones optimizadas

`1124_dsu_optimized.java`. Conserva cuenta y path halving sin enlaces
ponderados. Cambia HashSet de raíces por counted[] y StreamTokenizer
por lector de 1024 bytes. Aplica la misma cota amortizada O(MN log M);
O(M²N) era válida pero más holgada por find. Espacio O(M) más búferes
acotados de tokens/entrada. No se atribuye cota inversa de Ackermann
sin heurística de enlace.

Go optimizado además cambia fmt.Fscan por bufio.Scanner/ScanWords y
strconv.Atoi, formateando en un arreglo pequeño. Rust optimizado lee
stdin.lock().bytes() sin String de entrada completo e imprime un entero.
Acompañan sus arreglos compactos activos con unión por tamaño; los
resultados no aíslan el efecto de un cambio individual.

Frente a `1124_dsu.java`: tiempo 0.125 s → 0.093 s; memoria 480 KB → 472 KB.

Go y Rust combinan pertenencia, tamaño y activación de componentes en un vector de 16 bits. Cero indica un nodo sin activar, un valor negativo representa una raíz y el tamaño de su componente, y uno positivo señala al padre. La unión por tamaño con reducción de caminos mantiene el número de componentes activos mientras se leen las bolas mal colocadas.

El envío aceptado en Rust 1.75 x64 tarda 0.046 s frente a 0.015 s de la base y usa 196 KB frente a 652 KB.

La caché exacta confirma bases C++/Python/Rust y las tres optimizadas.
Java simple falla tiempo; Java optimizado cubre por tiempo bajo 1 MiB.
Go simple cumple ambas métricas pequeñas; Go optimizado con 972 KB
solo tiempo. Python simple con 1860 KB cumple ambas ordinarias.
Se conservan bases sin asteriscos, sin copias idénticas ni afirmar
universalmente que todas las bases cumplen ambas métricas.

## Notas por lenguaje

Las notas del 18 de noviembre de 2026 son una instantánea histórica.
Hoy se excluyen tiempos rivales bajo 0.015 s antes de elegir cohorte;
nuestros tiempos menores solo se elevan para comparar. Se conservan
pares Accepted originales y se usa la política común actual.

`1124_dsu_optimized.java`: puesto de tiempo 2/24 y de memoria 1/24 en esta muestra comparable.

La admisión actual usa los [criterios compartidos](../../RATING_CRITERIA.md):
puestos top diez/top 15% o referencia pequeña del compilador exacto
cuando corresponde; bajo 1 MiB solo tiempo. Mejorar 30% o una meta
aparte de primer puesto no da admisión. Se conservan bases significativas
sin asteriscos de objetivos de optimización.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1124_dsu.cpp](1124_dsu.cpp) | G++ 13.2 x64 | dsu | O(M·N·log M) amortized | AC | 0.015 s | 208 KB | 11279302 |
| [1124_dsu.go](1124_dsu.go) | Go 1.14 x64 | dsu | O(M·N·log M) amortized | AC | 0.046 s | 1520 KB | 11279303 |
| [1124_dsu.java](1124_dsu.java) | Java 1.8 | dsu | O(M·N·log M) amortized | AC | 0.125 s | 480 KB | 11279306 |
| [1124_dsu.py](1124_dsu.py) | Python 3.12 x64 | dsu | O(M·N·log M) amortized | AC | 0.078 s | 1860 KB | 11279305 |
| [1124_dsu.rs](1124_dsu.rs) | Rust 1.75 x64 | dsu | O(M·N·log M) amortized | AC | 0.015 s | 652 KB | 11279308 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1124_dsu_optimized.go](1124_dsu_optimized.go) | Go 1.14 x64 | dsu | O(M·N·α(M)) | AC | 0.031 s | 972 KB | 11311105 |
| [1124_dsu_optimized.rs](1124_dsu_optimized.rs) | Rust 1.75 x64 | dsu | O(M·N·α(M)) | AC | 0.046 s | 196 KB | 11310569 |
| [1124_dsu_optimized.java](1124_dsu_optimized.java) | Java 1.8 | dsu | O(M·N·log M) amortized | AC | 0.093 s | 472 KB | 11325122 |

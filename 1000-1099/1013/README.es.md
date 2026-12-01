# 1013. Contar números en base K sin dos ceros seguidos, módulo M

[Timus 1013](https://acm.timus.ru/problem.aspx?space=1&num=1013) · dificultad 198 · matrix

Problema original: la versión más difícil de los [problemas 1009](../1009/README.es.md) y [1012](../1012/README.es.md).

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Cuenta, módulo `M`, los números de `N` dígitos en base `K` (el primer dígito
no es cero) cuyos dígitos no contienen dos ceros seguidos.
`2 ≤ N, K, M ≤ 10^18`.

Límite de tiempo: 0.5 segundos. Límite de memoria: 64 MB.

## Entrada

`N`, `K` y `M`, cada uno en su propia línea.

## Salida

La cantidad módulo `M`.

## Evaluación

Se comparan enteros exactos. Las fuentes nuevas tienen pruebas completas de destino y Accepted propio; las bases publicadas conservan su propio Accepted, sin sustituir medidas del archivo antiguo.

## Ejemplos

### Ejemplo 1

Entrada:

```
5
2
1000
```

Salida:

```
8
```

### Ejemplo 2

Entrada:

```
3
10
7
```

Salida:

```
2
```

## Solución

Las cinco versiones sencillas mantienen los dos estados matriciales.
Tras la primera cifra no nula, `(zero,other)=(0,K−1)`. Al añadir una cifra,
`zero'=other` y `other'=(K−1)(zero+other)`: cero solo sigue a una cifra no
nula, y cualquier prefijo válido admite `K−1` cifras no nulas. Con
`c=(K−1) mod M`, elevar `A=[[0,1],[c,c]]` a `N−1` por exponenciación binaria
y aplicarla a `(0,c)` da los estados finales; su suma módulo `M` es la
respuesta. No hay división modular, incluso con módulos compuestos.

El exponente tiene como máximo 60 bits: `O(log N)` pasos matriciales y un
número constante de residuos. C++/Rust ensanchan a 128 bits: la suma de dos
productos es menor que `2M²≤2·10³⁶<2¹²¹`. Go usa `bits.Mul64` y el resto de
`bits.Div64`; la palabra alta es menor que `M`, cumpliendo la precondición.
Java/Python usan enteros arbitrarios; el coste depende de `log M`, por lo
que un número constante de residuos no implica bits constantes. El texto
de entrada y la representación del exponente se contabilizan aparte.

Solo se simplifica la entrada Rust: obtener tres `u64` de un iterador, sin
crear e indexar un vector. El cálculo matricial y la salida son idénticos.
Tiene un Accepted propio y medidas nuevas; no se llama optimización del
30%. Las otras cuatro bases conservan sus bytes, y se respalda el Rust anterior.

## Notas por lenguaje

Las notas conservan instantáneas históricas del 1–2 de noviembre de 2026.
La admisión vigente de todas las familias sigue los
[criterios compartidos](../../RATING_CRITERIA.md): diez primeros o 15% superior,
sustituidos por la comparación del compilador exacto con 1–10 rivales;
solo tiempo bajo 1024 KB. No existe una meta independiente de primer puesto.
Una muestra vacía no demuestra clasificación numérica y necesita una revisión
de algoritmo registrada, no cobertura automática.

Los filtros históricos de esas instantáneas incluían ID mínimo 10770000
fuera de C++ y las primeras 1000 filas para memoria C++. No son reglas de
admisión vigentes ni filtros de calendario exactos. La auditoría actual usa
el grupo de compiladores registrado y el respaldo del mismo lenguaje,
excluye nuestros envíos y tiempos rivales inferiores a 0.015 s, y aplica
el mínimo temporal solo a nuestro tiempo. Conserva las mediciones
históricas pareadas.

- C++: base didáctica preferida `1013_matrix.cpp`; fuente que cubre `1013_matrix.cpp`; puestos tiempo/memoria 1/2, registros de otros autores 89/89.

- Go: base didáctica preferida `1013_matrix.go`; fuente que cubre `1013_matrix.go`; sin puesto numérico en la muestra histórica vacía, registros de otros autores 0/0.

- Java: base didáctica preferida `1013_matrix.java`; fuente que cubre `1013_dp_math.java`; puestos tiempo/memoria 3/1, registros de otros autores 5/5.

- Python/PyPy: base didáctica preferida `1013_matrix.py`; fuente que cubre `1013_dp_math.py`; puestos tiempo/memoria 26/1, registros de otros autores 43/43.

- Rust: base didáctica preferida `1013_matrix.rs`; fuente que cubre `1013_dp_math.rs`; puestos tiempo/memoria 2/1, registros de otros autores 1/1.

## Soluciones optimizadas

`1013_dp_math_optimized.java`. Mantiene la potencia polinómica exacta con BigInteger módulo X²−cX−c, c=(K−1) mod M. Analiza tres enteros acotados desde un búfer de 1024 bytes, sin reader, tokenizer ni cadenas decimales. No cambian las composiciones ni el residuo; no introduce inversas ni productos de ancho fijo. Es la misma recurrencia con O(log N) pasos modulares; conserva las versiones polinómica legible y matricial didáctica.

Accepted de fuente exacto Java 1.8 #11326963: 0.109 s / 688 KB. Comparación guardada de Java actual, 2026-11-20: tiempo 12/159, memoria 7/159. Al usar menos de 1024 KB, la admisión estricta usa solo tiempo.

- `1013_dp_math_optimized.java`: 0.109 s / 688 KB; base didáctica conservada `1013_matrix.java`: 0.125 s / 1868 KB; cambio de tiempo -12.8%; cambio de memoria -63.2%.

Se conservan las cinco matrices educativas, incluida la simplificación Rust ya aceptada. Sea c=(K-1)mod M y representar aX+b módulo X²-cX-c. Al cuadrar, a'=c*a²+2ab,b'=c*a²+b²; al multiplicar por X, a'=ca+b,b'=ca. Python y Rust recorren N desde el bit mayor, empezando con el polinomio constante 1. Ambas fuentes Java procesan primero el bit menor: mantienen un resultado inicialmente 1 y una potencia inicialmente X, multiplican el resultado por ella si el bit está activo, elevan la potencia al cuadrado y desplazan N a la derecha. Las dos direcciones calculan X^N. La respuesta a*c+b mod M coincide con la recurrencia de dos estados y primer dígito no nulo. No hay división modular: M compuesto y factores comunes son seguros. Rust amplía productos a 128 bits; toda suma previa < 3M²<2^122. Python usa enteros grandes y máscara entera, sin cadena binaria. O(log N) pasos modulares y cantidad constante de residuos de O(log M) bits. Rust usa E/S ABI C acotada sin heap/arranque. La base es la matriz Rust actual de 200 KB, no los 220 KB históricos.

- `1013_dp_math.java`: 0.125 s / 752 KB; base `1013_matrix.java`: 0.125 s / 1868 KB; cambio respecto a la base: tiempo -0.0%, memoria -59.7%.
- `1013_dp_math.py`: 0.109 s / 272 KB; base `1013_matrix.py`: 0.078 s / 400 KB; cambio respecto a la base: tiempo +39.7%, memoria -32.0%.
- `1013_dp_math.rs`: 0.031 s / 44 KB; base `1013_matrix.rs`: 0.031 s / 200 KB; cambio respecto a la base: tiempo -0.0%, memoria -78.0%.

### Nuevas versiones aceptadas

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

`1013_matrix_optimized.rs`. Se mantienen el algoritmo y los tipos enteros. Los tokens decimales se convierten directamente; los negativos se acumulan con su signo para representar también el mínimo entero con signo. No cambian el almacenamiento de entrada ni la complejidad del algoritmo.

Accepted #11328484 (Rust 1.75 x64): **0.015 s / 224 KB**. Comparación archivada: `1013_matrix.rs` (Rust 1.75 x64) — 0.031 s / 200 KB (#11308297).

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1013_matrix.cpp](1013_matrix.cpp) | G++ 13.2 x64 | matrix | O(log N) | AC | 0.015 s | 136 KB | 11278088 |
| [1013_matrix.go](1013_matrix.go) | Go 1.14 x64 | matrix | O(log N) | AC | 0.031 s | 1072 KB | 11278089 |
| [1013_matrix.java](1013_matrix.java) | Java 1.8 | matrix | O(log N) | AC | 0.125 s | 1868 KB | 11278093 |
| [1013_matrix.py](1013_matrix.py) | Python 3.12 x64 | matrix | O(log N) | AC | 0.078 s | 400 KB | 11278091 |
| [1013_matrix.rs](1013_matrix.rs) | Rust 1.75 x64 | matrix | O(log N) | AC | 0.031 s | 200 KB | 11308297 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1013_dp_math_optimized.java](1013_dp_math_optimized.java) | Java 1.8 | dp, math | O(log N) modular steps; O(1) residues | AC | 0.109 s | 688 KB | 11326963 |
| [1013_dp_math.java](1013_dp_math.java) \* | Java 1.8 | dp, math | O(log N) modular steps; O(1) residues | AC | 0.125 s | 752 KB | 11308293 |
| [1013_dp_math.py](1013_dp_math.py) \* | PyPy 3.10 x64 | dp, math | O(log N) modular steps; O(1) residues | AC | 0.109 s | 272 KB | 11309745 |
| [1013_dp_math.rs](1013_dp_math.rs) | Rust 1.75 x64 | dp, math | O(log N) modular steps; O(1) residues | AC | 0.031 s | 44 KB | 11309707 |
| [1013_matrix_optimized.rs](1013_matrix_optimized.rs) | Rust 1.75 x64 | matrix | O(log N) | AC | 0.015 s | 224 KB | 11328484 |

\* Accepted; aún no se alcanza el objetivo de [RATING_CRITERIA.md](../../RATING_CRITERIA.md). Esta versión puede optimizarse más.

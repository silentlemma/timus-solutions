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

Los enteros decimales N, K y M, cada uno en una línea.

## Salida

Imprime el recuento módulo M en decimal.

## Evaluación

Se compara un solo token entero. Se prueban la longitud mínima, un módulo compuesto con factores comunes con K−1 y los valores máximos permitidos.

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

## Soluciones optimizadas

Sean F(0)=1 y F(1)=c. El número termina en una cifra no nula o en una cifra no nula seguida de cero. Así, F(n)=c(F(n−1)+F(n−2)) para n≥2. Java calcula xᴺ módulo x²−cx−c por exponenciación binaria. Sustituir x² por cx+c deja ax+b, que por la recurrencia da aF(1)+bF(0) módulo M. El término cruzado se obtiene multiplicando las sumas de coeficientes y restando los dos productos diagonales. Son O(log N) pasos modulares con cuatro multiplicaciones por composición. Ambas medidas disminuyeron.

Rust conserva la matriz y analiza directamente los dígitos decimales. Usó algo más de memoria y un salto de reloj menos. Una medición así no demuestra una mejora estable.

## Notas por lenguaje

En C++, Go y Python basta la versión matricial básica. Ambos métodos funcionan incluso cuando c es cero porque no requieren inversos.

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
| [1013_matrix_optimized.rs](1013_matrix_optimized.rs) | Rust 1.75 x64 | matrix | O(log N) | AC | 0.015 s | 224 KB | 11328484 |

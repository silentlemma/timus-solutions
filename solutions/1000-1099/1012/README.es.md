# 1012. Contar números en base K sin dos ceros seguidos, con aritmética de precisión arbitraria

[Timus 1012](https://acm.timus.ru/problem.aspx?space=1&num=1012) · dificultad 181 · dp

Problema original: una versión más difícil del [problema 1009](../1009/README.es.md).

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Cuenta los números de `N` dígitos en base `K` (el primer dígito no es cero)
cuyos dígitos no contienen dos ceros seguidos. `2 ≤ K ≤ 10`, `N ≥ 2`,
`N + K ≤ 1800`.

Límite de tiempo: 0.5 segundos. Límite de memoria: 16 MB.

## Entrada

`N` y `K` en notación decimal, cada uno en su propia línea.

## Salida

La cantidad completa en notación decimal, sin tomar módulo.

## Evaluación

La salida se compara token a token; los espacios en blanco extra no importan.

## Ejemplos

### Ejemplo 1

Entrada:

```
4
2
```

Salida:

```
5
```

### Ejemplo 2

Entrada:

```
3
10
```

Salida:

```
891
```

## Solución

La recurrencia es la del [problema 1009](../1009/README.es.md): se cuentan
los prefijos válidos según su último dígito, `zero` terminan en `0` y
`other` en un dígito no nulo:

- `zero' = other`;
- `other' = (zero + other) · (K - 1)`;

empezando con `zero = 0`, `other = K - 1`; la respuesta es `zero + other`
tras `N` dígitos.

Lo que cambia es el tamaño: la respuesta tiene
hasta unas 1 800 cifras decimales, así que hace falta aritmética de
precisión arbitraria. Solo se usan dos operaciones —la suma de dos números
grandes y el producto de un número grande por uno pequeño—, ambas lineales
en la longitud. Un número grande se guarda como un arreglo de «dígitos» en
base `10^9`, el menos significativo primero: un dígito por `K - 1` más el
acarreo cabe en 64 bits. Son `N` pasos de trabajo `O(L)`, donde `L` es la
longitud de la respuesta en bloques: unas `1800 · 200` operaciones.

Solo se guardan los dos valores actuales, así que la memoria es `O(L)`;
la tabla completa de `N` números grandes también cabría, pero no hace falta.

Detalles a tener en cuenta:

- los enteros de 64 bits se desbordan pasadas unas 20 cifras: la solución
  de la versión fácil aquí es incorrecta;
- al imprimir bloques en base `10^9`, todos salvo el más significativo
  deben rellenarse con ceros a la izquierda hasta 9 cifras.

## Soluciones optimizadas

C++, Java y Rust fusionan suma y multiplicación pequeña en un recorrido de dos vectores de 201 bloques en base 10⁹. Se leen ambos valores antes de sobrescribirlos. Con B = 10⁹ y acarreo de hasta 17, el valor intermedio no supera 2(B−1)·9 + 17 = 18B−1, cabe en 64 bits y deja otro acarreo de hasta 17. Todo recuento de prefijos es menor que Kᴺ ≤ 10ᴺ con N < 1800, por lo que bastan incluso 200 bloques. Los vectores fijos evitan asignaciones en cada paso. C++ y Rust ahorran memoria con el mismo tiempo, Java mejora ambas medidas.

## Notas por lenguaje

Go usa math/big, Python enteros nativos y Java básico BigInteger. C++ y Rust básicos amplían sus vectores. O(N·L) cubre el cálculo con L bloques e incluso conversión decimal cuadrática porque L = O(N). Los enteros dinámicos requieren O(L) de memoria activa y los vectores fijos reservan toda su capacidad. Se suma O(I) al retener I bytes de entrada.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1012_dp.cpp](1012_dp.cpp) | G++ 13.2 x64 | dp | O(N·L), L = length of the answer | AC | 0.015 s | 268 KB | 11278066 |
| [1012_dp.go](1012_dp.go) | Go 1.14 x64 | dp | O(N·L), L = length of the answer | AC | 0.015 s | 2056 KB | 11278067 |
| [1012_dp.java](1012_dp.java) | Java 1.8 | dp | O(N·L), L = length of the answer | AC | 0.125 s | 3860 KB | 11278076 |
| [1012_dp.py](1012_dp.py) | Python 3.12 x64 | dp | O(N·L), L = length of the answer | AC | 0.062 s | 340 KB | 11278071 |
| [1012_dp.rs](1012_dp.rs) | Rust 1.75 x64 | dp | O(N·L), L = length of the answer | AC | 0.015 s | 520 KB | 11278084 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1012_dp_optimized.cpp](1012_dp_optimized.cpp) | G++ 13.2 x64 | dp | O(N·L), L = length of the answer | AC | 0.015 s | 112 KB | 11307305 |
| [1012_dp_optimized.java](1012_dp_optimized.java) | Java 1.8 | dp | O(N·L), L = length of the answer | AC | 0.093 s | 424 KB | 11307307 |
| [1012_dp_optimized.rs](1012_dp_optimized.rs) | Rust 1.75 x64 | dp | O(N·L), L = length of the answer | AC | 0.015 s | 216 KB | 11307310 |

# 1335. Un divisor entre cuadrados consecutivos

[Timus 1335](https://acm.timus.ru/problem.aspx?space=1&num=1335) · dificultad 182 · math

Problema original de Den Raskovalov, del Décimo Campeonato por Equipos de Programación para Escolares de la Región de Sverdlovsk, 16 de octubre de 2004.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Dado N, 2 ≤ N ≤ 30 000, hay que hallar tres números enteros distintos A,
B y C entre N² y (N + 1)², ambos incluidos, tales que A² + B² sea
divisible por C, o imprimir `No solution` si no los hay. Se acepta
cualquier terna así.

Límite de tiempo: 0,5 segundos. Límite de memoria: 64 MB.

## Entrada

Un entero N (2 ≤ N ≤ 30000).

## Salida

A, B y C, o `No solution`.

## Comprobación

El comprobador del repositorio exige tres enteros distintos A,B,C en [N²,(N+1)²] y verifica (A²+B²) mod C=0. Siempre existe una terna; No solution no se acepta.

## Ejemplos

### Ejemplo 1

Entrada:

```
5
```

Salida:

```
25 31 26
```

### Ejemplo 2

Entrada:

```
2026
```

Salida:

```
4104676 4106703 4104677
```

## Solución

Toma C = N²+1, A = N² y B = C+N. Módulo C se cumple A ≡ −1 y B ≡ N, así que A²+B² ≡ 1+N² ≡ 0. Como N² = A < C < B < (N+1)², siempre hay solución. El mayor valor emitido es 900030001. Solo el verificador necesita la suma de cuadrados, que puede superar 32 bits pero cabe en 64 bits con signo. La prueba comprueba la identidad para cada N válido.

## Soluciones optimizadas

Go analiza los bytes y añade cifras a un búfer reutilizable. Java usa búferes de bytes fijos y convierte directamente los tres enteros. Rust usa funciones de C y un pequeño vector de dígitos. Las tres variantes reducen tiempo y memoria.

## Notas por lenguaje

Con estas cotas la aritmética y el estado numérico son O(1). Leer I bytes cuesta O(I) y conservar toda la entrada añade O(I) de espacio. En C++ y Python basta la fórmula básica.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1335_math.cpp](1335_math.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 128 KB | 11285027 |
| [1335_math.go](1335_math.go) | Go 1.14 x64 | math | O(1) | AC | 0.031 s | 1064 KB | 11285028 |
| [1335_math.java](1335_math.java) | Java 1.8 | math | O(1) | AC | 0.125 s | 1612 KB | 11285030 |
| [1335_math.py](1335_math.py) | Python 3.12 x64 | math | O(1) | AC | 0.078 s | 392 KB | 11285029 |
| [1335_math.rs](1335_math.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.046 s | 244 KB | 11285032 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1335_math_optimized.java](1335_math_optimized.java) | Java 1.8 | math | O(1) | AC | 0.093 s | 356 KB | 11327452 |
| [1335_math_optimized.rs](1335_math_optimized.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.015 s | 56 KB | 11325094 |
| [1335_math_parsing_optimized.go](1335_math_parsing_optimized.go) | Go 1.14 x64 | math, parsing | O(1) | AC | 0.015 s | 908 KB | 11328885 |

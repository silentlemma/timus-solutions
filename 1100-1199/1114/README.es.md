# 1114. Distribución de bolas en cajas

[Timus 1114](https://acm.timus.ru/problem.aspx?space=1&num=1114) · dificultad 194 · combinatorics, math

Problema original de la primera competición de selección del equipo búlgaro para la IOI.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Hay `N` cajas en fila (`1 ≤ N ≤ 20`), `A` bolas rojas idénticas y `B`
bolas azules idénticas (`0 ≤ A, B ≤ 15`). En cada caja puede ir cualquier
número de bolas de cualquier color, las cajas pueden quedar vacías y las
bolas pueden quedar sin usar. Cuenta las distintas colocaciones.

Límite de tiempo: 0,6 segundos. Límite de memoria: 64 MB.

## Entrada

`N A B` en una línea.

## Salida

El número de colocaciones.

## Evaluación

Se compara un único token entero. Se prueban la ausencia de bolas, una sola caja, cantidades desiguales y el producto máximo, que excede el rango de 64 bits con signo.

## Ejemplos

### Ejemplo 1

Entrada:

```
3 2 1
```

Salida:

```
40
```

## Solución

Los colores son independientes. Una distribución de hasta `A` bolas
rojas en `N` cajas distintas se extiende de forma única a exactamente `A`
bolas en `N + 1` cajas, poniendo las no usadas en la extra. A la inversa,
se elimina esa caja. Por estrellas y barras hay `C(N + A,N)` formas;
la independencia da `C(N + A,N) × C(N + B,N)`.

Las bases legibles C++, Go, Java y Rust construyen Pascal con `TOP = 40`
y consultan dos valores: tiempo y espacio `O(TOP²)`, con índices necesarios
de hasta 35. Python llama dos veces a `math.comb`, sin tabla. Como los
límites son fijos, todas son `O(1)` respecto al tamaño permitido.
Se conservan las cinco fuentes Accepted originales.

Los coeficientes consultados no superan `C(35,15) = 3247943160 < 2^32`;
esto no afirma que toda la tabla Pascal mayor quepa en 32 bits. El máximo
`10549134770590785600` supera 64 bits con signo, pero es menor que `2^64`.
C++, Go y Rust usan producto sin signo; Java guarda los 64 bits bajos
y los imprime con `Long.toUnsignedString`. Los enteros Python no están
limitados a una palabra de máquina.

## Soluciones optimizadas

Sea m la cantidad disponible de un color. Java toma k=m y r=N. Go usa la simetría con k=min(N,m) y r=N+m−k. Se empieza en 1. En el paso i se multiplica por r+i y se divide por i para obtener C(r+i,i), de modo que la división es exacta. Tras k pasos se obtiene C(N+m,m). Antes de dividir, el producto no supera 15·C(35,15) y cabe en 64 bits con signo. Ambas versiones requieren O(A+B+1) operaciones aritméticas y O(1) palabras de trabajo.

## Notas por lenguaje

Go lee los I bytes y los separa en campos, con O(I) espacio para la entrada. Java procesa directamente tres enteros ASCII del flujo e imprime una cadena decimal sin signo. Evita Scanner a cambio de implementar el análisis manualmente. Ambas versiones compactas prescinden del triángulo de Pascal. Go reduce la memoria medida con el mismo tiempo. En los otros tres lenguajes basta la versión básica. Java registra menos tiempo y menos memoria que su versión básica.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1114_combinatorics.cpp](1114_combinatorics.cpp) | G++ 13.2 x64 | combinatorics | O(TOP^2) | AC | 0.001 s | 124 KB | 11331140 |
| [1114_combinatorics.go](1114_combinatorics.go) | Go 1.14 x64 | combinatorics | O(TOP^2) | AC | 0.031 s | 1108 KB | 11331011 |
| [1114_combinatorics.java](1114_combinatorics.java) | Java 1.8 | combinatorics | O(TOP^2) | AC | 0.125 s | 1624 KB | 11331045 |
| [1114_combinatorics.py](1114_combinatorics.py) | Python 3.12 x64 | combinatorics | O(1) under fixed bounds | AC | 0.078 s | 372 KB | 11279224 |
| [1114_combinatorics.rs](1114_combinatorics.rs) | Rust 1.75 x64 | combinatorics | O(TOP^2) | AC | 0.015 s | 216 KB | 11331108 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1114_combinatorics_optimized.go](1114_combinatorics_optimized.go) | Go 1.14 x64 | combinatorics | O(I+A+B) time; O(I) space | AC | 0.031 s | 912 KB | 11341569 |
| [1114_combinatorics_math_optimized.java](1114_combinatorics_math_optimized.java) | Java 1.8 | combinatorics, math | O(A+B) exact coefficient steps; bounded storage | AC | 0.093 s | 368 KB | 11341590 |

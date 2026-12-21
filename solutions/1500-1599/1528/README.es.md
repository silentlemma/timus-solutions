# 1528. Sucesión

[Timus 1528](https://acm.timus.ru/problem.aspx?space=1&num=1528) · dificultad 272 · math

Problema original de Dmitry Gozman, del Dmitry Gozman Contest 1 en el campus de invierno de Petrozavodsk, enero de 2007.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Con f(1) = g(1) = 1, f(n) = 1 + f(1)g(1) + … + f(n − 1)g(n − 1) y
g(n) = 1 + 2g(1) + … + 2g(n − 1) − g(n − 1)². Para hasta 5000 casos
(1 ≤ n ≤ 10000, 2 ≤ p ≤ 2·10⁹) hay que escribir f(n) mod p.

Límite de tiempo: 3 segundos. Límite de memoria: 64 MB.

## Entrada

Pares n y p, uno por línea, terminados en 0 0.

## Salida

f(n) mod p para cada caso.

## Evaluación

Las pruebas normalizan los saltos de línea y quitan los espacios en blanco finales antes de comparar la salida completa. Emita un residuo decimal por consulta en orden, sin respuesta al terminador `0 0`. Blancos iniciales, saltos internos y tokens adicionales son significativos.

## Ejemplos

### Ejemplo 1

Entrada:

```
3 5
6 11
8 16
0 0
```

Salida:

```
1
5
0
```

## Solución

Por inducción, g(n)=n. Al sustituir g(i)=i se obtiene 1+(n−1)n−(n−1)²=n. Restando las recurrencias de f para dos índices consecutivos se obtiene f(n)=n·f(n−1), por lo que f(n)=n!. Si n≥p, el resultado es cero porque p es un factor, incluso si p no es primo. Si n<p, las versiones básicas en C++, Go, Java y Rust multiplican los factores módulo p. Se requieren O(n) operaciones de ancho fijo por consulta y O(Σn) en total. Las versiones optimizadas agrupan factores por parejas para calcular menos restos. El mayor producto intermedio es inferior a (2·10⁹)·10000²=2·10¹⁷ y cabe en un entero de 64 bits con signo. Python reutiliza factoriales exactos guardados a intervalos regulares.

En Python, multiplicar enteros grandes no cuesta O(1). Sea N el límite de precálculo, Q el número de consultas y D(x) el número de palabras de tamaño fijo de x!. Se cumple D(x)=O(x log x). Escribimos D=D(N). Cada factor y cada módulo caben en un número acotado de palabras. La versión básica siempre precalcula hasta N=10000 y guarda un factorial cada B=100 pasos. Usa como máximo O(N·D) operaciones y O((N/B+1)·D) palabras. Si n < p, el factorial guardado (B⌊n/B⌋)! ocupa como máximo D(n) palabras. Se reduce ese factorial módulo p y se realizan menos de B multiplicaciones modulares, con coste O(D(n)+B).

La versión optimizada usa B=256 y toma como N el mayor n consultado con n<p, o cero si no hay ninguno. El producto de cada bloque ocupa O(B) palabras. Con la multiplicación clásica se necesitan O(B²) operaciones para formarlo y O(B·D) para multiplicarlo por el factorial acumulado. El precálculo cuesta O(N·(D+B)) en total. La multiplicación rápida puede mejorar esta cota. Cada consulta cuesta como máximo O(D(n)+B²), incluido el cálculo del sufijo si falta en la caché de 64 entradas. Se comprueba la clave n antes de reutilizar cada entrada. Los datos aritméticos ocupan O((N/B+1)·D + D + 64B) palabras. Ambas versiones de Python usan además O(Q) espacio para consultas o respuestas y O(I) para los I bytes de entrada y sus tokens. La salida ocupa O(Q) caracteres porque p está acotado. C++, Go, Java y Rust usan O(1) variables numéricas. Ambas versiones de Java acumulan O(Q) caracteres de salida. Rust básico guarda las consultas y la salida, mientras que Rust optimizado retiene O(I) bytes de entrada y escribe los resultados a medida que los calcula. C++ y Go usan búferes de tamaño acotado.

Detalles a tener en cuenta:

- las fórmulas parecen pesadas, pero g(n) = n y f(n) = n! (todas las
  pruebas);
- n ≥ p da 0 directamente (prueba 02, gen3);
- p llega a 2·10⁹, así que los productos necesitan 64 bits (prueba 03,
  gen1);
- un primo p justo por encima de n es una buena prueba: el teorema de
  Wilson da (p − 1)! ≡ −1 (prueba 05).

## Soluciones optimizadas

Agrupar factores consecutivos ahorra un cálculo del resto por pareja. Un resto nulo ya no cambia. Python corta el producto en el último múltiplo de 256 y combina el factorial guardado y el sufijo corto módulo p.

Estas diferencias se observan al comparar los registros de las tablas con las versiones básicas. Un solo intervalo del reloj no demuestra una aceleración reproducible.

- **C++** — menos tiempo, menos memoria.
- **Go** — menos tiempo, menos memoria.
- **Java** — menos tiempo, menos memoria.
- **Python** — mismo tiempo, menos memoria.
- **Rust** — menos tiempo, menos memoria.

## Notas por lenguaje

C++, Go, Java y Rust usan productos de 64 bits. La caché de Python guarda productos exactos del sufijo en 64 posiciones con clave n. Cambiar de módulo permite reutilizarlos. Una colisión solo obliga a recalcular el producto.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1528_math.cpp](1528_math.cpp) | G++ 13.2 x64 | math | O(n) per case | AC | 0.328 s | 132 KB | 11287420 |
| [1528_math.go](1528_math.go) | Go 1.14 x64 | math | O(n) per case | AC | 0.343 s | 1224 KB | 11287421 |
| [1528_math.java](1528_math.java) | Java 1.8 | math | O(n) per case | AC | 0.609 s | 904 KB | 11287423 |
| [1528_math.py](1528_math.py) | Python 3.12 x64 | math | pre O(N*D); query O(D(n)+B), B=100 | AC | 0.359 s | 17900 KB | 11287422 |
| [1528_math.rs](1528_math.rs) | Rust 1.75 x64 | math | O(n) per case | AC | 0.250 s | 520 KB | 11287424 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1528_math_optimized.cpp](1528_math_optimized.cpp) | G++ 13.2 x64 | math | O(sum N) | AC | 0.203 s | 112 KB | 11309294 |
| [1528_math_optimized.go](1528_math_optimized.go) | Go 1.14 x64 | math | O(sum N) | AC | 0.218 s | 916 KB | 11309296 |
| [1528_math_optimized.java](1528_math_optimized.java) | Java 1.8 | math | O(sum N) | AC | 0.375 s | 840 KB | 11309295 |
| [1528_math_optimized.py](1528_math_optimized.py) | Python 3.12 x64 | math | pre O(N*(D+B)); query O(D(n)+B^2), B=256 | AC | 0.359 s | 1388 KB | 11309298 |
| [1528_math_optimized.rs](1528_math_optimized.rs) | Rust 1.75 x64 | math | O(sum N) | AC | 0.156 s | 444 KB | 11309297 |

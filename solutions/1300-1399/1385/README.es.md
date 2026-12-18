# 1385. Contar números divisibles por sus dos mitades

[Timus 1385](https://acm.timus.ru/problem.aspx?space=1&num=1385) · dificultad 247 · math

Problema original de Alexander Ipatov, del campus de entrenamiento de verano de Petrozavodsk, agosto de 2005.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un número de 2N cifras sin cero inicial es interesante si es divisible
tanto por el número formado por sus primeras N cifras como por el
formado por sus últimas N cifras. Hay que contar los números
interesantes de 2N cifras, 1 ≤ N ≤ 10 000.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

El número N.

## Salida

La cantidad.

## Evaluación

Se comparan los elementos de la respuesta en orden, sin distinguir diferencias en los espacios en blanco.

## Ejemplos

### Ejemplo 1

Entrada:

```
2
```

Salida:

```
155
```

Para N = 2, el segundo bloque puede ser el primero multiplicado por 1, 2, 4 o 5. Los intervalos correspondientes del primer bloque son 10–99, 10–49, 10–24 y 10–19. Sus tamaños suman 90 + 40 + 15 + 10 = 155.

## Solución

Escribir `A*M+B`, con `M=10^N`, `M/10≤A<M` y `0≤B<M`. El segundo bloque
puede tener ceros iniciales, pero debe ser distinto de cero para dividir
el número. La divisibilidad por A implica `B=k*A`, `1≤k≤9`. Entonces
`k*A | A*M+B` equivale a `k | M`. Cada k válido permite
`A=M/10..M/k−1`, es decir `M/k−M/10` opciones. Las opciones de distintos k
son disjuntas y se suman.

Go, Java y Python didácticos calculan M con sus enteros grandes estándar,
prueban k=1..9 y dividen exactamente. Usan `O(N)` dígitos; una cota
conservadora de aritmética y conversión decimal es `O(N²)`. Python desactiva
el límite predeterminado de dígitos para admitir todo N legal. El resultado
no cabe en enteros de ancho fijo. Se conservan las fórmulas anteriores;
C++ y Rust usan la forma cerrada demostrada porque sus bibliotecas estándar
no tienen un tipo equivalente de precisión arbitraria.

## Soluciones optimizadas

Para N = 1, 2 y 3 las sumas son 14, 155 y 1575. Desde N = 3 los divisores menores que diez son siempre 1, 2, 4, 5 y 8. Cada cifra adicional multiplica cada término por diez. Para N ≥ 3 se escribe 1575 seguido de N − 3 ceros. Las versiones optimizadas de C++, Go, Java y Rust calculan el prefijo para min(N, 3) y emiten el sufijo con búferes fijos en O(N) tiempo y O(1) espacio adicional. El prefijo tiene min(N, 3) + 1 cifras, así que Java puede rellenarlo desde el final.

## Notas por lenguaje

Go, Java y Python también incluyen el cálculo directo con enteros grandes. Python levanta el límite de conversión para ese cálculo y usa O(N) espacio al construir la cadena con la fórmula corta. En Rust se revisó el algoritmo por falta de envíos comparables.

En los registros las fórmulas de Java y Python igualan los mejores tiempos básicos con menos memoria. Java reutiliza el arreglo de entrada para la salida. C++ y Rust emiten los ceros sin reservar el sufijo completo y ahorran memoria a igual tiempo. Go mejora ambas medidas.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1385_math.cpp](1385_math.cpp) | G++ 13.2 x64 | math | O(N) output time; O(N) string space | AC | 0.015 s | 372 KB | 11285827 |
| [1385_math_number_theory.go](1385_math_number_theory.go) | Go 1.14 x64 | math, number_theory | O(N^2) conservative arithmetic/conversion; O(N) digits | AC | 0.031 s | 1428 KB | 11308776 |
| [1385_math_number_theory.java](1385_math_number_theory.java) | Java 1.8 | math, number_theory | O(N^2) conservative arithmetic/conversion; O(N) digits | AC | 0.078 s | 1388 KB | 11308767 |
| [1385_math_number_theory.py](1385_math_number_theory.py) | Python 3.12 x64 | math, number_theory | O(N^2) conservative arithmetic/conversion; O(N) digits | AC | 0.078 s | 608 KB | 11308764 |
| [1385_math.rs](1385_math.rs) | Rust 1.75 x64 | math | O(N) output time; O(N) string space | AC | 0.015 s | 224 KB | 11285843 |
| [1385_math.go](1385_math.go) | Go 1.14 x64 | math | O(N) output time; O(N) string space | AC | 0.031 s | 1116 KB | 11285831 |
| [1385_math.java](1385_math.java) | Java 1.8 | math | O(N) output time; O(N) string space | AC | 0.109 s | 1648 KB | 11285839 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1385_math_optimized.py](1385_math_optimized.py) | Python 3.12 x64 | math | O(N) output time; O(N) string space | AC | 0.078 s | 392 KB | 11285836 |
| [1385_math_optimized.cpp](1385_math_optimized.cpp) | G++ 13.2 x64 | math | O(N) output time; O(1) auxiliary space | AC | 0.015 s | 120 KB | 11308752 |
| [1385_math_optimized.java](1385_math_optimized.java) | Java 1.8 | math | O(N) output time; O(1) auxiliary space | AC | 0.078 s | 340 KB | 11341963 |
| [1385_math_optimized.go](1385_math_optimized.go) | Go 1.14 x64 | math | O(N) time; O(1) space | AC | 0.015 s | 280 KB | 11328274 |
| [1385_math_optimized.rs](1385_math_optimized.rs) | Rust 1.75 x64 | math | O(N) | AC | 0.015 s | 52 KB | 11342360 |

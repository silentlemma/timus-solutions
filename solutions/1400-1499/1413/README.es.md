# 1413. Desplazamiento con un teclado de ocho direcciones

[Timus 1413](https://acm.timus.ru/problem.aspx?space=1&num=1413) · dificultad 180 · simulation

Problema original de Stanislav Vasiliev, del Campeonato de la Universidad Estatal de los Urales, 29 de octubre de 2005.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Desde el origen, sigue las direcciones del teclado numérico, con 8 hacia el norte y 6 hacia el este. Cada paso mide un metro, también en diagonal. La tecla 5 no desplaza. Calcula el desplazamiento hasta el primer 0 o el fin de la entrada.

Límite de tiempo: 0,5 segundos. Límite de memoria: 64 MB.

## Entrada

Una secuencia de hasta 10⁶ dígitos del 0 al 9.

## Salida

Imprime los desplazamientos X Y al este y al norte en metros con error absoluto o relativo de hasta 10⁻¹⁰.

## Evaluación

El verificador cuenta las teclas opuestas hasta el primer 0 y calcula ambas coordenadas con 50 dígitos decimales. Exige dos números decimales finitos y comprueba cada error con el límite 10⁻¹⁰ · max(1, |valor esperado|).

## Ejemplos

### Ejemplo 1

Entrada:

```
69520444
```

Salida:

```
1.70710678118655 -0.29289321881345
```

## Solución

Cuenta los comandos anteriores al primer 0. En cada eje, s es el número con signo de pasos rectos y d el de diagonales. Cada diagonal aporta 1/√2 en magnitud, de modo que z = s + d/√2. Los contadores enteros evitan redondear cada paso. En el ejemplo se procesan 6, 9, 5 y 2 y se ignoran los comandos tras el cero.

En binary64 el error del coeficiente es inferior a 5·10⁻¹⁷. Con la multiplicación queda por debajo de 1,3·10⁻¹⁶·|d| para d ≠ 0. Si |z| ≤ 2, la cancelación y |s|+|d| ≤ 10⁶ implican |d| ≤ (10⁶+2)/(1+1/√2) < 585789. Incluso tras sumar e imprimir 14 decimales, el error absoluto es menor que 7,7·10⁻¹¹. Si |z| > 2, la tolerancia relativa cubre el error del producto de hasta 1,3·10⁻¹⁰ y el redondeo. Diez decimales pueden fallar en gen5.

## Soluciones optimizadas

Las versiones compactas cuentan en bloques fijos. Python cuenta cada dígito en la parte útil del bloque. Java usa floor(10¹⁸/√2) = 707106781186547524 y divide el coeficiente en dos partes de base 10⁹ para que los productos quepan en long. La división hacia abajo maneja los préstamos en coordenadas negativas. El error tras un millón de pasos es menor que 10⁻¹². Imprime 18 decimales.

## Notas por lenguaje

Para n bytes el peor tiempo es O(n). Las versiones básicas pueden guardar un campo, una línea o toda la entrada y usan O(n) de espacio. Las versiones por bloques usan O(1).

Las mediciones mejoran tanto en tiempo como en memoria en Java y Python. Con la resolución efectiva del cronómetro, las variantes en C++, Go y Rust ahorran memoria con el mismo tiempo. En esta comparación los tiempos inferiores a 0,015 s se cuentan como 0,015 s.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1413_simulation.cpp](1413_simulation.cpp) | G++ 13.2 x64 | simulation | O(n) | AC | 0.015 s | 1836 KB | 11341377 |
| [1413_simulation.go](1413_simulation.go) | Go 1.14 x64 | simulation | O(n) | AC | 0.015 s | 3184 KB | 11341379 |
| [1413_simulation.java](1413_simulation.java) | Java 1.8 | simulation | O(n) | AC | 0.109 s | 5756 KB | 11341380 |
| [1413_simulation.py](1413_simulation.py) | Python 3.12 x64 | simulation | O(n) | AC | 0.078 s | 3032 KB | 11341383 |
| [1413_simulation.rs](1413_simulation.rs) | Rust 1.75 x64 | simulation | O(n) | AC | 0.015 s | 2132 KB | 11341384 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1413_simulation_optimized.go](1413_simulation_optimized.go) | Go 1.14 x64 | simulation | O(n) | AC | 0.015 s | 1016 KB | 11341422 |
| [1413_simulation_optimized.java](1413_simulation_optimized.java) | Java 1.8 | simulation | O(I) time; O(1) auxiliary space | AC | 0.093 s | 376 KB | 11327528 |
| [1413_simulation_optimized.py](1413_simulation_optimized.py) | Python 3.12 x64 | simulation | O(n) | AC | 0.062 s | 540 KB | 11341391 |
| [1413_simulation_optimized.rs](1413_simulation_optimized.rs) | Rust 1.75 x64 | simulation | O(n) | AC | 0.015 s | 240 KB | 11341430 |
| [1413_simulation_optimized.cpp](1413_simulation_optimized.cpp) | G++ 13.2 x64 | simulation | O(n) | AC | 0.001 s | 96 KB | 11341385 |

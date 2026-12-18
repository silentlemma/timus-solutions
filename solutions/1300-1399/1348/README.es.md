# 1348. Ampliar un disco para alcanzar y cubrir un segmento

[Timus 1348](https://acm.timus.ru/problem.aspx?space=1&num=1348) · dificultad 177 · geometry

Problema original de Pavel Egorov, del Campeonato Escolar, marzo de 2005.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Dado un disco cerrado de centro C y radio L, calcula el aumento mínimo del radio para intersecar el segmento AB y el mínimo para contenerlo entero. Los siete valores son enteros, L ≥ 0 y cada coordenada tiene valor absoluto a lo sumo 10000.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

Lee siete enteros Ax, Ay, Bx, By, Cx, Cy y L separados por espacios o saltos de línea.

## Salida

Imprime los aumentos para intersección y cobertura total en ese orden, uno por línea con dos decimales.

## Evaluación

Las pruebas comparan el texto tras normalizar los saltos de línea y eliminar los espacios en blanco finales. Una prueba independiente recalcula los casos fijos con raíces cuadradas decimales. En el caso 12 el primer incremento es apenas inferior a 0,375. Redondear antes las coordenadas de la proyección puede dar 0,38 en vez de 0,37.

## Ejemplos

### Ejemplo 1

Entrada:

```
1 6 9 6
5 3 1
```

Salida:

```
2.00
4.00
```

## Solución

Proyecta C sobre AB con t = (C−A)·(B−A)/|B−A|² limitado a [0,1]. Si A = B, toma t = 0. Para la intersección usa la distancia a A+t(B−A) y para la cobertura la mayor distancia a los extremos. Para cada distancia d el aumento es max(0,d−L). En el ejemplo las distancias son 3 y 5, así que al radio 1 se añaden 2 o 4.

El cuadrado de la distancia es una función cuadrática convexa de t. Solo se usa la perpendicular si la proyección cae estrictamente en el interior. Su longitud al cuadrado es P/Q = cross(B−A,C−A)² / |B−A|². En otro caso se toma la menor distancia al cuadrado a los extremos, con Q = 1. Esto incluye el segmento puntual. El máximo siempre se alcanza en un extremo.

Como L es entero, primero se redondea d a centésimas, se resta 100L y se fija un mínimo de cero. Antes de restar se alcanzan al menos j centésimas para un entero positivo j si y solo si (2j−1)² ≤ floor(40000P/Q). Se busca por bisección el mayor j válido menor que 3000000, o cero si no existe. Python cuenta los umbrales impares mediante la raíz cuadrada entera. Las demás versiones separan el cociente y el resto de dividir P por Q antes de escalar. El valor absoluto del producto vectorial no supera 8·10⁸, así que P cabe en 64 bits con signo. Tanto el cociente como el resto son como máximo 8·10⁸ y se pueden multiplicar por 40000.

## Soluciones optimizadas

C++ y Rust usan las funciones de entrada y salida de C. Acumulan dígitos de L solo hasta alcanzar un valor que cubra todo el cuadrado de coordenadas, sin guardar el texto del número. Java sustituye Scanner por un lector de bytes con búfer y pasa el radio completo a Double.parseDouble.

## Notas por lenguaje

Todas las distancias son como máximo 20000√2. Un radio de 30000 o más da dos ceros. Incluso si un entero muy largo se convierte en infinito positivo, es seguro acotarlo antes de convertirlo a entero. Los casos 09–11 cubren radios grandes. Leer k caracteres cuesta O(k) tiempo en el peor caso. La geometría usa espacio constante y un número acotado de pasos. Guardar la entrada puede ocupar O(k) espacio. La lectura directa en C usa un número constante de variables más los búferes de la biblioteca.

La versión de Java con búfer imprime por separado la parte entera y las dos cifras decimales. Las mediciones mejoran tanto en tiempo como en memoria en C++ y Java. Con la resolución efectiva del cronómetro, las variantes en Rust ahorran memoria con el mismo tiempo.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1348_geometry.cpp](1348_geometry.cpp) | G++ 13.2 x64 | geometry | O(k) | AC | 0.031 s | 388 KB | 11341438 |
| [1348_geometry.go](1348_geometry.go) | Go 1.14 x64 | geometry | O(k) | AC | 0.031 s | 1072 KB | 11341398 |
| [1348_geometry.java](1348_geometry.java) | Java 1.8 | geometry | O(k) | AC | 0.14 s | 1760 KB | 11341439 |
| [1348_geometry.py](1348_geometry.py) | Python 3.12 x64 | geometry | O(k) | AC | 0.062 s | 580 KB | 11341444 |
| [1348_geometry.rs](1348_geometry.rs) | Rust 1.75 x64 | geometry | O(k) | AC | 0.015 s | 248 KB | 11341448 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1348_geometry_optimized.cpp](1348_geometry_optimized.cpp) | G++ 13.2 x64 | geometry | O(k) | AC | 0.015 s | 116 KB | 11341460 |
| [1348_geometry_optimized.java](1348_geometry_optimized.java) | Java 1.8 | geometry | O(k) | AC | 0.093 s | 580 KB | 11341458 |
| [1348_geometry_optimized.rs](1348_geometry_optimized.rs) | Rust 1.75 x64 | geometry | O(k) | AC | 0.015 s | 88 KB | 11341464 |

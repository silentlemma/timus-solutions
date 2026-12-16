# 1656. Ordenar alturas con máximos en el centro de cada fila y columna

[Timus 1656](https://acm.timus.ru/problem.aspx?space=1&num=1656) · dificultad 206 · constructive

Problema original de Vladimir Yakovlev (idea de Magaz Asanov), del cuarto de final de la subregión oriental del NEERC 2008.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Hay que colocar n² soldados de alturas dadas en un cuadrado de n × n de
modo que en cada fila y cada columna el más alto esté en el medio y las
alturas no crezcan del medio hacia ningún extremo.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

La primera línea contiene entero impar n, 3≤n≤9. Cada una de las n² líneas siguientes da una altura entera entre 170 y 200 inclusive. Se permiten alturas repetidas.

## Salida

El cuadrado, n filas de n alturas. Se acepta cualquier disposición
válida.

## Evaluación

El repositorio usa `judging: checker`: acepta cualquier disposición con multiconjunto exacto e igualdades/desigualdades exigidas por filas y columnas. Divide en exactamente n² tokens enteros solo de dígitos y los agrupa por filas, sin exigir saltos reales. Int admite ceros iniciales, pero la prueba de dígitos rechaza signos más/menos y puntos. Falla salida vacía, extra, incompleta o con alturas cambiadas. Se admiten iguales y espejos no simétricos: cada lado por separado nunca aumenta al alejarse del centro de su fila/columna. Ignora el argumento de referencia. Se muestra una disposición.

## Ejemplos

### Ejemplo 1

Entrada:

```
3
178
170
177
171
176
172
175
173
174
```

Salida:

```
173 177 172
176 178 175
171 174 170
```

## Solución

Se ordenan las casillas por el par (menor, mayor) de sus distancias a la
fila central y a la columna central, y los soldados más altos van a los
rangos más bajos. En una fila a distancia a del centro, una casilla a
distancia b tiene rango (b, a) mientras b < a y (a, b) desde ahí: de
cualquier modo el rango crece con b, así que a cada lado del medio las
alturas no aumentan hacia fuera. Las columnas, igual por simetría. Las
casillas de igual rango son imágenes especulares y nunca quedan del mismo
lado de una misma línea. `O(n² log n)`; ordenación estable de Go: `O(n² log² n)`.

Detalles a tener en cuenta:

- «no crecer hacia los extremos» permite alturas iguales (prueba 02);
- hay muchas disposiciones válidas, así que un verificador comprueba las
  reglas y el conjunto de alturas.

El verificador compara las listas de alturas ordenadas con sus repeticiones y los valores adyacentes a ambos lados del centro de cada fila y columna. Por transitividad se cumplen todas las desigualdades requeridas.

## Soluciones optimizadas

Se cuentan las H=31 alturas posibles y se toma siempre el soldado más alto que queda. C++ y Java enumeran las celdas de cada rango mediante reflexiones y transposición. Se omiten signos duplicados en desplazamientos nulos y la transposición repetida si las distancias coinciden. Cada celda aparece una vez y el puntero de altura baja como máximo H veces. El coste es O(n²+H). Rust recorre las n² celdas para cada uno de O(n²) rangos y tarda O(n⁴+H) en total. La matriz y las frecuencias ocupan O(n²+H) espacio para n≤9.

## Notas por lenguaje

Go conserva la ordenación estable de celdas y especializa la entrada y salida. Python emplea la ordenación directa. Las variantes con ordenación ocupan O(n²) espacio. C++ ahorró memoria a igual tiempo. Go, Java y Rust registraron menos tiempo y memoria. La matriz pequeña permite los barridos repetidos de Rust pese a su mayor coste asintótico.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1656_constructive.cpp](1656_constructive.cpp) | G++ 13.2 x64 | constructive | O(n² log n) | AC | 0.001 s | 180 KB | 11308831 |
| [1656_constructive.go](1656_constructive.go) | Go 1.14 x64 | constructive | O(n² log² n) | AC | 0.031 s | 1152 KB | 11288581 |
| [1656_constructive.java](1656_constructive.java) | Java 1.8 | constructive | O(n² log n) | AC | 0.156 s | 4188 KB | 11288583 |
| [1656_constructive.py](1656_constructive.py) | Python 3.12 x64 | constructive | O(n² log n) | AC | 0.046 s | 436 KB | 11308832 |
| [1656_constructive.rs](1656_constructive.rs) | Rust 1.75 x64 | constructive | O(n² log n) | AC | 0.031 s | 220 KB | 11308833 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1656_constructive_optimized.cpp](1656_constructive_optimized.cpp) | G++ 13.2 x64 | constructive | O(n²+H) | AC | 0.001 s | 108 KB | 11308068 |
| [1656_constructive_optimized.java](1656_constructive_optimized.java) | Java 1.8 | constructive | O(n²+H) | AC | 0.078 s | 472 KB | 11308073 |
| [1656_constructive_sorting_optimized.rs](1656_constructive_sorting_optimized.rs) | Rust 1.75 x64 | constructive, sorting | O(n⁴+H) time; O(n²+H) space | AC | 0.001 s | 44 KB | 11325532 |
| [1656_constructive_parsing_optimized.go](1656_constructive_parsing_optimized.go) | Go 1.14 x64 | constructive, parsing | O(n² log² n) | AC | 0.015 s | 980 KB | 11328887 |

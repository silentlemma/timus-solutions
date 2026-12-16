# 1490. Baldosas que intersectan el interior del disco

[Timus 1490](https://acm.timus.ru/problem.aspx?space=1&num=1490) · dificultad 196 · math

Problema original de Alexander Ipatov, del Decimotercer Campeonato por Equipos de Programación para Escolares de la Región de Sverdlovsk, 14 de octubre de 2006.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un disco cerrado de radio entero R (1 ≤ R ≤ 10⁵) tiene su centro en el vértice común de cuatro baldosas cuadradas de lado 1. Una baldosa se daña si al menos dos de sus puntos pertenecen al disco. Cuenta las baldosas dañadas. Límites de 1 segundo y 64 MB.

## Entrada

R.

## Salida

El número de baldosas estropeadas.

## Evaluación

La comprobación local normaliza los saltos de línea y descarta el espacio en blanco final. Los espacios iniciales y los tokens adicionales cuentan.

## Ejemplos

### Ejemplo 1

Entrada:

```
6
```

Salida:

```
132
```

### Ejemplo 2

Entrada:

```
13
```

Salida:

```
568
```

## Solución

Los ejemplos muestran que cuenta todo el disco, no solo su borde. Una
baldosa comparte más de un punto con el disco justo cuando su esquina
más cercana al centro está estrictamente dentro; una baldosa cuya
esquina más cercana está en la circunferencia solo la toca en ese punto.

Por simetría se cuenta un cuarto y se multiplica por 4. Ahí la baldosa
con esquina inferior izquierda (i, j) cuenta cuando i² + j² < R², así
que la columna i tiene ⌊√(R² − i² − 1)⌋ + 1 baldosas, con i de 0 a
R − 1. Una raíz cuadrada entera lo mantiene exacto. La respuesta llega
a unos π·10¹⁰ y necesita 64 bits. `O(R)`.

## Soluciones optimizadas

Java y Rust mantienen una altura y inicialmente igual a R. Mientras x² + (y−1)² ≥ R² se reduce y. La altura nunca aumenta, así que hay a lo sumo R decrementos en total. Rust actualiza los cuadrados sumando y restando impares sucesivos. Go conserva la raíz corregida y especializa la E/S. Los tres tiempos registrados son menores, aunque un solo salto del temporizador no prueba una mejora estable.

Java procesa bytes de un búfer y escribe los dígitos manualmente, lo que añade código de conversión. Rust usa un punto de entrada en C con scanf y printf. Las llamadas unsafe requieren tipos compatibles, cadenas de formato terminadas en cero y punteros válidos.

## Notas por lenguaje

En las versiones básicas Python usa isqrt y los demás lenguajes corrigen una aproximación flotante mediante comparaciones enteras. Cada recorrido requiere O(R) tiempo y O(1) palabras de trabajo. La cota 4R² ≤ 4·10¹⁰ cabe en 64 bits. Python usa enteros de precisión arbitraria.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1490_math.cpp](1490_math.cpp) | G++ 13.2 x64 | math | O(R) | AC | 0.015 s | 128 KB | 11287181 |
| [1490_math.go](1490_math.go) | Go 1.14 x64 | math | O(R) | AC | 0.031 s | 1088 KB | 11287183 |
| [1490_math.java](1490_math.java) | Java 1.8 | math | O(R) | AC | 0.109 s | 1612 KB | 11287185 |
| [1490_math.py](1490_math.py) | Python 3.12 x64 | math | O(R) | AC | 0.078 s | 472 KB | 11287184 |
| [1490_math.rs](1490_math.rs) | Rust 1.75 x64 | math | O(R) | AC | 0.031 s | 232 KB | 11287186 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1490_two_pointers_optimized.java](1490_two_pointers_optimized.java) | Java 1.8 | two_pointers | O(R) time; O(1) working state | AC | 0.078 s | 352 KB | 11327524 |
| [1490_math_optimized.go](1490_math_optimized.go) | Go 1.14 x64 | math | O(R) | AC | 0.015 s | 936 KB | 11333036 |
| [1490_two_pointers_optimized.rs](1490_two_pointers_optimized.rs) | Rust 1.75 x64 | two_pointers | O(r) time; O(1) space | AC | 0.015 s | 76 KB | 11328689 |

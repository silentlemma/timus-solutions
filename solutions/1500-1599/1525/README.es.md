# 1525. Cantidad de puntos finales de un recorrido en una caja

[Timus 1525](https://acm.timus.ru/problem.aspx?space=1&num=1525) · dificultad 376 · implementation

Problema original de Dmitry Gozman, del Dmitry Gozman Contest 1 en el campus de invierno de Petrozavodsk, enero de 2007.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un robot está en una casilla desconocida de una caja de n × m × k
(1 ≤ n, m, k ≤ 10⁵) y ejecuta un programa de como mucho 10⁵ pasos: 'l'
y 'r' a lo ancho, 'd' y 'u' a lo alto, 'b' y 'f' a lo largo. Un paso
que saldría de la caja se ignora. Hay que contar las casillas en las
que el robot puede terminar.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

n, m y k, y luego el programa en una línea.

## Salida

El número de casillas finales posibles.

## Evaluación

Las pruebas del repositorio comparan todo el texto de salida, ignorando solo el espacio en blanco final. Conserva los espacios significativos, los saltos de línea, las mayúsculas y la puntuación.

## Ejemplos

### Ejemplo 1

Entrada:

```
2 1 1
rrrr
```

Salida:

```
1
```

### Ejemplo 2

Entrada:

```
2 2 3
lludfff
```

Salida:

```
1
```

### Ejemplo 3

Entrada:

```
4 5 6
llrrudbf
```

Salida:

```
40
```

## Solución

Los tres ejes no se influyen, así que la respuesta es el producto de
las cuentas de cada eje. En un eje, cada paso desplaza cada inicio una
unidad o lo deja contra la pared, de modo que dos inicios vecinos
siguen en orden y a distancia de como mucho uno. Por tanto, los finales
de todos los inicios llenan todo el tramo entre los finales de los
inicios extremos 1 y L, y el eje aporta f(L) − f(1) + 1. Basta simular
esos dos inicios. `O(len)`.

Detalles a tener en cuenta:

- la cuenta llega a unos 10¹⁵ y necesita 64 bits (prueba 04, gen1);
- el programa puede estar vacío, y entonces vale cualquier casilla
  (prueba 05);
- una racha suficientemente larga de pasos iguales empuja todos los inicios
  contra una pared (pruebas 01, 06).

La simulación básica de los extremos emplea un número constante de contadores, pero guarda las L instrucciones. Tres recorridos cuestan O(L) tiempo. Las versiones optimizadas procesan las instrucciones a medida que llegan. C++ lee un carácter por llamada a std::getchar(), mientras que Go, Python y Rust leen bloques de hasta 4096 bytes. Estas cuatro versiones mantienen el desplazamiento actual y sus valores mínimo y máximo en cada eje. Java actualiza tres intervalos de coordenadas finales posibles. Los contadores y búferes de instrucciones ocupan O(1) espacio. Se cuenta aparte la línea de dimensiones cuando se conserva entera. Un programa vacío tampoco exige enumerar las celdas iniciales.

## Soluciones optimizadas

En cada eje se guarda el desplazamiento sin paredes s y sus extremos de prefijo lo y hi, incluido cero. Con coordenadas de 0 a L − 1, los extremos alcanzables son s − lo y L − 1 + s − hi hasta encontrarse. Un nuevo mínimo fija el primero en cero y un nuevo máximo fija el segundo en L − 1. Una vez juntos no vuelven a separarse. El recuento es max(1, L − (hi − lo)) y los tres recuentos se multiplican tras una sola pasada.

Estas diferencias se observan al comparar los registros de las tablas con las versiones básicas. Un solo intervalo del reloj no demuestra una aceleración reproducible.

- **C++** — mismo tiempo, menos memoria.
- **Go** — mismo tiempo, menos memoria.
- **Python** — menos tiempo, menos memoria.
- **Rust** — menos tiempo, menos memoria.
- **Java** — menos tiempo, menos memoria.

## Notas por lenguaje

C++, Go, Python y Rust calculan la cantidad a partir del rango de desplazamientos de cada eje. Java conserva la simulación de extremos y usa entrada con búfer.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1525_implementation.cpp](1525_implementation.cpp) | G++ 13.2 x64 | implementation | O(len) | AC | 0.015 s | 528 KB | 11287395 |
| [1525_implementation.go](1525_implementation.go) | Go 1.14 x64 | implementation | O(len) | AC | 0.015 s | 1748 KB | 11287396 |
| [1525_implementation.java](1525_implementation.java) | Java 1.8 | implementation | O(len) | AC | 0.140 s | 2212 KB | 11287401 |
| [1525_implementation.py](1525_implementation.py) | Python 3.12 x64 | implementation | O(len) | AC | 0.109 s | 692 KB | 11287398 |
| [1525_implementation.rs](1525_implementation.rs) | Rust 1.75 x64 | implementation | O(len) | AC | 0.046 s | 468 KB | 11287405 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1525_math_optimized.cpp](1525_math_optimized.cpp) | G++ 13.2 x64 | math | O(len) | AC | 0.015 s | 116 KB | 11344178 |
| [1525_math_optimized.go](1525_math_optimized.go) | Go 1.14 x64 | math | O(len) | AC | 0.015 s | 916 KB | 11344183 |
| [1525_math_optimized.py](1525_math_optimized.py) | Python 3.12 x64 | math | O(len) | AC | 0.078 s | 560 KB | 11344187 |
| [1525_math_optimized.rs](1525_math_optimized.rs) | Rust 1.75 x64 | math | O(len) | AC | 0.015 s | 220 KB | 11344191 |
| [1525_implementation_optimized.java](1525_implementation_optimized.java) | Java 1.8 | implementation | O(L) | AC | 0.093 s | 496 KB | 11325017 |

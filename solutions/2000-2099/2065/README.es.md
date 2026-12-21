# 2065. Pocas sumas distintas en segmentos

[Timus 2065](https://acm.timus.ru/problem.aspx?space=1&num=2065) · dificultad 318 · constructive

Problema original de Nikita Sivukhin, preparado por Alexey Danilyuk y Nikita Sivukhin, del Concurso Regional por Equipos de Programación de los Urales 2015.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Construir un arreglo de n enteros con al menos k valores distintos tal
que las sumas de sus segmentos contiguos tomen la menor cantidad posible
de valores distintos. Todos los valores deben tener valor absoluto a lo
sumo 10⁶. Los límites son 1 segundo y 64 MB.

## Entrada

La única línea contiene dos enteros n y k separados por un espacio, 1 ≤ k ≤ n ≤ 500.

## Salida

Los n enteros en una línea. Se acepta cualquier arreglo óptimo. Se garantiza que existe un arreglo óptimo con todos los valores absolutos como máximo 10⁵. Es una garantía de existencia, no un límite de salida más estricto: se permiten aún valores absolutos hasta 10⁶.

## Evaluación

Un comprobador verifica los valores y la cantidad de valores distintos
y cuenta las sumas de segmentos distintas, que deben ser exactamente k.

## Ejemplos

### Ejemplo 1

Entrada:

```
2 1
```

Salida:

```
0 0
```

### Ejemplo 2

Entrada:

```
8 4
```

Salida:

```
6 -3 3 0 0 0 0 0
```

## Solución

Cada elemento por sí solo es un segmento, así que un arreglo con k
valores distintos tiene al menos k sumas de segmentos distintas. Esta
cota siempre se alcanza: tomar n − k + 1 ceros seguidos de 1, −1, 2, −2,
3, … hasta tener n números. Los ceros y los otros k − 1 números dan
exactamente k valores distintos.

Si k = 1, todos los elementos son cero y la única suma es 0. En otro caso sea m = ⌊k/2⌋. Las sumas prefijas están en [0,m], por lo que la suma de un segmento (prefijo posterior menos prefijo anterior) cae en [−m,m]. Para k impar hay a lo sumo 2m + 1 = k sumas. Para k par solo el último prefijo alcanza m, de modo que −m es imposible y quedan a lo sumo 2m = k sumas. Así se alcanza la cota inferior en O(n).

En los ejemplos propios, dos ceros tienen un valor y una suma. En el segundo arreglo, valores y sumas de segmentos no vacíos son exactamente {-3,0,3,6}. Es la construcción con prefijo cero invertida y escalada, también óptima.

## Soluciones optimizadas

Las versiones básicas de Go y Java ya calculan cada término directamente. Go sustituye fmt, bufio y strconv por llamadas al sistema y conversión decimal manual para evitar cadenas temporales. Java sustituye Scanner y el StringBuilder de la línea completa por búferes de tamaño fijo y conversión directa de dígitos.

Estas diferencias se observan al comparar los registros de las tablas con las versiones básicas. Un solo intervalo del reloj no demuestra una aceleración reproducible.

- **Go** — mismo tiempo, menos memoria.
- **Java** — menos tiempo, menos memoria.

## Notas por lenguaje

Java vacía el búfer de 1024 bytes al llenarse. Go reserva espacio para las 500 entradas posibles y completa las escrituras parciales.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2065_constructive.cpp](2065_constructive.cpp) | G++ 13.2 x64 | constructive | O(n) | AC | 0.015 s | 112 KB | 11325631 |
| [2065_constructive.go](2065_constructive.go) | Go 1.14 x64 | constructive | O(n) | AC | 0.031 s | 1056 KB | 11294350 |
| [2065_constructive.java](2065_constructive.java) | Java 1.8 | constructive | O(n) | AC | 0.109 s | 1648 KB | 11325630 |
| [2065_constructive.py](2065_constructive.py) | Python 3.12 x64 | constructive | O(n) | AC | 0.078 s | 456 KB | 11294354 |
| [2065_constructive.rs](2065_constructive.rs) | Rust 1.75 x64 | constructive | O(n) | AC | 0.015 s | 260 KB | 11325632 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2065_constructive_optimized.go](2065_constructive_optimized.go) | Go 1.14 x64 | constructive | O(n) | AC | 0.031 s | 316 KB | 11311234 |
| [2065_constructive_optimized.java](2065_constructive_optimized.java) | Java 1.8 | constructive | O(N) time; O(1) auxiliary space | AC | 0.093 s | 364 KB | 11327446 |

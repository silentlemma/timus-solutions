# 1224. Los giros de un robot que barre un rectángulo en espiral

[Timus 1224](https://acm.timus.ru/problem.aspx?space=1&num=1224) · dificultad 65 · math

Problema original del cuarto de final de la región central de Rusia del ACM ICPC 2002–2003, Rybinsk, octubre de 2002.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un robot empieza en la casilla superior izquierda de un campo de `N`
filas y `M` columnas, ambas hasta `2³¹ − 1`, mirando a la derecha, y
recorre todas las casillas siguiendo una espiral en sentido horario que
se cierra hacia el centro. Hay que contar sus giros.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

Dos enteros positivos, en este orden: filas `1 ≤ N ≤ 2³¹ − 1` y columnas `1 ≤ M ≤ 2³¹ − 1`.

## Salida

El número de giros.

## Evaluación

Las pruebas del repositorio comparan exactamente los tokens de salida; los espacios entre tokens no son significativos.

## Ejemplos

### Ejemplo 1

Entrada:

```
5 2
```

Salida:

```
3
```

## Actualización de envíos aceptados

Archivos actualizados: versión básica en Python, versión básica en Rust. Las tablas de soluciones muestran los nuevos Accepted correspondientes exactamente al código fuente de estos archivos. Las mediciones y posiciones comparativas anteriores pertenecen a versiones previas y se conservan como datos históricos. La auditoría en caché confirma implementaciones que cumplen los criterios en todos los lenguajes disponibles. Se conservan las versiones didácticas por su claridad; si un mismo archivo cubre también la versión rápida, debe cumplir el criterio de rendimiento.

## Solución

El camino alterna tramos horizontales y verticales, empezando por uno
horizontal, y gira una vez entre dos tramos. Cada tramo horizontal gasta
una fila y cada tramo vertical una columna, porque la espiral pela el
campo desde fuera.

Si `N ≤ M`, primero se agotan las filas, tras `N` tramos horizontales y
`N − 1` verticales: `2N − 1` tramos y `2(N − 1)` giros. Si no, primero se
agotan las columnas, tras `M` tramos de cada tipo: `2M` tramos y
`2M − 1` giros. `O(1)`.

Detalles a tener en cuenta:

- una sola fila no necesita ningún giro, pero una sola columna con `N > 1` necesita
  uno, porque el robot empieza mirando a la derecha;
- la respuesta llega a unos `4.3·10⁹`, más de 32 bits con signo.

Una simulación directa del robot permite validar la fórmula en campos pequeños. El ejecutor usa respuestas guardadas y la fórmula C++ básica declarada como referencia de entradas generadas; no ejecuta una simulación exhaustiva separada.

## Soluciones optimizadas

Java optimizado lee bloques de 1 KB y analiza las dos dimensiones a mano en lugar de Scanner. Conserva la fórmula y la aritmética amplia del resultado.

Python optimizado conserva la fórmula de giros y la aritmética entera acotada. Lee tokens de bytes de toda la entrada, vacía stdout y llama a os._exit(0). Ambos lectores Python retienen bytes/tokens, con O(I) almacenamiento además del estado aritmético constante. Cambia entrada/salida y finalización, no el algoritmo, sin garantía portable de rendimiento.

versión optimizada en Rust. Conserva la fórmula de giros: 2*(N-1) si N<=M, y 2*M-1 en otro caso. Incluye una fila o columna sin simulación. La respuesta puede superar 32 bits con signo, así que Rust usa i64 y Python enteros exactos. Aritmética acotada y espacio O(1). Guarda solo las dos dimensiones y la respuesta en vez del String de entrada y el vector. La versión Rust lee y escribe mediante el entorno de C, sin conservar un String de entrada decodificada ni construir un String de salida con formato. Se conserva la fuente sencilla con Accepted.

## Notas por lenguaje

Los [criterios compartidos](../../RATING_CRITERIA.md) y caché exacta confirman C++/Go sencillos, Java/Python optimizados y ambos Rust. Java/Python sencillos quedan didácticos sin estrella si fallan el umbral numérico. Toda fila que cumple salvo Go está bajo 1024 KB y exige solo tiempo; Go con 1076 KB requiere ambas y referencia exacta. Rust usa grupo del mismo lenguaje, no admisión por muestra vacía o ahorro de memoria. Los puestos PyPy anteriores 283/296 en tiempo y 4/296 en memoria son históricos. No hay primer puesto separado ni regla del 30%.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1224_math.cpp](1224_math.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 128 KB | 11283705 |
| [1224_math.go](1224_math.go) | Go 1.14 x64 | math | O(1) | AC | 0.015 s | 1076 KB | 11283706 |
| [1224_math.java](1224_math.java) | Java 1.8 | math | O(1) | AC | 0.093 s | 1564 KB | 11283708 |
| [1224_math.py](1224_math.py) | Python 3.12 x64 | math | O(1) | AC | 0.078 s | 352 KB | 11330226 |
| [1224_math.rs](1224_math.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.015 s | 212 KB | 11330227 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1224_math_optimized.java](1224_math_optimized.java) | Java 1.8 | math | O(1) | AC | 0.093 s | 380 KB | 11335681 |
| [1224_math_optimized.py](1224_math_optimized.py) | Python 3.12 x64 | math | O(1) | AC | 0.062 s | 660 KB | 11327019 |
| [1224_math_optimized.rs](1224_math_optimized.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.015 s | 56 KB | 11324853 |

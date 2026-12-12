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

Las tablas identifican los Accepted actuales que coinciden con las fuentes exactas. El tiempo y la memoria de cada fila proceden juntos de ese único envío. Se conservan las versiones básicas legibles.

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

Con el mínimo temporal compartido, las comparaciones emparejadas son: Java: menos tiempo y memoria; Python: menos tiempo a costa de más memoria; Rust: igual tiempo con menos memoria. Son observaciones del juez, no garantía de aceleración portable.

## Notas por lenguaje

Se aplican los [criterios compartidos](../../RATING_CRITERIA.md) y recibos vinculados a las fuentes. Una versión básica que cumple cierra el lenguaje sin exigir una copia optimizada. Las versiones didácticas necesitan Accepted, pero solo deben satisfacer los umbrales de rendimiento si aportan la cobertura que cumple. La exención por poca memoria y las comparaciones por compilador exacto o por lenguaje siguen las reglas compartidas.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1224_math.cpp](1224_math.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.001 s | 112 KB | 11340020 |
| [1224_math.go](1224_math.go) | Go 1.14 x64 | math | O(1) | AC | 0.031 s | 1052 KB | 11340021 |
| [1224_math.java](1224_math.java) | Java 1.8 | math | O(1) | AC | 0.109 s | 1572 KB | 11340022 |
| [1224_math.py](1224_math.py) | Python 3.12 x64 | math | O(1) | AC | 0.078 s | 328 KB | 11340027 |
| [1224_math.rs](1224_math.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.015 s | 212 KB | 11340030 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1224_math_optimized.java](1224_math_optimized.java) | Java 1.8 | math | O(1) | AC | 0.093 s | 332 KB | 11340034 |
| [1224_math_optimized.py](1224_math_optimized.py) | Python 3.12 x64 | math | O(1) | AC | 0.062 s | 660 KB | 11327019 |
| [1224_math_optimized.rs](1224_math_optimized.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.015 s | 56 KB | 11324853 |

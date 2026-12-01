# 1409. Dos bandidos

[Timus 1409](https://acm.timus.ru/problem.aspx?space=1&num=1409) · dificultad 15 · math

Problema original de Den Raskovalov, del Duodécimo Campeonato por Equipos de Programación para Escolares de la Región de Sverdlovsk, 15 de octubre de 2005.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Hay como mucho 10 latas en fila. Harry dispara a ellas una a una desde
la izquierda, Larry desde la derecha, y ambos aciertan a la vez la
última lata. Dado cuántas latas derribó cada uno, hay que hallar
cuántas latas no derribó Harry y cuántas no derribó Larry.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

Los números de latas derribadas por Harry y por Larry.

## Salida

Los números de latas no derribadas por Harry y por Larry.

## Comprobación

Se comparan exactamente dos tokens de salida en orden, ignorando los separadores blancos: el recuento de Larry menos uno y luego el de Harry menos uno. Los tokens adicionales o escritos de otra forma fallan.

## Ejemplos

### Ejemplo 1

Entrada:

```
4 7
```

Salida:

```
6 3
```

## Solución

La lata compartida cuenta en los dos números, así que había H + L − 1
latas. Harry no derribó las otras L − 1 latas de Larry y Larry no
derribó H − 1, de modo que la respuesta es L − 1 y H − 1. `O(1)`.

Detalles a tener en cuenta:

- la respuesta para Harry sale del número de Larry y al revés, así que
  es fácil invertir el orden (prueba 03);
- una sola lata da 0 0 (prueba 02).

## Soluciones optimizadas

C++ optimizado usa scanf/printf en vez de iostream. Los Accepted emparejados originales son 0.015 s / 400 KB para la base y 0.001 s / 124 KB para #11303605; los tiempos no son iguales. Con el suelo aplicado a nuestros tiempos ambos se comparan como 0.015 s. Se distinguen las medidas registradas de la normalización de clasificación.

La solución optimizada en Java analiza los dos números byte a byte desde
`System.in` en lugar de usar `Scanner`: 336 KB en lugar de 1560 KB, con
el mismo tiempo.

Leer ambos recuentos con un búfer pequeño y añadir los dos resultados directamente a los bytes de salida. El envío aceptado 11303745 tardó 0.015 s y usó 912 KB. La versión sencilla tardó 0.031 s y usó 1080 KB.

Leer los dos recuentos y restar uno a cada uno antes de imprimirlos en el orden requerido. El envío aceptado 11324298 tardó 0.093 s y usó 248 KB. La versión sencilla tardó 0.046 s y usó 360 KB. El tiempo registrado es mayor que el de la versión sencilla.

## Notas por lenguaje

El archivo Python separado hace las mismas dos restas y llamadas input()/print() que la base. Ejecuta a nivel de módulo en vez de main() y su Accepted usa PyPy 3.10, mientras la base se midió con CPython 3.12. No hay algoritmo matemático nuevo ni mejora asintótica; 0.093 s / 248 KB y 0.046 s / 360 KB son pares observados en entornos distintos. Se conserva el comentario explicativo y main() de la base.

Trabajo y estado aritméticos O(1). Go optimizado usa un lector de 64 bytes y salida en bytes sin fmt; Java analiza bytes directamente en vez de Scanner. Lectores de líneas/flujos completos pueden guardar además I bytes de entrada, especialmente Python/Rust, sin cambiar la cota aritmética constante.

Los [criterios comunes](../../RATING_CRITERIA.md) ignoran memoria sólo estrictamente bajo 1024 KB, excluyen rivales menores de 0.015 s y sólo aplican suelo a nuestro tiempo. Cumplen los puestos de tiempo guardados: C++ 1/684, Go optimizado 1/35, Java optimizada 159/1827 (corte del 15%: 275), Python sencilla 1/973. PyPy optimizada 791/973 incumple, conserva asterisco y la base cubre Python. Rust cumple el límite de tiempo 0.031 s de la tercera referencia entre ocho rivales exactos. Las observaciones históricas emparejadas no son otra regla de admisión por mejora.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1409_math.cpp](1409_math.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 400 KB | 11286064 |
| [1409_math.go](1409_math.go) | Go 1.14 x64 | math | O(1) | AC | 0.031 s | 1080 KB | 11286066 |
| [1409_math.java](1409_math.java) | Java 1.8 | math | O(1) | AC | 0.093 s | 1560 KB | 11286070 |
| [1409_math.py](1409_math.py) | Python 3.12 x64 | math | O(1) | AC | 0.046 s | 360 KB | 11286068 |
| [1409_math.rs](1409_math.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.015 s | 212 KB | 11286072 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1409_math_optimized.cpp](1409_math_optimized.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.001 s | 124 KB | 11303605 |
| [1409_math_optimized.java](1409_math_optimized.java) | Java 1.8 | math | O(1) | AC | 0.093 s | 336 KB | 11303746 |
| [1409_math_optimized.go](1409_math_optimized.go) | Go 1.14 x64 | math | O(1) | AC | 0.015 s | 912 KB | 11303745 |
| [1409_math_optimized.py](1409_math_optimized.py) \* | PyPy 3.10 x64 | math | O(1) | AC | 0.093 s | 248 KB | 11324298 |

\* Las soluciones marcadas aún pueden mejorar en la clasificación objetivo.

# 1428. Acertijo Jedi

[Timus 1428](https://acm.timus.ru/problem.aspx?space=1&num=1428) · dificultad 498 · math

Problema original de Ilya Grebnov, Dmitry Kovalioff y Nikita Rybak, de Timus Top Coders: First Challenge.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Dados A, B y C (1 ≤ A, B, C ≤ 32) tales que C − 1 es divisible por A y
por B, hay que hallar enteros X, Y y Z de 1 a 10⁵⁰ con
X^A + Y^B = Z^C. Vale cualquier terna así.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

A, B y C.

## Salida

X, Y y Z, uno por línea.

## Evaluación

El repositorio usa un comprobador semántico y acepta cualquier salida que satisfaga estas condiciones. Emite exactamente tres enteros X,Y,Z de [1,10^50]; el comprobador verifica X^A+Y^B=Z^C con potencias enteras exactas.

## Ejemplos

### Ejemplo 1

Entrada:

```
2 2 3
```

Salida:

```
10
5
5
```

## Actualización de envíos aceptados

Archivos actualizados: [1428_math_parsing_optimized.rs](1428_math_parsing_optimized.rs). Las tablas de soluciones muestran los nuevos Accepted correspondientes exactamente al código fuente de estos archivos. Las mediciones y posiciones comparativas anteriores pertenecen a versiones previas y se conservan como datos históricos. La auditoría en caché confirma implementaciones que cumplen los criterios en todos los lenguajes disponibles. Se conservan las versiones didácticas por su claridad; si un mismo archivo cubre también la versión rápida, debe cumplir el criterio de rendimiento.

## Solución

Dos mitades iguales hacen un entero: 2^(C−1) + 2^(C−1) = 2^C. Como A y B
dividen a C − 1, se toma X = 2^((C−1)/A) e Y = 2^((C−1)/B), de modo que
X^A = Y^B = 2^(C−1), y Z = 2. Los números son como mucho 2³¹, muy por
debajo de 10⁵⁰, y caben en 64 bits. `O(1)`.

Detalles a tener en cuenta:

- C = 1 da X = Y = 1 y 1 + 1 = 2¹ (pruebas 03, 08);
- el ejemplo imprime otra terna, así que las pruebas usan un
  verificador con enteros grandes (prueba 01).

## Soluciones optimizadas

Go alternativo usa X=2^((C−1)/A), Y=2^((C−1)/B), Z=2. Exponentes 0..31 caben en desplazamientos uint64. Lee tres enteros acotados por el descriptor estándar y emite tres líneas decimales en 64 bytes, tiempo/espacio O(1). La comprobación exhaustiva previa de 1537 triples por potencias exactas es evidencia histórica, no una ejecución nueva; la cobertura actual se indica abajo.

El conjunto rápido reutiliza las bases C++ y Python y usa alternativas separadas Go, Java y Rust. Java/Rust sencillos se conservan para enseñanza, no como objetivos separados; incumplen los umbrales actuales de tiempo. El viejo asterisco Python es obsoleto porque cumple su criterio de tiempo para muestra pequeña. No se duplican fuentes idénticos.

`1428_math_optimized.java`. Java conserva el algoritmo y las estructuras descritas para la versión sencilla. Un búfer fijo de bytes y FastInput sustituyen Scanner y su maquinaria de expresiones regulares y configuración regional. Los enteros se analizan directamente; las cadenas siguen decodificándose como UTF-8 cuando se solicitan y los decimales mantienen conversión numérica explícita. La anticipación guarda un token solo cuando hace falta. El algoritmo de salida no cambia. Se elimina el coste del análisis general; la tabla describe el trabajo algorítmico, con lectura lineal en bytes y un búfer acotado.

Frente a `1428_math.java`: tiempo 0.156 s → 0.109 s; memoria 1600 KB → 472 KB.


`1428_math_parsing_optimized.rs`. Se conserva la construcción exacta con potencias de dos y se formatean juntos los tres enteros. Se usan formatos C correspondientes a los tipos enteros, se vacía la salida y se termina tras completar la respuesta. MSVC enlaza directamente las exportaciones de la CRT heredada; Linux y Windows GNU mantienen el enlace normal con la biblioteca C.

Este código exacto tiene su propio Accepted y cumple los [criterios compartidos](../../RATING_CRITERIA.md). El tiempo y la memoria siguientes proceden de una misma ejecución; las mediciones repetidas pueden variar. Se conservan las versiones sencillas y optimizadas distintas existentes.

Accepted histórico del fuente anterior #11329514 (Rust 1.75 x64): **0.015 s / 84 KB**. Accepted actual del fuente exacto #11330231 (Rust 1.75 x64): **0.031 s / 80 KB**, como en la tabla; son pares fuente/ejecución distintos.

## Notas por lenguaje

Todas usan la misma identidad acotada de potencias de dos; exponentes≤31 y salidas≤2^31 dan estado aritmético O(1) bajo estos límites. Java sustituye Scanner por FastInput acotado; Go usa descriptores directos y búfer decimal fijo. Rust separado usa lectura/impresión C de tipos enteros concordantes, vaciado explícito antes de terminar y enlace CRT por plataforma; se conserva Rust ordinario para lectura.

Los [criterios comunes](../../RATING_CRITERIA.md) ignoran memoria sólo estrictamente bajo 1024 KB. C++ cumple tiempo 1/31; Python 0.093 s / 408 KB cumple tiempo 0.109 s de la tercera referencia entre cuatro rivales exactos. Java optimizada cumple tiempo 4/15 con 472 KB; base 15/15 no. El único rival Rust fija tiempo 0.031 s: optimizada actual #11330231, 0.031 s / 80 KB, cumple; base 0.046 s no. Go sin rivales actuales usa un resultado Go 1.3 elegible como alternativa del mismo lenguaje y ambas versiones cumplen. Se excluyen rivales menores de 0.015 s y sólo nuestros tiempos usan suelo; no hay excepción de primer puesto ni mejora, y las filas didácticas no llevan estrellas de objetivo de optimización.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1428_math.cpp](1428_math.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 128 KB | 11286190 |
| [1428_math.go](1428_math.go) | Go 1.14 x64 | math | O(1) | AC | 0.031 s | 1064 KB | 11286191 |
| [1428_math.java](1428_math.java) | Java 1.8 | math | O(1) | AC | 0.156 s | 1600 KB | 11286193 |
| [1428_math.py](1428_math.py) | Python 3.12 x64 | math | O(1) | AC | 0.093 s | 408 KB | 11286192 |
| [1428_math.rs](1428_math.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.046 s | 208 KB | 11286194 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1428_math_optimized.go](1428_math_optimized.go) | Go 1.14 x64 | math | O(1) | AC | 0.015 s | 320 KB | 11315833 |
| [1428_math_optimized.java](1428_math_optimized.java) | Java 1.8 | math | O(1) | AC | 0.109 s | 472 KB | 11324977 |
| [1428_math_parsing_optimized.rs](1428_math_parsing_optimized.rs) | Rust 1.75 x64 | math, parsing | O(1) time and space | AC | 0.031 s | 80 KB | 11330231 |

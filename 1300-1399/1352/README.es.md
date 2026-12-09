# 1352. Consultar exponentes conocidos de primos de Mersenne

[Timus 1352](https://acm.timus.ru/problem.aspx?space=1&num=1352) · dificultad 132 · number_theory

Problema original de Vladimir Yakovlev, del Campeonato Escolar, marzo de 2005.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un primo de Mersenne es un primo de la forma 2^p − 1. Dadas T
consultas, cada una con un número N ≤ 38, hay que imprimir el exponente
p del N-ésimo primo de Mersenne en orden creciente.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

T, luego T líneas con N.

## Salida

T líneas con los exponentes.

## Evaluación

Las pruebas del repositorio comparan exactamente los tokens de salida; los espacios entre tokens no son significativos.

## Ejemplos

### Ejemplo 1

Entrada:

```
4
1
4
8
38
```

Salida:

```
2
7
31
6972593
```

## Solución

Ningún programa puede hallar estos primos en un segundo: el exponente
38 es 6 972 593, y comprobar un solo número de ese tamaño exige muchísimo
cálculo. El orden de los primeros 38 primos de Mersenne se estableció
hace tiempo, así que las soluciones guardan la lista de sus exponentes
como una tabla constante y responden cada consulta con un acceso por
índice. `O(T)`.

Detalles a tener en cuenta:

- N cuenta desde 1: el primer primo de Mersenne es 2² − 1 = 3, con
  exponente 2 (prueba 03);
- todos los exponentes caben en enteros de 32 bits.

La tabla conserva las primeras 38 entradas de la secuencia científica identificada [OEIS A000043](https://oeis.org/A000043), los exponentes de primos de Mersenne. Es una secuencia publicada con nombre, no una pregeneración arbitraria; esta implementación no afirma buscar esos primos al ejecutarse.

Las revisiones de los fuentes descritas arriba ya obtuvieron sus propios Accepted. Las tablas de soluciones indican los envíos finales que corresponden a cada fuente y sus mediciones conjuntas de tiempo y memoria; las observaciones anteriores describen revisiones previas. Se conservan todas las implementaciones sencillas con valor didáctico.

## Soluciones optimizadas

versión optimizada en Rust. Conserva tabla exacta de primeros 38 exponentes Mersenne del enunciado. Lee Q índices en flujo y emite cada entero por runtime C, sin Strings completos ni to_string por respuesta. O(Q) tiempo y O(1) espacio auxiliar para tabla fija; no introduce otro test de primalidad ni tabla de respuestas.

Frente a versión básica en Rust: tiempo 0.031 s → 0.001 s; memoria 216 KB → 56 KB.

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

versión optimizada en Go. Se usa conversión directa por tipos con un búfer recargable de 256 bytes y salida compacta con escrituras completas. Los negativos se acumulan con signo, incluido el mínimo entero, sin reflexión de entrada ni despacho genérico de salida. Se especializan la conversión de tokens y la salida numérica para los tipos usados, eliminando ramas generales innecesarias y conservando algoritmo y comentarios. Los dígitos completos se convierten dentro del bloque, manteniendo local el cursor hasta un límite. La acumulación negativa admite el mínimo con signo y evita una rama o llamada por dígito, conservando EOF y signos opcionales.


versión optimizada en Java. Se conservan los mismos 38 exponentes de primos de Mersenne y su referencia OEIS. Las consultas y respuestas usan búferes reutilizables de bytes de 1 KiB, sin StreamTokenizer, decodificación de caracteres ni cadenas decimales temporales. Se escriben todos los bytes pendientes antes de Runtime.halt(0). Las consultas se procesan en flujo sin estar limitadas por el búfer. Se conserva la implementación sencilla.

Este código exacto tiene su propio Accepted y cumple los [criterios compartidos](../../RATING_CRITERIA.md). El tiempo y la memoria siguientes proceden de una misma ejecución; las mediciones repetidas pueden variar. Se conservan las versiones sencillas y optimizadas distintas existentes.

## Notas por lenguaje

El código CPython sin cambios se midió tres veces más: (0.078 s, 468 KB), (0.093 s, 400 KB) y (0.046 s, 312 KB). La tabla usa el último par real Accepted; repetir la medición no constituye una mejora algorítmica. En la muestra guardada de intérpretes actuales comparables, esa ejecución comparte el puesto 1/30 en tiempo y ocupa el 11/30 en memoria. Por debajo de 1 MiB, la admisión considera el puesto por tiempo. La versión sencilla ya cumple el criterio, por lo que no se añade una copia Python con nombre optimized.

Rigen los [criterios comunes](../../RATING_CRITERIA.md), sin primer
puesto separado ni admisión por mejora del 30%. Sólo memoria estrictamente
menor que 1024 KB excluye su comparación; con 1024 KB cuentan ambas.
Se excluyen rivales bajo 0.015 s; sólo nuestro tiempo usa suelo.
Rust tiene tres rivales antiguos del mismo lenguaje en el fallback;
puestos temporales base/rápido 4/4 y 1/4 cumplen, sin muestra vacía.

La tabla fija de 38 entradas ocupa O(1). C++/Go sencillos transmiten
consultas y salida con O(1) acotado. Java guarda O(T) salida;
Python conserva entrada dividida y salida unida, Rust Strings de
entrada/salida: O(I+T), I bytes de entrada. Núcleo O(T), lectura total
O(I+T). Rust/Go/Java rápidos transmiten con búferes fijos, espacio O(1).

En versión optimizada en Go sólo se nombran constantes exigidas por el lint; valores, algoritmo y comentarios no cambian. Accepted  y sus medidas corresponden a los bytes exactos previos.

En versión optimizada en Java sólo se nombran constantes exigidas por el lint; valores, algoritmo y comentarios no cambian. Accepted  y sus medidas corresponden a los bytes exactos previos.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1352_number_theory.cpp](1352_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(T) | AC | 0.001 s | 116 KB | 11329301 |
| [1352_number_theory.go](1352_number_theory.go) | Go 1.14 x64 | number_theory | O(T) | AC | 0.031 s | 1080 KB | 11329303 |
| [1352_number_theory.java](1352_number_theory.java) | Java 1.8 | number_theory | O(T) | AC | 0.125 s | 428 KB | 11329302 |
| [1352_number_theory.py](1352_number_theory.py) | Python 3.12 x64 | number_theory | O(T) | AC | 0.046 s | 312 KB | 11326033 |
| [1352_number_theory.rs](1352_number_theory.rs) | Rust 1.75 x64 | number_theory | O(T) | AC | 0.031 s | 216 KB | 11329304 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1352_number_theory_optimized.rs](1352_number_theory_optimized.rs) | Rust 1.75 x64 | number_theory | O(Q) time; O(1) auxiliary space | AC | 0.001 s | 56 KB | 11325503 |
| [1352_parsing_optimized.go](1352_parsing_optimized.go) | Go 1.14 x64 | parsing | O(T) | AC | 0.015 s | 792 KB | 11331002 |
| [1352_number_theory_parsing_optimized.java](1352_number_theory_parsing_optimized.java) | Java 1.8 | number_theory, parsing | O(T) time; O(1) auxiliary space | AC | 0.062 s | 496 KB | 11331042 |

**Mediciones actuales.** Las tablas registran las últimas ejecuciones Accepted del código exacto conservado. Las comparaciones anteriores describen ejecuciones históricas; la admisión actual sigue los [criterios compartidos](../../RATING_CRITERIA.md).

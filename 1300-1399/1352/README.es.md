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

Los exponentes se leen de izquierda a derecha y de arriba abajo. Para la consulta N, se devuelve el valor de índice N−1 si se empieza a contar desde cero.

```text
2 3 5 7 13 17 19 31 61 89
107 127 521 607 1279 2203 2281 3217 4253 4423
9689 9941 11213 19937 21701 23209 44497 86243 110503 132049
216091 756839 859433 1257787 1398269 2976221 3021377 6972593
```

## Soluciones optimizadas

La pareja actual de Java registra menor tiempo y memoria que su versión básica. Go empata en tiempo de comparación y usa menos memoria; Rust también empata con su base tras aplicar el mínimo compartido de 0,015 segundos y registra menos memoria. Cada comparación usa la pareja Accepted del código exacto indicada en las tablas. Son observaciones del programa completo, no pruebas de una aceleración estable en cualquier hardware.

Rust optimizado usa la misma tabla fija y E/S entera directa del entorno C. Rust legible usa iteración estándar de líneas con búfer y salida formateada. Ambos procesan ahora el lote como flujo; las mediciones emparejadas de cada fuente están en las tablas.

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

versión optimizada en Go. Se usa conversión directa por tipos con un búfer recargable de 256 bytes y salida compacta con escrituras completas. Los negativos se acumulan con signo, incluido el mínimo entero, sin reflexión de entrada ni despacho genérico de salida. Se especializan la conversión de tokens y la salida numérica para los tipos usados, eliminando ramas generales innecesarias y conservando algoritmo y comentarios. Los dígitos completos se convierten dentro del bloque, manteniendo local el cursor hasta un límite. La acumulación negativa admite el mínimo con signo y evita una rama o llamada por dígito, conservando EOF y signos opcionales.

versión optimizada en Java. Se conservan los mismos 38 exponentes de primos de Mersenne y su referencia OEIS. Las consultas y respuestas usan búferes reutilizables de bytes de 1 KiB, sin StreamTokenizer, decodificación de caracteres ni cadenas decimales temporales. Se escriben todos los bytes pendientes antes de Runtime.halt(0). Las consultas se procesan en flujo sin estar limitadas por el búfer. Se conserva la implementación sencilla.

Cada fuente optimizada distinta debe cumplir los criterios con su propio Accepted del código exacto. Tiempo y memoria se mantienen emparejados de una sola ejecución real. La variación del temporizador no demuestra una aceleración general estable.

## Notas por lenguaje

La implementación CPython legible procesa ahora las consultas línea a línea y emite cada respuesta incrementalmente. Su propio registro actual del fuente exacto figura en la tabla; las pruebas anteriores con entrada completa no certifican los nuevos bytes. Una base que cumple cubre Python sin copia optimizada.

Rust usa el fallback documentado del mismo lenguaje con tres rivales elegibles de compiladores antiguos. Cada fuente Rust se evalúa con sus propias mediciones actuales de la tabla; la muestra no está vacía y no necesita excepción cualitativa sin rivales.

La tabla fija de 38 entradas ocupa O(1). Todas las versiones procesan consultas y respuestas de forma incremental, sin contenedor de salida O(T). C++/Go/Java usan búferes de flujo acotados. Python y Rust básicos conservan solo la línea actual: pico O(B+W), donde B son los búferes acotados y W la línea física más larga, incluida la del contador. C++ y Java consumen el contador sin estrecharlo; Python/Rust básicos descartan su línea. En entradas válidas, los registros restantes son exactamente las T consultas. Las búsquedas cuestan O(T), y el trabajo completo O(I+T) para I bytes de entrada.

El contador no se convierte en un límite entero: Go básico lee su token como cadena y Go/Rust optimizados lo descartan. Después procesan los registros hasta EOF; en la entrada válida son exactamente las T consultas. Go básico puede conservar O(W) bytes del contador, siendo W su longitud; los analizadores optimizados conservan sus búferes acotados.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1352_number_theory.cpp](1352_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(T) | AC | 0.015 s | 116 KB | 11340287 |
| [1352_number_theory.go](1352_number_theory.go) | Go 1.14 x64 | number_theory | O(T) | AC | 0.015 s | 1124 KB | 11340838 |
| [1352_number_theory.java](1352_number_theory.java) | Java 1.8 | number_theory | O(T) | AC | 0.078 s | 592 KB | 11340288 |
| [1352_number_theory.py](1352_number_theory.py) | Python 3.12 x64 | number_theory | O(T) | AC | 0.062 s | 384 KB | 11340295 |
| [1352_number_theory.rs](1352_number_theory.rs) | Rust 1.75 x64 | number_theory | O(T) | AC | 0.015 s | 220 KB | 11340290 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1352_number_theory_optimized.rs](1352_number_theory_optimized.rs) | Rust 1.75 x64 | number_theory | O(T) time; O(1) auxiliary space | AC | 0.015 s | 56 KB | 11340841 |
| [1352_parsing_optimized.go](1352_parsing_optimized.go) | Go 1.14 x64 | parsing | O(T) | AC | 0.015 s | 796 KB | 11340847 |
| [1352_number_theory_parsing_optimized.java](1352_number_theory_parsing_optimized.java) | Java 1.8 | number_theory, parsing | O(T) time; O(1) auxiliary space | AC | 0.046 s | 476 KB | 11340291 |

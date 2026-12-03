# 1493. Un billete vecino afortunado

[Timus 1493](https://acm.timus.ru/problem.aspx?space=1&num=1493) · dificultad 47 · implementation

Problema original de Vladimir Yakovlev, del Decimotercer Campeonato por Equipos de Programación para Escolares de la Región de Sverdlovsk, 14 de octubre de 2006.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Accepted de la revisión actual de comentarios.** `1493_math_parsing.go` — #11335460, 0.015 s / 792 KB. Los algoritmos ejecutables no cambian. Cada par de tiempo y memoria procede de un único envío del código exacto; las comparaciones anteriores son históricas.

**Verificación actual del código fuente.** Las tablas actuales vinculan los archivos revisados con envíos Accepted cuyo código está verificado. Las notas anteriores sobre envíos pendientes o filas históricas describen el estado previo al reenvío; sus afirmaciones de espera de Accepted quedan sustituidas por esta verificación. El tiempo y la memoria de cada fila actual proceden de su único envío indicado. Las versiones sencillas separadas se conservan por claridad y no son objetivos de optimización.

## Tarea

Un billete tiene un número de seis cifras, contando los ceros iniciales;
es afortunado si sus tres primeras cifras y sus tres últimas suman lo
mismo. Las dos sumas del billete dado difieren exactamente en uno. Hay
que escribir «Yes» si el billete anterior o el siguiente es afortunado,
y «No» en otro caso.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

Las seis cifras del billete.

## Salida

«Yes» o «No».

## Comprobación

Se compara toda la salida quitando solo el espacio en blanco final. La respuesta es `Yes` o `No` respetando las mayúsculas; se rechazan espacios iniciales, tokens extra y otros caracteres.

## Ejemplos

### Ejemplo 1

Entrada:

```
123124
```

Salida:

```
Yes
```

### Ejemplo 2

Entrada:

```
427129
```

Salida:

```
No
```

### Ejemplo 3

Entrada:

```
003004
```

Salida:

```
Yes
```

## Solución

Se comprueban los enteros anterior y siguiente y las sumas de sus mitades de tres cifras; los ceros iniciales no aportan nada. Las sumas originales difieren, así que la entrada no es 000000 ni 999999 y ambos vecinos son válidos. Recalcular sus sumas trata todos los acarreos y préstamos. Python sencillo forma cadenas de seis cifras; C++, Go, Java y Rust usan divisiones y restos. Para billetes de seis cifras fijas, tiempo y estado aritmético auxiliar son O(1): como máximo dos vecinos, seis cifras y una respuesta breve. Los lectores completos de Python y Rust retienen además I bytes; los contenedores de dos elementos y las cadenas Python de seis caracteres están acotados, no crecen con el valor del número.

Detalles a tener en cuenta:

- el número puede empezar por ceros, y también son cifras (prueba 03);
  una lectura que toma un 0 inicial como prefijo octal falla;
- un acarreo o un préstamo a través del centro cambia las dos mitades,
  como de 100000 a 099999 (pruebas 06, 08, 09);
- los vecinos 000000 y 999999 también son billetes afortunados
  (pruebas 04, 05).

## Soluciones optimizadas

Las soluciones optimizadas (Java, Rust) comprueban los mismos dos
vecinos sin comprobar el rango: el billete no es 000000 ni 999999, así
que los dos vecinos son billetes. Rust escribe la respuesta como una
cadena de bytes con `write_all`: 0.031 s en lugar de 0.062 s, con la
misma memoria.

La solución optimizada en Java analiza las seis cifras byte a byte desde
`System.in` en lugar de usar `Scanner`: 0.078 s en lugar de 0.140 s y
308 KB en lugar de 1596 KB.

Calcular las sumas de dígitos mediante divisiones y restos, sin construir cadenas decimales de los números vecinos. El envío aceptado 11302025 tardó 0.078 s y usó 372 KB. La versión sencilla tardó 0.062 s y usó 376 KB. El tiempo registrado es mayor que el de la versión sencilla.

### Nuevas versiones aceptadas

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

`1493_math_parsing.go` calcula una vez las sumas de ambas mitades y actualiza los vecinos con acarreos, préstamos y límites exactos. Analiza el entero decimal directamente con un búfer acotado que se rellena. La salida es el segmento de bytes elegido `Yes`/`No`; el bucle avanza tras escrituras parciales. No hay formateador numérico general ni búfer de respuesta reutilizado. Solo cambian factores constantes de la misma prueba de billetes de anchura fija.

Accepted #11329147 (Go 1.14 x64): **0.015 s / 792 KB**. Comparación archivada: `1493_implementation.go` (Go 1.14 x64) — 0.031 s / 1064 KB (#11287207).

## Notas por lenguaje

Python sencillo usa cadenas de seis caracteres; las variantes aritméticas evitan esas cadenas temporales. Java sustituye Scanner por entrada de bytes; Rust optimizado omite límites redundantes y escribe bytes literales. Estos detalles no cambian el algoritmo O(1) de anchura fija. Se conservan las mediciones emparejadas, incluida la ejecución Python optimizada más lenta que la sencilla.

Pendiente de validar el código exacto: `1493_math_parsing.go` corrige el comentario de salida y da nombre al ancho existente de tres cifras de cada mitad. Valores y ramas del algoritmo no cambian. Accepted #11329147 y la tabla corresponden a los bytes anteriores; esta revisión requiere Accepted nuevo.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1493_implementation.cpp](1493_implementation.cpp) | G++ 13.2 x64 | implementation | O(1) | AC | 0.015 s | 124 KB | 11287206 |
| [1493_implementation.go](1493_implementation.go) | Go 1.14 x64 | implementation | O(1) | AC | 0.031 s | 1064 KB | 11287207 |
| [1493_implementation.java](1493_implementation.java) | Java 1.8 | implementation | O(1) | AC | 0.140 s | 1596 KB | 11287209 |
| [1493_implementation.py](1493_implementation.py) | Python 3.12 x64 | implementation | O(1) | AC | 0.062 s | 376 KB | 11287208 |
| [1493_implementation.rs](1493_implementation.rs) | Rust 1.75 x64 | implementation | O(1) | AC | 0.062 s | 224 KB | 11287210 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1493_implementation_optimized.java](1493_implementation_optimized.java) | Java 1.8 | implementation | O(1) | AC | 0.078 s | 308 KB | 11303750 |
| [1493_implementation_optimized.rs](1493_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(1) | AC | 0.031 s | 224 KB | 11303611 |
| [1493_implementation_optimized.py](1493_implementation_optimized.py) | Python 3.12 x64 | implementation | O(1) | AC | 0.078 s | 372 KB | 11302025 |
| [1493_math_parsing.go](1493_math_parsing.go) | Go 1.14 x64 | math, parsing | O(1) | AC | 0.015 s | 792 KB | 11335460 |

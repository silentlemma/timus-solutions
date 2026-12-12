# 1493. Un billete vecino afortunado

[Timus 1493](https://acm.timus.ru/problem.aspx?space=1&num=1493) · dificultad 47 · implementation

Problema original de Vladimir Yakovlev, del Decimotercer Campeonato por Equipos de Programación para Escolares de la Región de Sverdlovsk, 14 de octubre de 2006.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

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

Java y Rust optimizados comprueban los mismos dos vecinos sin límites redundantes: la entrada válida no es 000000 ni 999999, por lo que ambos vecinos son billetes. Rust escribe la respuesta elegida como bytes literales con `write_all`.

La solución optimizada en Java analiza las seis cifras byte a byte desde `System.in` en lugar de `Scanner`.

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

versión optimizada en Go calcula una vez las sumas de ambas mitades y actualiza los vecinos con acarreos, préstamos y límites exactos. Analiza el entero decimal directamente con un búfer acotado que se rellena. La salida es el segmento de bytes elegido `Yes`/`No`; el bucle avanza tras escrituras parciales. No hay formateador numérico general ni búfer de respuesta reutilizado. Solo cambian factores constantes de la misma prueba de billetes de anchura fija.

Comparaciones registradas: Java: menos tiempo y memoria; Rust: menos tiempo con igual memoria; Go: menos tiempo y memoria. Son observaciones de mediciones emparejadas del juez, no garantía de aceleración portable.

## Notas por lenguaje

Las implementaciones básicas legibles ya proporcionan cobertura que cumple los criterios con fuentes verificadas para Python; esas familias no necesitan otro archivo rápido. Las tablas conservan el Accepted propio y las mediciones emparejadas de cada implementación restante.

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
| [1493_math_parsing_optimized.go](1493_math_parsing_optimized.go) | Go 1.14 x64 | math, parsing | O(1) | AC | 0.015 s | 792 KB | 11335460 |

# 1083. Un factorial con k signos de exclamación

[Timus 1083](https://acm.timus.ru/problem.aspx?space=1&num=1083) · dificultad 68 · math

Problema original de Oleg Kats, de la Tercera Competición por Equipos de Programación para Escolares de la Región de Sverdlovsk, 4 de marzo de 2001.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Verificación actual del código fuente.** Las tablas actuales vinculan los archivos revisados con envíos Accepted cuyo código está verificado. Las notas anteriores sobre envíos pendientes o filas históricas describen el estado previo al reenvío; sus afirmaciones de espera de Accepted quedan sustituidas por esta verificación. El tiempo y la memoria de cada fila actual proceden de su único envío indicado. Las versiones sencillas separadas se conservan por claridad y no son objetivos de optimización.

## Tarea

Con `k` signos de exclamación, `n!…!` es el producto `n(n − k)(n − 2k)…`
que termina en `n mod k`, o en `k` cuando `k` divide a `n`. Por ejemplo,
`10!!! = 10 · 7 · 4 · 1`. Dados `n` (`1 ≤ n ≤ 10`) y `k` signos
(`1 ≤ k ≤ 20`), imprime el valor.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

`n`, un espacio y luego `k` signos de exclamación.

## Salida

El valor de `n!…!`.

## Evaluación

La salida se compara token a token; los espacios en blanco de más no
importan.

## Ejemplos

### Ejemplo 1

Entrada:

```
7 !!
```

Salida:

```
105
```

## Solución

Los dos finales de la definición son el último término positivo de
`n, n − k, n − 2k, …`, así que se multiplican los términos mientras sean
positivos. `O(ceil(n/k))`.

Hay exactamente ceil(n/k) factores, incluido uno si k>n. Sea I el
número de bytes leídos: tiempo total O(I+ceil(n/k)). Con formato
prescrito y n<=10 es O(k+ceil(n/k)), no solo O(n/k). La aritmética
usa O(1) palabras acotadas; versiones con token/entrada completa
retienen O(I), contadores por flujo solo búferes acotados.

Detalles a tener en cuenta:

- `k` no es un número en la entrada sino la longitud de la cadena de
  signos;
- cuando `k ≥ n` hay un solo factor, el propio `n`;
- el mayor valor es `10! = 3 628 800`, que cabe en enteros de 32 bits.

Las respuestas se comprobaron con una lectura directa de la definición
con sus dos finales.

## Soluciones optimizadas

La solución optimizada en C++ lee `n` con `scanf` y después cuenta los
caracteres `!` uno a uno con `getchar` hasta el final de la entrada, en
lugar de leer los signos como una cadena con `iostream`: 128 KB en lugar
de 396 KB, con el mismo tiempo.

La solución optimizada en Java lee la entrada en bloques de 1 KB,
analiza `n` a mano y cuenta los signos de exclamación byte a byte en
lugar de usar `Scanner`: 0.093 s en lugar de 0.125 s y 360 KB en lugar
de 1544 KB.


`1083_math_parsing_optimized.go`. Se leen el número y las marcas con un autómata compacto en flujo. Se conserva el producto descendente y se convierte el resultado acotado en un búfer de pila. Se completan las escrituras antes de terminar, sin cadenas de tokens ni formato numérico general.

Este código exacto tiene su propio Accepted y cumple los [criterios compartidos](../../RATING_CRITERIA.md). El tiempo y la memoria siguientes proceden de una misma ejecución; las mediciones repetidas pueden variar. Se conservan las versiones sencillas y optimizadas distintas existentes.

Accepted #11329519 (Go 1.14 x64): **0.015 s / 280 KB**.

La revisión actual de 1083_math_parsing_optimized.go solo nombra las
capacidades intactas de entrada 256 bytes y salida 24 bytes. Accepted
#11329519 (0.015 s / 280 KB) corresponde a la revisión anterior; esta
revisión de constantes espera su propio Accepted del fuente exacto.
Se conservan multifactorial, bases significativas y comentarios.

## Notas por lenguaje

- Las soluciones simples en C++, Go, Java y Rust leen los signos como un
  solo token y toman su longitud; Python cuenta los caracteres `!` tras el
  espacio.

Leer el número inicial y los signos de exclamación como bytes y multiplicar los factores del rango descendente. El envío aceptado 11302102 tardó 0.078 s y usó 328 KB. La versión sencilla tardó 0.093 s y usó 340 KB.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1083_math.cpp](1083_math.cpp) | G++ 13.2 x64 | math | O(k + ceil(n/k)) | AC | 0.015 s | 396 KB | 11279022 |
| [1083_math.go](1083_math.go) | Go 1.14 x64 | math | O(k + ceil(n/k)) | AC | 0.031 s | 1076 KB | 11279024 |
| [1083_math.java](1083_math.java) | Java 1.8 | math | O(k + ceil(n/k)) | AC | 0.125 s | 1544 KB | 11279029 |
| [1083_math.py](1083_math.py) | Python 3.12 x64 | math | O(k + ceil(n/k)) | AC | 0.093 s | 340 KB | 11279027 |
| [1083_math.rs](1083_math.rs) | Rust 1.75 x64 | math | O(k + ceil(n/k)) | AC | 0.015 s | 232 KB | 11279031 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1083_math_optimized.cpp](1083_math_optimized.cpp) | G++ 13.2 x64 | math | O(k + ceil(n/k)) | AC | 0.015 s | 128 KB | 11303546 |
| [1083_math_optimized.java](1083_math_optimized.java) | Java 1.8 | math | O(k + ceil(n/k)) | AC | 0.093 s | 360 KB | 11303706 |
| [1083_math_optimized.py](1083_math_optimized.py) | Python 3.12 x64 | math | O(k + ceil(n/k)) | AC | 0.078 s | 328 KB | 11302102 |
| [1083_math_parsing_optimized.go](1083_math_parsing_optimized.go) | Go 1.14 x64 | math, parsing | O(k + ceil(n/k)) time; O(1) space | AC | 0.031 s | 316 KB | 11330990 |

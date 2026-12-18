# 1243. Resto al formar grupos de siete

[Timus 1243](https://acm.timus.ru/problem.aspx?space=1&num=1243) · dificultad 49 · math

Problema original de Stanislav Vasilyev, del Concurso Individual de la Universidad Estatal de los Urales, 1 de marzo de 2003.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Dados N objetos iguales (1 ≤ N ≤ 10⁵⁰), forma tantos grupos completos
de siete como sea posible. Imprime cuántos objetos sobran.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

N.

## Salida

N mod 7.

## Evaluación

`tests/tests.json` usa `tokens`: exactamente un token decimal igual a N mod 7 en 0..6. Se ignoran blancos/saltos alrededor; fallan tokens extra u otra escritura como 03. Se cubren ambos lados del límite unsigned 64 y el máximo 10^50.

## Ejemplos

### Ejemplo 1

Entrada:

```
10000000000000000000
```

Salida:

```
3
```

## Solución

La respuesta es el resto de dividir N entre 7, pero N tiene hasta 51
cifras, mucho más de 64 bits. Leyendo N como cadena y guardando solo el
resto de su prefijo se obtiene cifra a cifra:
`rest = (rest · 10 + cifra) mod 7`. `O(len N)`.

Detalles a tener en cuenta:

- Veinte cifras siempre exceden signed 64, pero algunas caben en unsigned 64:10000000000000000000 y18446744073709551615 sí, 18446744073709551616 no. Ningún tipo de 64 bits cubre todo el dominio. El máximo 10^50 tiene 51 cifras; se necesita una cadena o un recorrido con resto acotado.

D es el número de cifras e I los bytes de entrada.

Espacio de las implementaciones conservadas, incluyendo entrada y salida: C++/Go/Java/Python (básicas): `O(D)`; Rust (básicas): `O(I)`; C++/Go (alternativa separada conservada): `O(1)`; Rust (alternativa separada conservada): `O(I)`. I indica bytes de entrada; N/n es el número de elementos, D el número de dígitos o nombres distintos definido arriba, L la longitud de texto/línea correspondiente y B un búfer fijo o del token más largo. Los campos canónicos acotados pueden hacer constante la parte de entrada. El algoritmo matemático y las cotas temporales de las tablas no cambian.

La entrada tiene como máximo 51 dígitos decimales, es decir, 167 bits; la conversión exacta de Python se usa solo en este dominio acotado.

## Soluciones optimizadas

C++ optimizado procesa cifras decimales con `getchar`, actualizando el resto como (rest*10+digit)%7, y emite la cifra del resultado y un salto mediante `putchar`. Nunca guarda el número completo.

Go optimizado lee cifras desde un lector de 128 bytes en lugar de guardar el número como cadena mediante `fmt.Scan`. Emite la cifra y el salto como dos bytes.

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

versión optimizada en Rust mantiene la recurrencia, lee toda la entrada en Vec<u8>, filtra dígitos ASCII y escribe directamente los dos bytes de respuesta. Evita formato numérico general, pero aún guarda toda la entrada. Se conserva Rust sencillo basado en String.

## Notas por lenguaje

Las implementaciones básicas legibles ya proporcionan cobertura que cumple los criterios con fuentes verificadas para Python; esas familias no necesitan otro archivo rápido. Las tablas conservan el Accepted propio y las mediciones emparejadas de cada implementación restante.

El par C++ empata tras aplicar el mínimo de tiempo compartido, y la entrega optimizada registra menos memoria. Estas observaciones justifican su papel sin demostrar una aceleración general.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1243_math.cpp](1243_math.cpp) | G++ 13.2 x64 | math | O(len N) | AC | 0.015 s | 380 KB | 11283900 |
| [1243_math.go](1243_math.go) | Go 1.14 x64 | math | O(len N) | AC | 0.046 s | 1060 KB | 11283901 |
| [1243_math.java](1243_math.java) | Java 1.8 | math | O(len N) | AC | 0.078 s | 400 KB | 11283907 |
| [1243_math.py](1243_math.py) | Python 3.12 x64 | math | O(len N) | AC | 0.046 s | 328 KB | 11283905 |
| [1243_math.rs](1243_math.rs) | Rust 1.75 x64 | math | O(len N) | AC | 0.046 s | 216 KB | 11283909 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1243_math_optimized.cpp](1243_math_optimized.cpp) | G++ 13.2 x64 | math | O(len N) | AC | 0.001 s | 84 KB | 11303584 |
| [1243_math_optimized.go](1243_math_optimized.go) | Go 1.14 x64 | math | O(len N) | AC | 0.015 s | 912 KB | 11303729 |
| [1243_math_optimized.rs](1243_math_optimized.rs) | Rust 1.75 x64 | math | O(len N) | AC | 0.031 s | 192 KB | 11328705 |

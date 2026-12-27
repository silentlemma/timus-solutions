# 1407. Un-dos, un-dos

[Timus 1407](https://acm.timus.ru/problem.aspx?space=1&num=1407) · dificultad 388 · constructive

Problema original de Sergey Pupyrev, del Duodécimo Campeonato por Equipos de Programación para Escolares de la Región de Sverdlovsk, 15 de octubre de 2005.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Para 1 ≤ N ≤ 100, hay que imprimir un número de a lo sumo 10 000 cifras,
todas 1 o 2, divisible por 2ᴺ, o «No solution» si no existe.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

El número N.

## Salida

Un número así; se acepta cualquiera.

## Evaluación

El verificador acepta cualquier número de 1 a 10000 dígitos, todos 1 o 2, divisible por `2^N`. Rechaza la salida adicional.

## Ejemplos

### Ejemplo 1

Entrada:

```
6
```

Salida:

```
122112
```

## Solución

Siempre hay uno de exactamente N cifras, construido desde la derecha.
Sea aₖ de k cifras 1 y 2 divisible por 2ᵏ; se pone delante la cifra d:
d·10ᵏ + aₖ = 2ᵏ·(d·5ᵏ + aₖ / 2ᵏ). Como 5ᵏ es impar, exactamente una de
d = 1 y d = 2 hace par el paréntesis, lo que da aₖ₊₁ divisible por
2ᵏ⁺¹. Se empieza de la nada y se repite N veces. `O(N²)` en Go/Java,
`O(N³)` en Python.

Solo los N + 1 bits más bajos deciden la elección, así que C++ y Rust
guardan el número en 128 bits y dejan que las sumas den la vuelta; Go y
Java usan enteros grandes y miran el bit encendido más bajo.

Detalles a tener en cuenta:

- la respuesta nunca es «No solution»;
- 2¹⁰⁰ pasa de 64 bits con mucho (pruebas 07 a 09).

Históricamente se comprobó cada N de 1 a 100 con una construcción divisible de N cifras. Las pruebas actuales usan el verificador semántico de Evaluación: aceptan cualquier respuesta de 1..10000 unos/doses divisible por 2^N, incluso una más corta como 112 para N=4. No exigen igualdad exacta con la construcción única de N cifras.

## Soluciones optimizadas

Java y Rust optimizados conservan la construcción de derecha a izquierda con el valor y la siguiente potencia de diez módulo 2¹²⁸. Tras k posiciones, los k bits inferiores son cero y el bit k decide el dígito siguiente. Como N ≤ 100, se retienen todos los bits consultados. Java usa dos palabras de 64 bits con acarreo y multiplicación explícitos; Rust usa operaciones wrapping de u128. Los dígitos van directamente al búfer de respuesta. En este dominio acotado cuesta O(N) tiempo, O(N) para la respuesta y O(1) estado aritmético; no es una afirmación de ancho fijo para N ilimitado. Las bases legibles C++, Go y Python ya cumplen y cubren sus lenguajes sin copias optimizadas.

## Notas por lenguaje

Las filas actuales ligadas al código exacto siguen los [criterios compartidos](../../../docs/RATING_CRITERIA.md). Go básico usa enteros de precisión arbitraria y Python básico prueba los dos dígitos mediante restos de enteros grandes. Se conservan estos algoritmos didácticos. Java y Rust modulares ofrecen alternativas rápidas dentro del exponente acotado.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1407_constructive.cpp](1407_constructive.cpp) | G++ 13.2 x64 | constructive | O(N) | AC | 0.015 s | 188 KB | 11286054 |
| [1407_constructive.go](1407_constructive.go) | Go 1.14 x64 | constructive | O(N^2) | AC | 0.015 s | 1140 KB | 11286055 |
| [1407_constructive.java](1407_constructive.java) | Java 1.8 | constructive | O(N^2) | AC | 0.109 s | 1668 KB | 11286057 |
| [1407_constructive.py](1407_constructive.py) | Python 3.12 x64 | constructive | O(N^3) | AC | 0.078 s | 416 KB | 11286056 |
| [1407_constructive.rs](1407_constructive.rs) | Rust 1.75 x64 | constructive | O(N) | AC | 0.046 s | 216 KB | 11286058 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1407_constructive_optimized.rs](1407_constructive_optimized.rs) | Rust 1.75 x64 | constructive | O(N) | AC | 0.015 s | 188 KB | 11310807 |
| [1407_constructive_optimized.java](1407_constructive_optimized.java) | Java 1.8 | constructive | O(N) time; O(N) answer space | AC | 0.078 s | 324 KB | 11331218 |

# 1149. Escribir una expresión anidada de senos

[Timus 1149](https://acm.timus.ru/problem.aspx?space=1&num=1149) · dificultad 61 · strings

Problema original de Vladimir Gladkov, del campeonato de programación por equipos de los Urales, Perm, abril de 2001, ronda de prueba.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Sea `Aₙ = sin(1−sin(2+sin(3−…sin(n)…)))`, con los signos alternando menos
y más, y `S_N = (…((A₁+N)A₂+N−1)A₃+…+2)A_N+1`. Para `1 ≤ N ≤ 200`, imprime
el texto de `S_N` exactamente como en el ejemplo, sin espacios.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

`N`.

## Salida

La expresión `S_N`.

## Evaluación

Las pruebas comparan tokens exactamente (`tests/tests.json`). La
expresión debe igualar la referencia como un token: espacios externos
irrelevantes, pero espacios internos separan tokens y fallan. No se
evalúan numéricamente los senos.

## Ejemplos

### Ejemplo 1

Entrada:

```
6
```

Salida:

```
(((((sin(1)+6)sin(1-sin(2))+5)sin(1-sin(2+sin(3)))+4)sin(1-sin(2+sin(3-sin(4))))+3)sin(1-sin(2+sin(3-sin(4+sin(5)))))+2)sin(1-sin(2+sin(3-sin(4+sin(5-sin(6))))))+1
```

## Solución

Solo se pide el texto; no se calcula nada. `Aₙ` es `sin(1`, luego para
cada `k` siguiente el signo (menos tras un número impar, más tras uno par)
y `sin(k`, y al final `n` paréntesis de cierre. `S_N` empieza con `N − 1`
paréntesis de apertura; luego, para `i` de 1 a `N`, contiene `Aᵢ`, un más,
el número `N − i + 1` y un paréntesis de cierre tras cada parte menos la
última. La salida tiene unos `4·N²` caracteres, 165 mil para `N = 200`,
construidos en una sola cadena. `O(N²)`.

Sea D el número de caracteres emitidos. Cinco de las seis versiones básicas guardan toda
la respuesta: O(D+N) caracteres/elementos, incluidas partes y cadena
unida de Python; un seno temporal tiene O(N) caracteres con N<=200.
Rust añade I bytes de entrada y Python su línea. Python alternativo
emite piezas, pero retiene prefijo creciente y fragmento actual: O(N)
caracteres, no O(1). C++ alternativo emite con estado numérico/stdio
fijo; Java usa búfer fijo de 4096 bytes y recursión decimal de hasta
tres niveles. Trabajo de salida O(D); O(N²) de tablas usa ancho de
hasta tres cifras. Sin acotar ancho, D=Theta(N² log(N+1)).

Detalles a tener en cuenta:

- el signo tras `k` depende de `k`, no de la profundidad del seno;
- la última parte `A_N+1` no lleva paréntesis de cierre;
- para `N = 1` la respuesta es simplemente `sin(1)+1`;
- no hay espacios en ningún sitio.

Las respuestas se compararon en todas las pruebas con una segunda
construcción que envuelve la expresión de dentro hacia fuera, `(S)Aᵢ+…`,
con `Aᵢ` construido por recursión.

Alternativa básica Python en flujo: Python alternativo emite cada fragmento mientras amplía el prefijo seno anterior, reteniendo ese prefijo y el fragmento actual. Ambas versiones Python cumplen los criterios comunes; las mediciones proceden de ejecuciones distintas y no garantizan una aceleración portable.

## Soluciones optimizadas

C++ optimizado usa `scanf`, `printf` y `putchar` en lugar de `iostream` y emite la expresión por fragmentos, sin retener una `std::string` completa.

Java optimizado analiza bytes en lugar de Scanner y escribe mediante un búfer fijo de 4096 bytes.

Comparaciones registradas: C++: igual tiempo con menos memoria; Java: menos tiempo y memoria. Son observaciones de mediciones emparejadas del juez, no garantía de aceleración portable.

## Notas por lenguaje

- La construcción Python que acumula toda la respuesta une fragmentos; sus equivalentes C++, Go, Java y Rust usan cadenas o constructores. La alternativa básica Python adicional emite fragmentos en flujo.

Las tablas siguen la [política de implementaciones](../../IMPLEMENTATION_POLICY.md). La básica conserva soluciones legibles y algoritmos diferentes útiles; una base que cumple ya cubre su lenguaje. Las filas optimizadas se eligen primero por tiempo registrado y luego por menor memoria a igual tiempo. Los nombres históricos no determinan el papel en la tabla.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1149_strings.cpp](1149_strings.cpp) | G++ 13.2 x64 | strings | O(N²) | AC | 0.015 s | 768 KB | 11280016 |
| [1149_strings.go](1149_strings.go) | Go 1.14 x64 | strings | O(N²) | AC | 0.015 s | 2976 KB | 11280150 |
| [1149_strings.java](1149_strings.java) | Java 1.8 | strings | O(N²) | AC | 0.125 s | 4356 KB | 11280213 |
| [1149_strings.py](1149_strings.py) | Python 3.12 x64 | strings | O(N²) | AC | 0.046 s | 780 KB | 11280177 |
| [1149_strings.rs](1149_strings.rs) | Rust 1.75 x64 | strings | O(N²) | AC | 0.015 s | 636 KB | 11280243 |
| [1149_strings_implementation.py](1149_strings_implementation.py) | Python 3.12 x64 | strings | O(N²) | AC | 0.062 s | 384 KB | 11303717 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1149_strings_optimized.cpp](1149_strings_optimized.cpp) | G++ 13.2 x64 | strings | O(N²) | AC | 0.015 s | 128 KB | 11303572 |
| [1149_strings_optimized.java](1149_strings_optimized.java) | Java 1.8 | strings | O(N²) | AC | 0.046 s | 372 KB | 11303716 |

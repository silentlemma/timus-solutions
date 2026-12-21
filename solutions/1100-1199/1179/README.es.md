# 1179. La base en la que un texto contiene más números

[Timus 1179](https://acm.timus.ru/problem.aspx?space=1&num=1179) · dificultad 295 · strings

Problema original de Pavel Atnashev, del Tercer Concurso Individual de Programación de la Universidad Estatal de los Urales, Ekaterimburgo, 16 de febrero de 2002.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un texto de hasta 1 MB consta de dígitos, letras latinas mayúsculas,
espacios y saltos de línea; las letras son dígitos de `A = 10` a `Z = 35`.
En base `K`, un número es una racha máxima de caracteres que son dígitos
de la base `K`. Hay que hallar la base `K` de 2 a 36 en la que el texto
tiene más números, la menor en caso de empate, y esa cantidad.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

El texto.

## Salida

`K` y el número de números.

## Evaluación

El verificador local separa la salida por espacios en blanco. Exige exactamente dos tokens en orden y compara su texto de forma exacta, de modo que los ceros iniciales adicionales cuentan como error.

## Ejemplos

### Ejemplo 1

Entrada:

```
B1CB1CB1
ZBZ B
```

Salida:

```
12 5
```

## Solución

Probar cada base `k=2..36` por separado. Recorrer el texto recordando si
el carácter anterior era un dígito válido. Un número comienza exactamente
en un dígito precedido por un separador. Así se cuenta una vez cada tramo
máximo, incluido el que empieza al principio. Actualizar solo al aumentar
el máximo conserva la menor base en empates. Tiempo `O(35L)`, espacio `O(L)`.

Python hace el mismo recorrido con operaciones nativas de bytes: antepone
un separador, traduce a cero (separador) o uno (dígito) y cuenta `01`, patrón
que no puede solaparse consigo mismo. Amplía la tabla al crecer la base.
Texto vacío o sin dígitos produce `2 0`; espacios y saltos separan números,
y `Z` es dígito en base 36.

## Soluciones optimizadas

Los separadores y el vecino imaginario inicial valen 36. El par (a,b) inicia un número exactamente en las bases de [max(2,b+1),a]. Para un intervalo no vacío se suma uno al inicio y se resta uno tras el final. Las sumas prefijas dan los recuentos. Se conserva el primer máximo en orden creciente de bases. C++, Go y Rust cuentan primero los pares en O(L+37²). Java y Python actualizan los extremos al leer y conservan el valor anterior entre bloques en O(L+36).

Estas diferencias se observan al comparar los registros de las tablas con las versiones básicas. Un solo intervalo del reloj no demuestra una aceleración reproducible.

- **C++** — menos tiempo, menos memoria.
- **Go** — menos tiempo, más memoria.
- **Python** — menos tiempo, menos memoria.
- **Java** — menos tiempo, menos memoria.
- **Rust** — menos tiempo, menos memoria.

## Notas por lenguaje

Las versiones rápidas en C++, Java y Python leen por flujo con espacio fijo. Go y Rust guardan O(L) bytes. Otra versión básica de Python cuenta por separado cada par decreciente de bytes en tiempo total O(37²L) y espacio O(L). Los bytes distintos impiden que un par se solape consigo mismo.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1179_bruteforce_strings.cpp](1179_bruteforce_strings.cpp) | G++ 13.2 x64 | bruteforce, strings | O(35 L) time; O(L) space | AC | 0.171 s | 2836 KB | 11309345 |
| [1179_bruteforce_strings.go](1179_bruteforce_strings.go) | Go 1.14 x64 | bruteforce, strings | O(35 L) time; O(L) space | AC | 0.203 s | 3136 KB | 11309346 |
| [1179_bruteforce_strings.java](1179_bruteforce_strings.java) | Java 1.8 | bruteforce, strings | O(35 L) time; O(L) space | AC | 0.406 s | 3464 KB | 11309350 |
| [1179_bruteforce_strings.py](1179_bruteforce_strings.py) | Python 3.12 x64 | bruteforce, strings | O(35 L) time; O(L) space | AC | 0.218 s | 3128 KB | 11309344 |
| [1179_bruteforce_strings.rs](1179_bruteforce_strings.rs) | Rust 1.75 x64 | bruteforce, strings | O(35 L) time; O(L) space | AC | 0.031 s | 2128 KB | 11309349 |
| [1179_strings.py](1179_strings.py) | Python 3.12 x64 | strings | O(37^2 L) time; O(L) space | AC | 0.640 s | 3100 KB | 11283287 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1179_strings_optimized.cpp](1179_strings_optimized.cpp) | G++ 13.2 x64 | strings | O(L+37^2) time | AC | 0.031 s | 116 KB | 11283281 |
| [1179_strings_optimized.go](1179_strings_optimized.go) | Go 1.14 x64 | strings | O(L+37^2) time | AC | 0.015 s | 3160 KB | 11283283 |
| [1179_strings_optimized.py](1179_strings_optimized.py) | Python 3.12 x64 | strings | O(L+36) time; bounded block/table space | AC | 0.203 s | 496 KB | 11343998 |
| [1179_strings_optimized.java](1179_strings_optimized.java) | Java 1.8 | strings | O(L+36) time; bounded block/table space | AC | 0.140 s | 404 KB | 11343997 |
| [1179_strings_optimized.rs](1179_strings_optimized.rs) | Rust 1.75 x64 | strings | O(L+37^2) time | AC | 0.015 s | 2124 KB | 11283294 |

# 1688. La primera cuenta que supera la parte del presupuesto

[Timus 1688](https://acm.timus.ru/problem.aspx?space=1&num=1688) · dificultad 134 · implementation

Problema original de Alexander Ipatov, del X Campeonato Abierto Individual de la Universidad Estatal de los Urales, 28 de febrero de 2009.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Tres miembros de un equipo piden lo mismo y uno de ellos paga siempre
la cuenta. Otro miembro puede irse en cuanto lo pagado por su parte, un
tercio de cada cuenta, supere n. Dadas las cuentas en orden, decir
después de qué visita ocurre.

Límite de tiempo: 0,5 segundos. Memoria: 64 MB.

## Entrada

La primera línea contiene n y m (1 ≤ n ≤ 2 · 10⁹; 0 ≤ m ≤ 3000). Cada una de las siguientes m líneas contiene una cuenta, un entero de 1
a 2 · 10⁶.

## Salida

«Free after x times.» para la primera visita x así, o «Team.GOV!» si
nunca ocurre.

## Evaluación

El manifiesto elige comparación exacta de texto: la lectura normaliza CRLF y CR a LF; después se quitan blancos finales de cada salida completa y se compara el resto. Importan mayúsculas, puntuación y espacios internos de las dos respuestas. Los ejemplos se eligieron de forma independiente para el repositorio. El manifiesto registra los casos guardados y generados con semilla; las respuestas generadas proceden de la referencia C++ legible.

## Ejemplos

### Ejemplo 1

Entrada:

```
3 4
3
3
3
1
```

Salida:

```
Free after 4 times.
```

### Ejemplo 2

Entrada:

```
4 4
3
3
3
1
```

Salida:

```
Team.GOV!
```

## Solución

Se lleva la suma acumulada de las cuentas. La parte total / 3 supera n
exactamente cuando total > 3 n, lo que evita fracciones; se para en la
primera visita en que se cumple. `O(m)`.

El espacio depende de la lectura. C++ y Go didácticos leen un cargo cada vez y conservan O(1) escalares más stdio/lector Go fijo de 4096 bytes. Java didáctico retiene todo en StringBuilder y String para StringTokenizer: O(I) caracteres para entrada de longitud I. Python didáctico lee/separa todo, con cadenas temporales y lista de m+2 enteros; Rust didáctico conserva String y Vec<i64> de m+2 elementos. Estos dos usan O(I+m), no espacio constante; salir pronto no elimina la lectura inicial. Trabajo aritmético O(m), o O(I+m) con lectura de caracteres; salida O(log(m+1)+1) caracteres.

La alternativa Python conserva una línea y sus tokens en vez de toda la entrada: O(L) espacio adicional para la longitud máxima L, más generador, escalares y búferes. Es pequeño con un cargo acotado por línea, pero no es O(1) incondicional para agrupación o relleno arbitrarios. Esta alternativa consume los m cargos. Una menor memoria medida no demuestra mayor rapidez.

Trampas:

- 3 n llega a 6 · 10⁹ y la suma también: hacen falta enteros de 64 bits
  (test 06);
- una parte igual a n no basta, la comparación es estricta (tests 04
  y 06).

Pruebas independientes suman participaciones racionales exactas en vez de comparar con el umbral multiplicado de la implementación.

## Soluciones optimizadas

La alternativa Python obtiene tokens línea a línea de un generador sobre `sys.stdin.buffer`, en vez de leer toda la entrada y convertirla en una lista de hasta 3002 enteros. La condición de la suma acumulada coincide con la versión básica legible.

Las dos implementaciones Python conservadas tienen el mismo tiempo registrado. La variante de lectura incremental reduce el almacenamiento de entrada, pero su menor memoria medida queda por debajo del umbral usado por la política común para comparar memoria. Es una implementación incremental aceptada distinta, no una prueba de aceleración ni una regla independiente de admisión por porcentaje.

## Notas por lenguaje

Según los [criterios comunes](../../RATING_CRITERIA.md), la implementación básica legible ya cubre cada familia de lenguajes. Solo Go usa al menos 1024 KB y compara tiempo y memoria; las filas conservadas de C++, Java, Python y Rust comparan solo tiempo. La cobertura Rust usa la ampliación válida a otras versiones del mismo lenguaje registrada por el auditor. Se conserva la alternativa Python de lectura incremental junto a la versión legible con una lista de entrada. No hacen falta archivos optimizados Java o Rust adicionales para cubrir esas familias.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1688_implementation.cpp](1688_implementation.cpp) | G++ 13.2 x64 | implementation | O(m) | AC | 0.015 s | 128 KB | 11304065 |
| [1688_implementation.go](1688_implementation.go) | Go 1.14 x64 | implementation | O(m) | AC | 0.015 s | 1124 KB | 11288883 |
| [1688_implementation.java](1688_implementation.java) | Java 1.8 | implementation | O(m) | AC | 0.078 s | 1016 KB | 11288886 |
| [1688_implementation.py](1688_implementation.py) | Python 3.12 x64 | implementation | O(m) | AC | 0.078 s | 788 KB | 11288885 |
| [1688_implementation.rs](1688_implementation.rs) | Rust 1.75 x64 | implementation | O(m) | AC | 0.015 s | 232 KB | 11304066 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1688_implementation_optimized.py](1688_implementation_optimized.py) | Python 3.12 x64 | implementation | O(m) | AC | 0.078 s | 436 KB | 11304440 |

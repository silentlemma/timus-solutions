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

n y m (1 ≤ n ≤ 2 · 10⁹; 0 ≤ m ≤ 3000), y luego m cuentas, enteros de 1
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

Java alternativo usa parser fijo de 4096 bytes y escalares. Python alternativo retiene una línea y sus tokens: O(L) extra para longitud máxima L, más generador/escalares y búferes. Es pequeño con un cargo acotado por línea, pero no O(1) incondicional para agrupación/relleno arbitrario. Ambos leen los m cargos. Rust alternativo usa C I/O y sale al primer exceso: escalares y búfer fijo de 20 dígitos, O(1) algorítmico más I/O del runtime. Menor memoria medida no demuestra mayor rapidez.

Trampas:

- 3 n llega a 6 · 10⁹ y la suma también: hacen falta enteros de 64 bits
  (test 06);
- una parte igual a n no basta, la comparación es estricta (tests 04
  y 06).

Pruebas independientes suman participaciones racionales exactas en vez de comparar con el umbral multiplicado de la implementación.

## Soluciones optimizadas

La solución optimizada en Java analiza los números byte a byte desde un
búfer de 4 KB que rellena desde `System.in`, en lugar de copiar primero
toda la entrada a un `StringBuilder` y después a otra cadena más para el
tokenizador. Lee las m cuentas aunque ya conozca la respuesta, y guarda
el total y 3 n en `long`, porque ambos pueden llegar a 6 · 10⁹:
versión optimizada en Java.

La solución optimizada en Python toma los tokens línea a línea de un
generador sobre `sys.stdin.buffer` en lugar de leer toda la entrada y
convertirla en una lista de hasta 3002 enteros; el total acumulado se
lleva como en la solución simple: versión optimizada en Python.

### Mejora medida

Cada versión optimizada tiene Accepted y reduce el tiempo o la memoria
al menos un 30% frente a la versión básica del mismo lenguaje. Se
conservan los fuentes básicos. Una reducción negativa indica mayor
coste. El asterisco solo se refiere al objetivo de clasificación.

- versión optimizada en Java: reducción de tiempo -60.26%;
  reducción de memoria +62.20%; base: versión básica en Java.

- versión optimizada en Python: reducción de tiempo +0.00%;
  reducción de memoria +44.67%; base: versión básica en Python.

versión optimizada en Rust. Acumula cada cargo y se detiene en el primer prefijo que supera estrictamente tres veces el presupuesto. La igualdad no activa la respuesta. Solo guarda el total y la posición: O(M) tiempo máximo y O(1) espacio auxiliar. Rust usa el entorno de C para entrada y salida, evitando cadenas String completas decodificadas y el formato de Rust. La fuente sencilla aceptada se conserva sin cambios.

Frente a versión básica en Rust: tiempo 0.015 s → 0.046 s; memoria 232 KB → 52 KB.

## Notas por lenguaje

Con [criterios comunes](../../RATING_CRITERIA.md), cada lenguaje ya se cubre con su fuente sencilla, sin copia idéntica optimizada. Solo Go alcanza 1024 KB y compara ambas: único rival exacto  (0.093 s /1220 KB), límites 0.109 s /1403 KB; nuestros 0.015 s /1124 KB cumplen. Java didáctico 0.078 s /1016 KB y ambos Python 0.078 s comparan solo tiempo; Java alternativo 0.125 s /384 KB falla tiempo y conserva asterisco pese a ahorrar memoria. Rust no tiene rival actual, pero dos Rust 1.9 antiguos tras ampliar versiones del lenguaje: ambos cumplen puestos ordinarios. Sin admisión por muestra vacía o mejora 30%. Alternativas distintas, pares Accepted y marcas conservados.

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
| [1688_implementation_optimized.java](1688_implementation_optimized.java) \* | Java 1.8 | implementation | O(m) | AC | 0.125 s | 384 KB | 11304439 |
| [1688_implementation_optimized.py](1688_implementation_optimized.py) | Python 3.12 x64 | implementation | O(m) | AC | 0.078 s | 436 KB | 11304440 |
| [1688_implementation_optimized.rs](1688_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(M) | AC | 0.046 s | 52 KB | 11325143 |

\* Accepted; aún no se alcanza la meta de clasificación. Esta versión admite más optimización.

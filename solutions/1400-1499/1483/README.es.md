# 1483. Futbolín

[Timus 1483](https://acm.timus.ru/problem.aspx?space=1&num=1483) · dificultad 384 · math

Problema original de Sergey Pupyrev, del Campeonato de la Universidad Estatal de los Urales, 7 de octubre de 2006.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

N equipos (1 ≤ N ≤ 1000) juegan una liga a una vuelta: cada pareja se
enfrenta una vez, una victoria da 3 puntos, un empate 1 y una derrota 0.
Los equipos con los mismos puntos comparten puesto. Un equipo quedó
primero y otro último. Hay que hallar el menor número de puntos que
pudo tener el primero y el mayor que pudo tener el último.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

Una línea con el entero N (1 ≤ N ≤ 1000).

## Salida

Imprima dos enteros en una línea separados por un espacio: primero la puntuación mínima posible del equipo en primer lugar y después la máxima posible del último.

## Evaluación

Las pruebas comparan el texto completo tras normalizar CRLF/LF y eliminar los caracteres en blanco al final de toda la salida. Los espacios internos, límites de línea, mayúsculas y puntuación siguen siendo significativos.

## Ejemplos

### Ejemplo 1

Entrada:

```
5
```

Salida:

```
4 6
```

## Solución

Cada partido reparte al menos 2 puntos (un empate) y como mucho 3 (una
victoria). Así que entre todos suman al menos N(N − 1) puntos y el
líder tiene al menos la media N − 1; si todos los partidos acaban en
empate, cada equipo tiene exactamente N − 1.

Entre todos suman como mucho 3·N(N − 1)/2 puntos, así que el último
tiene como mucho ⌊3(N − 1)/2⌋. Con N impar cada equipo puede ganar
justo la mitad de sus N − 1 partidos, y todos tienen 3(N − 1)/2. Con N
par, los equipos empatan por parejas, un empate cada uno, y el resto de
partidos se reparte para que cada equipo gane la mitad de sus otros
N − 2: todos tienen 3(N − 2)/2 + 1 = ⌊3(N − 1)/2⌋. `O(1)`.

Detalles a tener en cuenta:

- con un solo equipo no hay partidos: 0 y 0 (prueba 02);
- con N par la cota necesita un empate por equipo, porque sin empates
  los puntos son múltiplos de 3 (prueba 04);
- las dos respuestas se optimizan por separado, no en la misma liga
  (prueba 03).

## Soluciones optimizadas

Go mantiene las fórmulas. Lee el número de equipos en un pequeño búfer de bytes y reutiliza un búfer para formatear ambas respuestas, evitando entrada y salida formateadas generales. Accede a los manejadores estándar mediante syscall.Read y syscall.Write, reintentando llamadas interrumpidas y completando escrituras parciales.

Java mantiene las fórmulas y sustituye Scanner por FastInput con un búfer fijo. Evita la maquinaria de expresiones regulares y configuración regional de Scanner. Aquí solo se necesita el número entero de equipos; los métodos genéricos adicionales de tokens no cambian el algoritmo aritmético.

Las filas optimizadas tienen sus propios Accepted del código exacto. Se conservan las bases legibles para estudio; una base que cumple los criterios cubre su familia sin duplicar el fuente.

## Notas por lenguaje

La aritmética usa O(1) estado auxiliar: el número de equipos y dos resultados, sin matriz del torneo. Una versión que conserva toda la entrada usa además O(I) bytes; los búferes fijos se cuentan aparte. Con N≤1000, cada resultado tiene como máximo cuatro cifras.

Las mediciones actuales emparejadas aparecen únicamente en las tablas. Se aplican los [criterios comunes](../../../docs/RATING_CRITERIA.md), incluidas muestras pequeñas del mismo compilador, el tick mostrado y la exención de memoria estrictamente menor de 1024 KB. Los fuentes docentes separados necesitan Accepted correcto; toda implementación usada para cobertura rápida debe cumplir los criterios aplicables.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1483_math.cpp](1483_math.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 108 KB | 11345755 |
| [1483_math.go](1483_math.go) | Go 1.14 x64 | math | O(1) | AC | 0.031 s | 1148 KB | 11345756 |
| [1483_math.java](1483_math.java) | Java 1.8 | math | O(1) | AC | 0.109 s | 1552 KB | 11345757 |
| [1483_math.py](1483_math.py) | Python 3.12 x64 | math | O(1) | AC | 0.062 s | 352 KB | 11345763 |
| [1483_math.rs](1483_math.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.015 s | 236 KB | 11345770 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1483_math_optimized.go](1483_math_optimized.go) | Go 1.14 x64 | math | O(1) | AC | 0.015 s | 268 KB | 11311199 |
| [1483_math_optimized.java](1483_math_optimized.java) | Java 1.8 | math | O(1) | AC | 0.093 s | 444 KB | 11345766 |

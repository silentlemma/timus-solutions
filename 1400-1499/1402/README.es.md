# 1402. Selecciones ordenadas de ingredientes distintos

[Timus 1402](https://acm.timus.ru/problem.aspx?space=1&num=1402) · dificultad 130 · combinatorics

Problema original de Sergey Pupyrev, del Duodécimo Campeonato por Equipos de Programación para Escolares de la Región de Sverdlovsk, 15 de octubre de 2005.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un cóctel mezcla dos o más de N ≤ 21 bebidas, cada una a lo sumo una
vez, y el orden de las bebidas importa. Hay que contar los cócteles
distintos.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

El número N (1 ≤ N ≤ 21).

## Salida

El número de cócteles.

## Evaluación

Las pruebas del repositorio comparan todo el texto de salida, ignorando solo el espacio en blanco final. Conserva los espacios significativos, los saltos de línea, las mayúsculas y la puntuación.

## Ejemplos

### Ejemplo 1

Entrada:

```
5
```

Salida:

```
320
```

## Solución

Un cóctel de k bebidas es una elección ordenada de k bebidas distintas,
y hay N·(N − 1)·…·(N − k + 1) de ellas. Se suman para k de 2 a N,
obteniendo cada producto a partir del anterior. `O(N)`.

Detalles a tener en cuenta:

- con una sola bebida no hay ningún cóctel (prueba 02);
- para N = 21 la respuesta es de unos 1,4·10²⁰, más de 64 bits, así que
  las soluciones usan enteros de 128 bits o enteros grandes (prueba 07).

Las pruebas se juzgan por comparación exacta.

## Soluciones optimizadas

La solución optimizada en C++ suma en el mismo entero de 128 bits, pero
escribe las cifras de atrás hacia delante en un arreglo fijo de
23 caracteres en lugar de insertar cada una al principio de un
`std::string`: como `N ≤ 21`, la respuesta es menor que 21·21! < 10²²,
así que 22 cifras y el cero final siempre caben. Sin `<string>` el
propio programa no reserva memoria dinámica:
{versión optimizada en C++}.

La solución optimizada en Java lee N byte a byte de `System.in` en lugar
de crear un `Scanner`, cuyas expresiones regulares y datos de
configuración regional cuestan más que las propias multiplicaciones, que
no pasan de veinte; la suma sigue siendo un `BigInteger`:
{versión optimizada en Java}.

### Mejora medida

Las reducciones emparejadas siguientes son observaciones históricas, no una regla de admisión. Los tiempos Accepted originales de C++, 0.015 s y 0.001 s, dan una reducción del 93.33%; con el suelo de 0.015 s de la política ambos se comparan como 0.015 s y la reducción normalizada es cero. Se conservan ambas medidas originales. Una reducción negativa significa mayor coste; las bases no cambian.

- versión optimizada en C++: reducción de tiempo +93.33%;
  reducción de memoria +48.94%; base: versión básica en C++.

- versión optimizada en Java: reducción de tiempo +0.00%;
  reducción de memoria +73.70%; base: versión básica en Java.

## Notas por lenguaje

Los [criterios comunes](../../RATING_CRITERIA.md) se aplican a todos los lenguajes. Se ignora memoria sólo estrictamente bajo 1024 KB; exactamente 1024 KB exige ambas métricas. Se excluyen tiempos rivales menores de 0.015 s y sólo nuestros tiempos usan ese suelo. Las cohortes normales exigen los diez primeros o el 15%, con empates y corte porcentual redondeado hacia arriba; las cohortes pequeñas del mismo compilador usan referencia y tolerancia de fluctuación.

Las tablas siguen la [política de implementaciones](../../IMPLEMENTATION_POLICY.md). La básica conserva soluciones legibles y algoritmos diferentes útiles; una base que cumple ya cubre su lenguaje. Las filas optimizadas se eligen primero por tiempo registrado y luego por menor memoria a igual tiempo. Los nombres históricos no determinan el papel en la tabla.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1402_combinatorics.cpp](1402_combinatorics.cpp) | G++ 13.2 x64 | combinatorics | O(N) | AC | 0.015 s | 188 KB | 11286026 |
| [1402_combinatorics.go](1402_combinatorics.go) | Go 1.14 x64 | combinatorics | O(N) | AC | 0.031 s | 1176 KB | 11286027 |
| [1402_combinatorics.java](1402_combinatorics.java) | Java 1.8 | combinatorics | O(N) | AC | 0.109 s | 1688 KB | 11286031 |
| [1402_combinatorics.py](1402_combinatorics.py) | Python 3.12 x64 | combinatorics | O(N) | AC | 0.078 s | 388 KB | 11286029 |
| [1402_combinatorics.rs](1402_combinatorics.rs) | Rust 1.75 x64 | combinatorics | O(N) | AC | 0.031 s | 232 KB | 11286032 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1402_combinatorics_optimized.cpp](1402_combinatorics_optimized.cpp) | G++ 13.2 x64 | combinatorics | O(N) | AC | 0.001 s | 96 KB | 11304432 |
| [1402_combinatorics_optimized.java](1402_combinatorics_optimized.java) | Java 1.8 | combinatorics | O(N) | AC | 0.109 s | 444 KB | 11304433 |

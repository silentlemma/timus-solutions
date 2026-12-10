# 1740. Cotas del tiempo de viaje con tramos de longitud fija

[Timus 1740](https://acm.timus.ru/problem.aspx?space=1&num=1740) · dificultad 138 · math

Problema original de Sergey Pupyrev (preparado por Daniil Ayzenshteyn), del XIV Campeonato Abierto por Equipos de Programación de la Universidad Estatal de los Urales.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Límite de tiempo: 1.0 segundo. Memoria: 64 MB.

Una ruta mide l kilómetros. El tiempo puede distribuirse de distintas formas, pero cualquier intervalo de longitud k kilómetros tarda exactamente h horas. Determine las cotas inferior y superior del tiempo de la ruta completa.

## Entrada

Los enteros l, k y h (1 ≤ k ≤ l ≤ 1000, 1 ≤ h ≤ 1000).

## Salida

El menor y el mayor tiempo, con un error de a lo sumo 10⁻⁵.

## Evaluación

Las pruebas del repositorio comparan tokens numéricos con |resultado-referencia| <= 1e-5·max(1,|referencia|), rechazan valores no finitos y comparan exactamente los tokens no numéricos.

## Ejemplos

### Ejemplo 1

Entrada:

```
17 6 4
```

Salida:

```
8.00000000 12.00000000
```

## Solución

Sea t(x) el tiempo de llegada a la posición x, con t(0)=0. La condición implica t(x+k)=t(x)+h. Escriba l=n*k+r, 0<=r<k; así t(l)=n*h+t(r). Como el tiempo transcurrido no disminuye, 0<=t(r)<=h. Si r>0, distribuir el tiempo dentro de cada período repetido de k kilómetros permite que los primeros r kilómetros consuman arbitrariamente poco o casi todo el período. Las cotas son n*h y (n+1)*h; si r=0 ambas son n*h. El cálculo usa O(1) aritmética acotada.

En nuestro ejemplo 17=2·6+5: dos períodos suman 8 horas y los cinco kilómetros restantes pueden acercarse a 0 o 4 horas; los límites son 8 y 12.

Lo acotado entre 0 y h es el tiempo restante t(r), no la desviación periódica f(x)=t(x)−xh/k. Por ejemplo, repita períodos de dos kilómetros con 1/4 de hora en el primero y 3/4 en el segundo: cualquier tramo de dos kilómetros tarda una hora, pero f(1)=1/4−1/2=−1/4. El cálculo ya era correcto; se corrigieron siete comentarios sin alterar operaciones. Los productos no superan 10^6 y caben en 32 bits; aritmética O(1).

En las fuentes conservadas Rust lee toda la entrada y Python una línea: O(I) espacio máximo de entrada. Java usa un búfer fijo recargable de1024 bytes; Rust alternativo entrada C y veinte dígitos de salida. Tokens enteros y con ocho decimales expresan los mismos extremos exactos.

Trampas:

- si k divide l, ambos límites coinciden;
- tokens enteros y ocho decimales representan los mismos valores.

## Soluciones optimizadas

versión optimizada en Java. Conserva l=qk+r y los límites enteros exactos qh y (q+[r>0])h. Un búfer de 1024 bytes sustituye Scanner y decodificación. La salida añade ocho ceros decimales literales sin convertir a flotante, preservando los valores. Aritmética y espacio auxiliar O(1); mantiene la base.

Java optimizado usa un búfer recargable de 1024 bytes en lugar del java.util.Scanner básico, no de StreamTokenizer. Corregir el comentario explicativo no alteró la salida numérica ni las recargas. El código actual ya tiene su Accepted verificado en la tabla; las mediciones Java anteriores no certifican ni sustituyen otra revisión.

- versión optimizada en Java: 0.093 s / 368 KB; base didáctica conservada versión básica en Java: 0.14 s / 1792 KB; cambio de tiempo -33.6%; cambio de memoria -79.5%.

La solución optimizada en C++ lee los tres números con `scanf` en lugar
de `std::cin`, así que el programa no lleva la maquinaria de `iostream`;
el cálculo y la salida son los mismos: versión optimizada en C++.

### Mejora medida

Rust optimizado usa las mismas fórmulas de cociente y resto. Mantiene aritmética i64 y escribe enteros mediante el entorno de C, evitando f64, un String de entrada decodificado y el formato flotante de Rust. Ambos límites son enteros exactos dentro del dominio. Su código actual tiene Accepted verificado y se conserva la versión Rust legible.

Los tiempos Rust registrados son iguales; la implementación optimizada reduce memoria frente a la base legible. Las tablas contienen las mediciones actuales emparejadas.

## Notas por lenguaje

Todas las familias usan los [criterios comunes](../../RATING_CRITERIA.md): top 10 O top 15% en las métricas aplicables; memoria propia menor de 1024 KB implica solo tiempo. Con 1–10 rivales exactos rige la referencia escasa y el mayor límite entre relativo y un tick. Se excluyen tiempos ajenos menores de 0.015 s. No hay primer puesto obligatorio ni admisión por mejorar 30%.

Rust no tiene resultados ajenos elegibles ni tras ampliar versiones del mismo lenguaje, por lo que no se afirma rango numérico. El registro privado ya aplica a Rust compacto una aprobación vinculada al enunciado, candidato y referente C++ actuales, conservando el origen del análisis asistido por modelo y la revalidación manual individual. Esta aprobación cubre Rust sin inventar un primer puesto. Candidato y referente actuales tienen Accepted propios; estos vínculos no esperan envíos ni renovación.

Las tablas siguen la [política de implementaciones](../../IMPLEMENTATION_POLICY.md). La básica conserva soluciones legibles y algoritmos diferentes útiles; una base que cumple ya cubre su lenguaje. Las filas optimizadas se eligen primero por tiempo registrado y luego por menor memoria a igual tiempo. Los nombres históricos no determinan el papel en la tabla.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1740_math.cpp](1740_math.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.001 s | 388 KB | 11333873 |
| [1740_math.go](1740_math.go) | Go 1.14 x64 | math | O(1) | AC | 0.015 s | 1068 KB | 11333033 |
| [1740_math.java](1740_math.java) | Java 1.8 | math | O(1) | AC | 0.109 s | 1760 KB | 11333875 |
| [1740_math.py](1740_math.py) | Python 3.12 x64 | math | O(1) | AC | 0.062 s | 336 KB | 11334373 |
| [1740_math.rs](1740_math.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.015 s | 252 KB | 11333948 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1740_math_optimized.cpp](1740_math_optimized.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.001 s | 124 KB | 11333874 |
| [1740_math_optimized.java](1740_math_optimized.java) | Java 1.8 | math | O(1) | AC | 0.093 s | 376 KB | 11333876 |
| [1740_math_optimized.rs](1740_math_optimized.rs) \* | Rust 1.75 x64 | math | O(1) | AC | 0.015 s | 48 KB | 11325145 |

\* El rango numérico Rust es desconocido; la cobertura procede de la aprobación cualitativa aplicada al código exacto, no de una posición medida.

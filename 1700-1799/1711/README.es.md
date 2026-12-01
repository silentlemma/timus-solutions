# 1711. Nombres en clave

[Timus 1711](https://acm.timus.ru/problem.aspx?space=1&num=1711) · dificultad 135 · greedy

Problema original de Alex Samsonov, preparado por Igor Chevdar, de la subregión oriental del NEERC 2009.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Límite de tiempo: 0,5 segundos. Memoria: 64 MB.

Cada uno de los n problemas tiene tres nombres en clave candidatos, y
los problemas de un conjunto van en orden alfabético de sus nombres.
Hay que elegir un nombre por problema para que los problemas queden en
un orden dado, o informar de que no se puede.

## Entrada

n (1 ≤ n ≤ 16), luego n líneas con los tres nombres de cada problema:
letras latinas minúsculas, a lo sumo 20 por nombre, todos distintos. La
última línea es el orden pedido, una permutación de 1 … n.

## Salida

Los nombres elegidos en el orden pedido, uno por línea, o IMPOSSIBLE.
Se acepta cualquier elección válida.

## Evaluación

El repositorio usa un comprobador semántico y acepta cualquier salida que satisfaga estas condiciones. El comprobador acepta IMPOSSIBLE exactamente si lo hace la referencia guardada. Si no, exige n tokens, cada nombre ofrecido para el problema en el orden dado, estrictamente crecientes. Acepta cualquier elección válida, sin comparar saltos de línea.

El checker confía en el indicador imposible de referencia, no resuelve existencia por separado. Validación local enumera todas 3ⁿ elecciones pequeñas y verifica nombres por problema original. Ambos ejemplos propios; anteriores conservados 10–11.

## Ejemplos

### Ejemplo 1

Entrada:

```
3
z zen zebra
aa apple az
a b beta
3 2 1
```

Salida:

```
a
aa
z
```

### Ejemplo 2

Entrada:

```
2
x y z
a b c
1 2
```

Salida:

```
IMPOSSIBLE
```

## Actualización de envíos aceptados

Archivos actualizados: [1711_greedy_parsing_optimized.rs](1711_greedy_parsing_optimized.rs). Las tablas de soluciones muestran los nuevos Accepted correspondientes exactamente al código fuente de estos archivos. Las mediciones y posiciones comparativas anteriores pertenecen a versiones previas y se conservan como datos históricos. La auditoría en caché confirma implementaciones que cumplen los criterios en todos los lenguajes disponibles. Se conservan las versiones didácticas por su claridad; si un mismo archivo cubre también la versión rápida, debe cumplir el criterio de rendimiento.

## Solución

Se recorre el orden pedido y a cada problema se le da el menor de sus
nombres que va después del nombre elegido anterior. Si no hay ninguno,
la respuesta es IMPOSSIBLE.

Esta elección voraz es segura. Supongamos que existe una elección
válida y comparémosla con la voraz problema a problema. Por inducción,
el nombre voraz nunca va después del válido: el nombre válido del
siguiente problema va después del válido anterior, y por tanto también
después del voraz anterior. Así que es un candidato, y la elección
voraz no es mayor que él. Por eso el recorrido voraz nunca se atasca.
`O(n)` comparaciones de cadenas cortas.

Trampas:

- los nombres se comparan como cadenas, así que un prefijo va antes:
  «code» antes de «codenames»;
- la línea del orden da los números de problema según su lugar en el
  conjunto, no el lugar de cada problema;
- se acepta cualquier respuesta válida, así que las pruebas usan un
  comprobador.

L≤20 es longitud máxima y B tamaño físico de entrada. Tres candidatos dan cantidad constante de comparaciones por grupo, pero cada comparación puede leer L caracteres. Trabajo didáctico O(nL) más E/S; O(n) de tablas considera L acotado. Todas las bases almacenan tres nombres por elemento y hasta n elecciones/referencias: espacio auxiliar O(nL), no O(1). C++ posee cadenas y copias elegidas; Go cadenas y cabeceras elegidas. Java además retiene entrada completa StringBuilder/tokenizador y salida StringBuilder. Python retiene tokens, ternas ordenadas, n enteros de orden y referencias antes de join. Rust presta nombres desde el String de entrada retenido y une salida. Java/Python/Rust de lectura completa usan O(B+nL) tiempo/espacio; C++/Go con búfer no retienen entrada física completa. Respuesta máxima n(L+1)≤336 bytes.

Java rápida usa`3nL` bytes de nombres,`3n` longitudes y n(L+1) bytes de salida, sin ordenar ni copiar toda entrada. Python/Go rápidos retienen entrada: Python tokens de bytes y bytearray; Go fastInputData, cadenas propias y búfer reutilizado. Espacio O(B+nL). C++ rápido fija 1008 bytes de nombres,16 enteros y 16 punteros elegidos. Rust rápido almacena 48 cargas de 20 bytes y 16 nombres elegidos más longitudes/alineación, búfer 4096 bytes y salida 336 bytes; sin heap para entrada/nombres/salida. Capacidades máximas constantes bajo n≤16, almacenamiento generalizado O(nL).

## Soluciones optimizadas

Las comparaciones siguientes describen ejecuciones y fuentes históricas. IDs Accepted y pares actuales del código exacto están en tablas; un porcentaje histórico no es otra regla de admisión.

`1711_greedy_optimized.java`. Se conserva la regla voraz de elegir el menor nombre viable. Se leen bytes ASCII directamente del flujo System.in existente, se guardan los tres nombres de cada elemento en un banco plano de bytes con longitudes separadas y se examinan los candidatos sin ordenar arreglos de String. Se compara el prefijo común y después las longitudes, respetando el orden de los prefijos propios. La respuesta completa se acumula en un arreglo de bytes y se escribe con System.out.write y flush; si un elemento posterior resulta imposible, se descarta la respuesta parcial. Para B bytes de entrada y nombres de longitud L<=20, el tiempo es O(B+nL) y el espacio auxiliar O(nL). Tres ejecuciones adicionales del mismo archivo exacto dieron (0.125 s, 384 KB), (0.093 s, 340 KB) y (0.125 s, 336 KB). La tabla utiliza la segunda ejecución real: reduce el tiempo un 33.57% y la memoria un 34.11% respecto a la versión Java sencilla conservada. La variación se muestra explícitamente; no se combina 0.093 s de una ejecución con 336 KB de otra.

Frente a `1711_greedy.java`: tiempo 0.140 s → 0.093 s; memoria 516 KB → 340 KB.

`1711_greedy_optimized.py`. Mantiene elegir el menor de tres nombres estrictamente mayor que el anterior. Recorre tres bytes sin ordenar ni filtrar listas; consume orden sin otro arreglo de enteros. Acumula un bytearray y lo sustituye por IMPOSSIBLE si falla después, sin salida parcial. Nombres ASCII minúsculos,L<=20: orden de bytes es lexicográfico. B bytes dan O(B+nL) tiempo/espacio, no espacio constante. Vacía antes de os._exit(0). Tiempo0.093=>0.062s, memoria492=>776KB: admisión por tiempo, sin ahorro de memoria.

Frente a `1711_greedy.py`: tiempo 0.093 s → 0.062 s; memoria 492 KB → 776 KB.

La solución optimizada en C++ lee con `scanf` en un arreglo fijo de
16 × 3 nombres de 21 bytes cada uno, suficiente para n ≤ 16 y 20 letras
más el cero final, en lugar de un vector de vectores de `std::string`
leídos con `iostream`. En lugar de ordenar los tres nombres de cada
problema, los recorre con `strcmp` buscando el menor que va después de
la elección anterior, guarda solo punteros a los nombres elegidos y los
imprime con `puts`: {1711_greedy_optimized.cpp}.

### Mejora medida

Se conservan bases y versiones rápidas distintas según [RATING_CRITERIA.md](../../RATING_CRITERIA.md). Reducciones históricas emparejadas son mediciones, no condición universal del 30%; fluctuaciones del juez no prueban por sí solas mejora algorítmica.

- `1711_greedy_optimized.cpp`: reducción de tiempo +51.61%; reducción de
  memoria +74.75%; base: `1711_greedy.cpp`.

### Nuevas versiones aceptadas

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

`1711_greedy_optimized.go`. Se conservan el algoritmo y sus casos límite. Se sustituye fmt por conversión de números y palabras y un búfer de salida reutilizable. La entrada completa se guarda en bytes: se intercambia ese espacio por un menor coste de la E/S general.

Accepted #11328588 (Go 1.14 x64): **0.031 s / 976 KB**. Comparación archivada: `1711_greedy.go` (Go 1.14 x64) — 0.062 s / 1148 KB (#11289207).


`1711_greedy_parsing_optimized.rs`. Se usa almacenamiento fijo en pila para 16 registros de tres nombres de hasta 20 bytes. Se leen tokens acotados, se conserva la selección lexicográfica exacta y se escribe la respuesta una vez, sin asignaciones de entrada, nombres ni salida en el montón.

Sigue fuente Rust histórica y su par medido. Archivo actual ligado a #11330236 (0.015 s / 56 KB) en tabla; no trasladar memoria antigua.

Accepted #11329353 (Rust 1.75 x64): **0.015 s / 60 KB**.

## Notas por lenguaje

Política única para cinco familias: top 10 o top 15% en métricas necesarias; con 1–10 rivales de versión exacta sustituye puestos por referencia. Se excluyen rivales bajo 0.015 s; nuestro tiempo tiene ese mínimo. Memoria bajo 1024 KB implica solo tiempo. Sin requisito adicional de primer puesto ni 30% de mejora.

C++ rápido 100 KB pasa tiempo 1/88; base 71/88 se conserva. Java rápida 340 KB pasa tiempo 5/71; base 50/71 no necesita velocidad. Go un rival exacto #9178875 (0.031 s / 1056 KB), límite 0.046 s: rápido 0.031 s / 976 KB pasa solo tiempo; base 0.062 s / 1148 KB falla tiempo aunque cumple 1214.40 KB. CPython 9 rivales exactos: tercero #10751520 (0.078 s / 516 KB), límite 0.093 s. Ambos Python bajo 1024 KB pasan 0.093/0.062 s, ignorando puesto de memoria 20/21 del rápido. Rust un rival exacto #11232410 (0.015 s / 228 KB), límite 0.031 s: rápido actual #11330236 (0.015 s / 56 KB) cumple; base 0.046 s queda didáctica. Cohorte pequeña reemplaza puestos, sin alternativa. Una base apta no requiere copia.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1711_greedy.cpp](1711_greedy.cpp) | G++ 13.2 x64 | greedy | O(n) | AC | 0.031 s | 396 KB | 11304067 |
| [1711_greedy.go](1711_greedy.go) | Go 1.14 x64 | greedy | O(n) | AC | 0.062 s | 1148 KB | 11289207 |
| [1711_greedy.java](1711_greedy.java) | Java 1.8 | greedy | O(n) | AC | 0.140 s | 516 KB | 11289209 |
| [1711_greedy.py](1711_greedy.py) | Python 3.12 x64 | greedy | O(n) | AC | 0.093 s | 492 KB | 11304068 |
| [1711_greedy.rs](1711_greedy.rs) | Rust 1.75 x64 | greedy | O(n) | AC | 0.046 s | 236 KB | 11289213 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1711_greedy_optimized.cpp](1711_greedy_optimized.cpp) | G++ 13.2 x64 | greedy | O(n) | AC | 0.015 s | 100 KB | 11304441 |
| [1711_greedy_optimized.py](1711_greedy_optimized.py) | Python 3.12 x64 | greedy | O(B+nL) | AC | 0.062 s | 776 KB | 11325459 |
| [1711_greedy_optimized.java](1711_greedy_optimized.java) | Java 1.8 | greedy | O(B+nL) | AC | 0.093 s | 340 KB | 11325999 |
| [1711_greedy_optimized.go](1711_greedy_optimized.go) | Go 1.14 x64 | greedy | O(n) | AC | 0.031 s | 976 KB | 11328588 |
| [1711_greedy_parsing_optimized.rs](1711_greedy_parsing_optimized.rs) | Rust 1.75 x64 | greedy, parsing | O(n) | AC | 0.015 s | 56 KB | 11330236 |

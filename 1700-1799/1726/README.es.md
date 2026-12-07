# 1726. Visitas

[Timus 1726](https://acm.timus.ru/problem.aspx?space=1&num=1726) · dificultad 120 · sorting

Problema original de Denis Dublennykh, del Concurso Regional de Programación por Equipos de los Urales 2009.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Límite de tiempo: 1.0 segundo. Memoria: 64 MB.

Los n miembros de un comité viven en cruces de calles de una ciudad en
cuadrícula y se visitan caminando por las calles por caminos más
cortos. Todos visitan a todos con la misma frecuencia. Hallar la
distancia media recorrida, redondeada hacia abajo.

## Entrada

Primera línea entero n, 2≤n≤100000. Siguen n líneas con dos coordenadas enteras x,y, 1≤x,y≤1000000. Índices son miembros distintos, no necesariamente casas distintas: x, y y pares completos pueden repetirse.

## Salida

La distancia media entre las casas de dos miembros, redondeada hacia
abajo.

## Comprobación

Manifiesto compara tokens exactos: un entero decimal no negativo, piso de la media, sin tolerancia flotante. Ignora blancos extremos y salto final; extra tokens, más, cero inicial o fracción decimal fallan. Sumar ambas coordenadas antes de dividir entre n(n−1)/2. Pares de miembros distintos; visitas ordenadas duplican numerador y denominador, misma media.

## Ejemplos

### Ejemplo 1

Entrada:

```
4
1 1
1 1
4 1
1 5
```

Salida:

```
3
```

## Solución

Un camino más corto por las calles mide |dx| + |dy|, así que la suma
sobre todos los pares se separa en la suma de |x_i − x_j| y la de
|y_i − y_j|. Se ordenan los x: el i-ésimo (desde 0) es al menos cada
uno de los i anteriores, así que aporta i·x_i menos la suma de ellos,
que lleva un total acumulado. Con y igual. La media sobre los
n(n − 1)/2 pares es esa suma dividida entre el número de pares,
redondeada hacia abajo. `O(n log n)`.

Ejemplo propio: seis distancias0,3,4,3,4,7, total21, floor(21/6)=3. Dos miembros comparten casa; coordenadas ordenadas no decrecen, sin necesidad de ser estrictas.

Trampas:

- la suma llega a unos 5·10¹⁵ cuando la mitad de las casas está en una
  esquina lejana y la otra mitad en la opuesta, así que necesita
  64 bits;
- comparar todos los pares cuesta unos 5·10⁹ pasos, demasiados.

Con duplicados i·a[i]−prefijo sigue no negativo, puede ser cero. Máxima suma exacta2·floor(n²/4)·999999≤4999995000000000 cabe en64bits con signo; n(n−1)/2≤4999950000 requiere64bits antes de multiplicar. Coordenadas32bits, media≤1999998. Términos ponderados Python pueden ser negativos, pero enteros arbitrarios cancelan correctamente.

Todas retienen O(n) coordenadas. Bases C++/Go/Rust dos arrays64bits~16n bytes más pila; Python tokens completos, dos listas enteras y copia ordenada. Rust retiene String completo, O(I+n) con I bytes físicos; Python igual con objetos y O(n) referencias temporales de sort. Java dos long arrays; sort primitivo Java8 dual-pivot típico O(n log n), peor conservador O(n²), posible trabajo O(n) al fusionar runs detectados. Tabla Java distingue ambos. Otras tablas O(n log n) incluyen sort, parsing añade O(I), sin predecir RSS.

C++ compacto fija dos arrays100000int,800000bytes incluso n=2,más4096entrada/pila. Go conserva dos int64 arrays16n y reader65536; ahorro no procede de ancho menor. Rust compactos dos vectores32bits8n+4096entrada,nativo256salida. Python dos array('i')8n en entorno fijado, pero sorted(array) crea lista enteros boxed y trabajo sort, extra O(n). readlines65536 es sugerencia, retorna líneas completas sin límite duro de bytes; hay lote de líneas/tokens/enteros y slices temporales, liberado antes de ordenar. map(mul)/sum iteran en C de CPython pero operan objetos enteros, no vectorización de enteros máquina.

## Soluciones optimizadas

C++ optimizado guarda coordenadas en arreglos estáticos int en lugar de vectores long long; las coordenadas caben en int y las sumas siguen en long long. Analiza hasta 2n coordenadas desde bloques fread de 4 KiB. La base llama scanf una vez por pareja de coordenadas, no por coordenada individual.

Go optimizado lee n y después 2n coordenadas, como máximo 200000, con un analizador decimal manual sobre un reader de 64 KiB en lugar de fmt.Fscan. Mantiene ordenación y suma ponderada y evita análisis formateado genérico.

La solución optimizada en Python lee las líneas en tandas de unos 64 KB
en arreglos de enteros de 32 bits, que bastan porque las coordenadas no
pasan de 10⁶, en lugar de conservar cada token de la entrada como cadena
de bytes y dos listas de enteros de Python. Además calcula cada suma sin
un bucle en Python: en orden, el valor `i`-ésimo de `n` (desde 0) es
mayor o igual que los `i` anteriores y menor o igual que los
`n − 1 − i` siguientes, así que entra en la suma con peso
`2i − (n − 1)`, y `sum(map(mul, …))` sobre los valores ordenados y un
`range` de pesos se ejecuta entero en C:
{versión optimizada en Python}.

La solución optimizada en Rust analiza los números a mano en bloques de
4 KB en lugar de leer toda la entrada en una cadena, y guarda las
coordenadas como `u32`, que basta porque no pasan de 10⁶, en lugar de
`i64`; las sumas se calculan en `u64`: {versión optimizada en Rust}.

versión optimizada en Rust. Las coordenadas acotadas usan 32 bits y las sumas de distancias conservan 64 bits. No cambia la fórmula sobre coordenadas ordenadas. Se usan lecturas nativas acotadas y escrituras nativas completas, descriptores binarios de Windows y entrada C. NativeNumbers omite blancos ASCII, ignora límites de línea y produce enteros desde bloques acotados, sin conservar líneas completas. Los dígitos completos se convierten dentro del bloque, manteniendo local el cursor hasta un límite. La acumulación negativa admite el mínimo con signo y evita una rama o llamada por dígito, conservando EOF y signos opcionales.

## Notas por lenguaje

Se aplican los [criterios compartidos](../../RATING_CRITERIA.md) y la evidencia del código exacto en las tablas. Basta una versión admisible por lenguaje; se conservan bases y alternativas distintas. La referencia y la exención de memoria siguen la política común.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1726_sorting.cpp](1726_sorting.cpp) | G++ 13.2 x64 | sorting | O(n log n) | AC | 0.125 s | 1748 KB | 11333867 |
| [1726_sorting.go](1726_sorting.go) | Go 1.14 x64 | sorting | O(n log n) | AC | 0.156 s | 4444 KB | 11333029 |
| [1726_sorting.java](1726_sorting.java) | Java 1.8 | sorting | O(n log n) typical; O(n²) worst | AC | 0.156 s | 2092 KB | 11333870 |
| [1726_sorting.py](1726_sorting.py) | Python 3.12 x64 | sorting | O(n log n) | AC | 0.187 s | 20984 KB | 11333476 |
| [1726_sorting.rs](1726_sorting.rs) | Rust 1.75 x64 | sorting | O(n log n) | AC | 0.015 s | 4724 KB | 11333944 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1726_sorting_optimized.cpp](1726_sorting_optimized.cpp) | G++ 13.2 x64 | sorting | O(n log n) | AC | 0.031 s | 876 KB | 11333868 |
| [1726_sorting_optimized.go](1726_sorting_optimized.go) | Go 1.14 x64 | sorting | O(n log n) | AC | 0.046 s | 2724 KB | 11333030 |
| [1726_sorting_optimized.py](1726_sorting_optimized.py) | Python 3.12 x64 | sorting | O(n log n) | AC | 0.187 s | 6100 KB | 11304360 |
| [1726_sorting_optimized.rs](1726_sorting_optimized.rs) | Rust 1.75 x64 | sorting | O(n log n) | AC | 0.015 s | 984 KB | 11333946 |
| [1726_parsing_optimized.rs](1726_parsing_optimized.rs) \* | Rust 1.75 x64 | parsing | O(n log n) | AC | 0.046 s | 872 KB | 11334005 |

\* Esta versión obtuvo Accepted, pero aún no alcanza el objetivo de clasificación actual y puede mejorarse.

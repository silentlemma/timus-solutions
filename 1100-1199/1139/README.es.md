# 1139. Contar las manzanas que sobrevuela un vuelo en diagonal sobre una cuadrícula de calles

[Timus 1139](https://acm.timus.ru/problem.aspx?space=1&num=1139) · dificultad 78 · number_theory

Problema original del cuarto de final de la región central de Rusia, Rybinsk, 17–18 de octubre de 2001.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

`N` avenidas y `M` calles, `1 < N, M < 32000`, dividen una ciudad en
manzanas cuadradas. Un helicóptero vuela en línea recta de la esquina
suroeste a la noreste. Cuenta las manzanas que sobrevuela; una manzana es
el interior abierto de su cuadrado, así que tocar una esquina no cuenta.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

`N` y `M`.

## Salida

El número de manzanas.

## Evaluación

Las pruebas del repositorio comparan exactamente los tokens de salida; los espacios entre tokens no son significativos.

## Ejemplos

### Ejemplo 1

Entrada:

```
5 7
```

Salida:

```
8
```

### Ejemplo 2

Entrada:

```
4 4
```

Salida:

```
3
```

## Solución

Las manzanas forman una cuadrícula de `a × b`, con `a = N − 1` y
`b = M − 1`, y el vuelo es su diagonal. Entra primero en una
manzana, y cada vez que cruza una línea de la cuadrícula entra en una
manzana nueva. Cruza las `a − 1` líneas verticales interiores y las
`b − 1` horizontales interiores, pero en una esquina interior cruza una de
cada tipo a la vez y entra en una sola manzana nueva. La diagonal pasa
por los puntos `(k·a/g, k·b/g)`, así que encuentra exactamente `g − 1`
esquinas interiores, con `g = gcd(a, b)`. En total
`1 + (a − 1) + (b − 1) − (g − 1) = a + b − gcd(a, b)`.

Euclides por restos requiere O(1+log min(a,b)) operaciones sobre palabras acotadas. La fila C++ usa `std::gcd` de libstdc++ en G++ 13.2: el mcd binario resta operandos impares y elimina potencias de dos mediante desplazamientos, con cota O(1+log max(a,b)) en operaciones de palabra. Por ejemplo, a=1 y b=2^k-1 requieren k rondas de resta mientras a sigue valiendo uno. Los operandos tienen anchura acotada bajo los límites de entrada.

La fórmula mantiene un número constante de palabras enteras acotadas.

Espacio de las implementaciones conservadas, incluyendo entrada y salida: C++/Go (todas las conservadas): `O(1)`; Python (básicas): `O(I)`; Java/Rust (básicas): `O(I + log min(a,b))`; Java (alternativa separada conservada): `O(1)`. I indica bytes de entrada; N/n es el número de elementos, D el número de dígitos o nombres distintos definido arriba, L la longitud de texto/línea correspondiente y B un búfer fijo o del token más largo. Los campos canónicos acotados pueden hacer constante la parte de entrada. El algoritmo matemático y las cotas temporales de las tablas no cambian.

Detalles a tener en cuenta:

- la entrada cuenta líneas, no manzanas: hay que restar uno a cada una;
- en una cuadrícula cuadrada la diagonal pasa por todas las esquinas de
  su camino y cruza solo `a` manzanas;
- con una sola fila o columna, el vuelo cruza todas sus manzanas.

Contar bloques por columnas con suelo y techo exactos permite validar independientemente la fórmula gcd en rejillas pequeñas. El runner compara respuestas guardadas y usa la base C++ para entradas generadas; no ejecuta otro oráculo geométrico exhaustivo.

## Soluciones optimizadas

La alternativa Java conserva la fórmula, sustituye Scanner por System.in.read byte a byte y calcula gcd iterativamente, sin recursión.

## Notas por lenguaje

Las notas del 18 de noviembre de 2026 son una instantánea histórica.
Hoy se excluyen tiempos rivales bajo 0.015 s antes de elegir cohorte;
nuestros tiempos menores solo se elevan para comparar. Se conservan
pares Accepted originales y se usa la política común actual.

La admisión actual usa los [criterios compartidos](../../RATING_CRITERIA.md):
puestos top diez/top 15% o referencia pequeña del compilador exacto
cuando corresponde; bajo 1 MiB solo tiempo. Mejorar 30% o una meta
aparte de primer puesto no da admisión. Se conservan bases significativas
sin asteriscos de objetivos de optimización.

Las implementaciones básicas legibles ya proporcionan cobertura que cumple los criterios con fuentes verificadas para Python, Rust; esas familias no necesitan otro archivo rápido. Las tablas conservan el Accepted propio y las mediciones emparejadas de cada implementación restante.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1139_number_theory.cpp](1139_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(1 + log max(N, M)) | AC | 0.015 s | 128 KB | 11279432 |
| [1139_number_theory.go](1139_number_theory.go) | Go 1.14 x64 | number_theory | O(log min(N, M)) | AC | 0.015 s | 1060 KB | 11279433 |
| [1139_number_theory.java](1139_number_theory.java) | Java 1.8 | number_theory | O(log min(N, M)) | AC | 0.109 s | 1592 KB | 11279436 |
| [1139_number_theory.py](1139_number_theory.py) | Python 3.12 x64 | number_theory | O(log min(N, M)) | AC | 0.078 s | 400 KB | 11279435 |
| [1139_number_theory.rs](1139_number_theory.rs) | Rust 1.75 x64 | number_theory | O(log min(N, M)) | AC | 0.015 s | 248 KB | 11279438 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1139_number_theory_optimized.java](1139_number_theory_optimized.java) | Java 1.8 | number_theory | O(log min(N, M)) | AC | 0.093 s | 336 KB | 11335810 |

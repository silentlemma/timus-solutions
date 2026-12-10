# 1336. Una identidad de cuadrado y cubo para toda entrada

[Timus 1336](https://acm.timus.ru/problem.aspx?space=1&num=1336) · dificultad 123 · math

Problema original de Den Raskovalov, del Décimo Campeonato por Equipos de Programación para Escolares de la Región de Sverdlovsk, 16 de octubre de 2004.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Hay que escribir un número entero n, 1 ≤ n ≤ 10⁹, como cociente de un
cuadrado entre un cubo: hallar enteros m y k de 1 a 10¹⁰⁰ con
m² = k³ · n. Se acepta cualquier par así.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

El número n.

## Salida

m en la primera línea y k en la segunda.

## Comprobación

El comprobador del repositorio exige dos tokens enteros de dígitos m,k, ambos en [1,10^100], y verifica m²=k³*n con aritmética entera exacta.

## Ejemplos

### Ejemplo 1

Entrada:

```
7
```

Salida:

```
49
7
```

### Ejemplo 2

Entrada:

```
13
```

Salida:

```
169
13
```

## Solución

Se toma k = n y m = n². Entonces m² = n⁴ = n³ · n. Así que siempre
existe un par, y por eso el problema siempre tiene solución. `O(1)`.

Detalles a tener en cuenta:

- m alcanza 10¹⁸ y requiere un entero de 64 bits (prueba 03);
- vale cualquier par que cumpla la igualdad; los ejemplos usan m=n², k=n.

## Soluciones optimizadas

La solución optimizada en Java lee n byte a byte de `System.in` en lugar
de crear un `Scanner`, cuyas expresiones regulares y datos de
configuración regional son el gasto principal de un programa que hace
una sola multiplicación; n² sigue cabiendo en `long`, porque no pasa de
10¹⁸: {versión optimizada en Java}.

### Mejora medida

Las mediciones emparejadas Accepted actuales están en las tablas. Una diferencia de un tic no demuestra una aceleración portable, y comparar entornos distintos no aísla un cambio de implementación. Se conservan las referencias legibles junto con las variantes aceptadas distintas.

- versión optimizada en Java: reducción de tiempo +0.00%; reducción de
  memoria +77.24%; base: versión básica en Java.

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

versión optimizada en Go. Se usa conversión directa por tipos con un búfer recargable de 256 bytes y salida compacta con escrituras completas. Los negativos se acumulan con signo, incluido el mínimo entero, sin reflexión de entrada ni despacho genérico de salida. Se especializan la conversión de tokens y la salida numérica para los tipos usados, eliminando ramas generales innecesarias y conservando algoritmo y comentarios.

## Notas por lenguaje

La implementación Go actual ya dispone de Accepted verificado del código exacto, anotado en su fila. Nombrar las capacidades de búfer no cambió sus valores ni el algoritmo; esta revisión ya no espera otro envío.

Las tablas siguen la [política de implementaciones](../../IMPLEMENTATION_POLICY.md). La básica conserva soluciones legibles y algoritmos diferentes útiles; una base que cumple ya cubre su lenguaje. Las filas optimizadas se eligen primero por tiempo registrado y luego por menor memoria a igual tiempo. Los nombres históricos no determinan el papel en la tabla.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1336_math.cpp](1336_math.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 128 KB | 11285033 |
| [1336_math.go](1336_math.go) | Go 1.14 x64 | math | O(1) | AC | 0.031 s | 1068 KB | 11285034 |
| [1336_math.java](1336_math.java) | Java 1.8 | math | O(1) | AC | 0.093 s | 1564 KB | 11285036 |
| [1336_math.py](1336_math.py) | Python 3.12 x64 | math | O(1) | AC | 0.062 s | 352 KB | 11285035 |
| [1336_math.rs](1336_math.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.015 s | 240 KB | 11285038 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1336_math_optimized.java](1336_math_optimized.java) | Java 1.8 | math | O(1) | AC | 0.093 s | 356 KB | 11304378 |
| [1336_parsing_optimized.go](1336_parsing_optimized.go) | Go 1.14 x64 | parsing | O(1) | AC | 0.015 s | 856 KB | 11331001 |

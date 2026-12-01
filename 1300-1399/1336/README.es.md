# 1336. El problema de Ben Betsalel

[Timus 1336](https://acm.timus.ru/problem.aspx?space=1&num=1336) · dificultad 123 · math

Problema original de Den Raskovalov, del Décimo Campeonato por Equipos de Programación para Escolares de la Región de Sverdlovsk, 16 de octubre de 2004.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Verificación actual del código fuente.** Las tablas actuales vinculan los archivos revisados con envíos Accepted cuyo código está verificado. Las notas anteriores sobre envíos pendientes o filas históricas describen el estado previo al reenvío; sus afirmaciones de espera de Accepted quedan sustituidas por esta verificación. El tiempo y la memoria de cada fila actual proceden de su único envío indicado. Las versiones sencillas separadas se conservan por claridad y no son objetivos de optimización.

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
18
```

Salida:

```
12
2
```

### Ejemplo 2

Entrada:

```
1
```

Salida:

```
1
1
```

## Solución

Se toma k = n y m = n². Entonces m² = n⁴ = n³ · n. Así que siempre
existe un par, y por eso el problema siempre tiene solución. `O(1)`.

Detalles a tener en cuenta:

- m llega a 10¹⁸, lo que necesita un entero de 64 bits (prueba 03);
- el primer ejemplo muestra un par más pequeño; se acepta cualquiera
  correcto.

## Soluciones optimizadas

La solución optimizada en Java lee n byte a byte de `System.in` en lugar
de crear un `Scanner`, cuyas expresiones regulares y datos de
configuración regional son el gasto principal de un programa que hace
una sola multiplicación; n² sigue cabiendo en `long`, porque no pasa de
10¹⁸: {1336_math_optimized.java}.

### Mejora medida

Las medidas emparejadas describen cada versión, no garantizan mejora
universal del 30% ni crean otra admisión. Go actual pasa de 0.031 s /
1068 KB a 0.015 s / 792 KB: memoria 25,84% menor, tiempo separado
por un tick mostrado, sin prueba portátil de aceleración. Se conservan
bases útiles y medidas emparejadas de cada ejecución.

- `1336_math_optimized.java`: reducción de tiempo +0.00%; reducción de
  memoria +77.24%; base: `1336_math.java`.

`1336_math_optimized.py`. Conserva m=n², k=n exactamente: m²=n⁴=k³*n. Cumple los límites sin factorizar n. Con n<=10^9 el mayor valor emitido es 10^18, seguro incluso en i64 con signo. Aritmética acotada y espacio O(1). Usa una llamada a print con separador de salto de línea en vez de dos; toda la aritmética sigue siendo entera. El programa independiente para el juez vacía stdout antes de os._exit(0), omitiendo la finalización normal del intérprete. Su propio Accepted acredita la mejora de memoria. El cambio de salida por sí solo no mejora la complejidad asintótica y su beneficio de ejecución no se garantiza en otras plataformas. La versión sencilla no cambia.

Frente a `1336_math.py`: tiempo 0.062 s → 0.109 s; memoria 352 KB → 196 KB.

`1336_math_optimized.rs`. Conserva m=n², k=n exactamente: m²=n⁴=k³*n. Cumple los límites sin factorizar n. Con n<=10^9 el mayor valor emitido es 10^18, seguro incluso en i64 con signo. Aritmética acotada y espacio O(1). Emite los dos enteros directamente en líneas separadas, sin formato Rust ni String de entrada decodificada. La versión Rust lee y escribe mediante el entorno de C, sin conservar un String de entrada decodificada ni construir un String de salida con formato. Se conserva la fuente sencilla con Accepted.

Frente a `1336_math.rs`: tiempo 0.015 s → 0.031 s; memoria 240 KB → 60 KB.

### Nuevas versiones aceptadas

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

`1336_parsing_optimized.go`. Se usa conversión directa por tipos con un búfer recargable de 256 bytes y salida compacta con escrituras completas. Los negativos se acumulan con signo, incluido el mínimo entero, sin reflexión de entrada ni despacho genérico de salida. Se especializan la conversión de tokens y la salida numérica para los tipos usados, eliminando ramas generales innecesarias y conservando algoritmo y comentarios.

Accepted #11329107 (Go 1.14 x64): **0.015 s / 792 KB**. Comparación archivada: `1336_math.go` (Go 1.14 x64) — 0.031 s / 1068 KB (#11285034).

## Notas por lenguaje

Rigen los [criterios comunes](../../RATING_CRITERIA.md), sin primer
puesto separado ni admisión sólo por mejora. Se excluyen rivales
inferiores a 0.015 s. Bajo 1024 KB sólo cuenta tiempo. Java rápido
cumple en 7/81 y CPython base en 1/45. PyPy rápido tiene 25/45:
supera diez y el corte top 15% de 7; conserva el asterisco pese a
memoria 1/45. Go tiene dos rivales exactos, segunda referencia:
límite temporal 0.031 s y memoria 1150 KB para la base de 1068 KB;
Go rápido sólo compara tiempo.

Rust carece de rivales aun tras fallback del mismo lenguaje: estado
numérico desconocido. La base Rust conserva una aprobación anterior
vinculada a enunciado/fuentes, del lote asistido por modelo con
excepciones adjudicadas manualmente. Su vínculo no cambia, pero no
aprueba la fuente rápida distinta ni crea primer puesto numérico.
La memoria menor por sí sola no establece admisión.

En `1336_parsing_optimized.go` sólo se nombran capacidades de búfer para el lint; valores, algoritmo y comentarios no cambian. Accepted #11329107 y sus medidas corresponden a los bytes exactos previos. La revisión espera Accepted propio en el próximo lote grande.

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
| [1336_math_optimized.py](1336_math_optimized.py) \* | PyPy 3.10 x64 | math | O(1) | AC | 0.109 s | 196 KB | 11324908 |
| [1336_math_optimized.rs](1336_math_optimized.rs) \* | Rust 1.75 x64 | math | O(1) | AC | 0.031 s | 60 KB | 11324871 |
| [1336_parsing_optimized.go](1336_parsing_optimized.go) | Go 1.14 x64 | parsing | O(1) | AC | 0.015 s | 856 KB | 11331001 |

\* PyPy falla la meta temporal conocida; Rust rápido no tiene referencia numérica ni aprobación cualitativa propia vinculada. La aprobación anterior sólo corresponde al Rust sencillo conservado.

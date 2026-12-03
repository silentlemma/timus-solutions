# 1496. Nombres de equipo repetidos

[Timus 1496](https://acm.timus.ru/problem.aspx?space=1&num=1496) · dificultad 49 · implementation

Problema original de Sergey Pupyrev, del Decimotercer Campeonato por Equipos de Programación para Escolares de la Región de Sverdlovsk, 14 de octubre de 2006.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Verificación actual del código fuente.** Las tablas actuales vinculan los archivos revisados con envíos Accepted cuyo código está verificado. Las notas anteriores sobre envíos pendientes o filas históricas describen el estado previo al reenvío; sus afirmaciones de espera de Accepted quedan sustituidas por esta verificación. El tiempo y la memoria de cada fila actual proceden de su único envío indicado. Las versiones sencillas separadas se conservan por claridad y no son objetivos de optimización.

## Tarea

En los últimos 10 minutos de un concurso llegaron N envíos
(0 ≤ N ≤ 100), cada uno de un equipo con un nombre de hasta 30 letras
minúsculas y cifras. Hay que escribir, en cualquier orden, todos los
equipos que enviaron más de una vez.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

La primera línea contiene N. Cada una de las N líneas siguientes contiene un nombre de equipo de hasta 30 caracteres a–z y 0–9.

## Salida

Los equipos con más de un envío, uno por línea.

## Comprobación

El verificador divide la salida en nombres separados por espacio en blanco y compara el conjunto con los equipos repetidos esperados. Cada nombre debe aparecer exactamente una vez; se rechazan duplicados, omisiones y nombres extra. El orden y el formato de espacios son libres. Sin equipos repetidos, la salida vacía es válida.

## Ejemplos

### Ejemplo 1

Entrada:

```
8
alpha
beta
alpha
gamma
beta
beta
delta
alpha
```

Salida:

```
alpha
beta
```

## Solución

Se cuentan los envíos de cada equipo y se imprime una sola vez cada nombre con contador superior a uno. El orden de primera aparición es opcional, pero hace estable la salida. Los contadores C++ usan map ordenado; los demás mapas hash. Las cotas detalladas de tiempo y memoria se indican debajo.

Sean L <= 30 la longitud máxima del nombre, D <= N los equipos distintos e I los bytes de entrada. C++ usa map ordenado: O(N L log(N+1)) tiempo máximo contando comparaciones de cadenas. Los contadores Go, Java, Python y Rust usan mapas hash: O(NL) esperado supone operaciones ordinarias constantes después del hash; O(N²L) es una cota superior conservadora sin suponer ausencia de colisiones, no que todos los runtimes la alcancen. Mapas y listas de primera aparición/salida usan O(DL) incluyendo nombres. Los lectores completos Python/Rust y Go optimizado retienen además O(I) entrada; Python sencillo guarda también O(N) referencias a tokens. El archivo Python de ordenación usa O(NL log(N+1)) tiempo de comparación y O(NL + I) memoria, con todos los nombres y espacio de ordenación. L está acotado; solo con esa salvedad se reducen a las cotas habituales en N.

Detalles a tener en cuenta:

- un equipo que envió muchas veces se escribe una sola vez (prueba 01);
- los nombres son texto, así que «0» y «00» son equipos distintos
  (prueba 04);
- si ningún equipo se repite, la salida queda vacía (pruebas 02, 03,
  05).

## Soluciones optimizadas

Las soluciones optimizadas (C++, Java) no guardan la lista de primeras
apariciones: un equipo entra en la respuesta en cuanto se lee su segundo
envío. C++ lo imprime en ese momento; Java lo añade a un `StringBuilder`
e imprime toda la respuesta al final. El orden de la salida difiere del
de las soluciones sencillas, lo que el enunciado permite.

La solución optimizada en C++ lee los nombres con `scanf` en un búfer de
31 bytes en lugar de `iostream`: 184 KB en lugar de 412 KB, con el mismo
tiempo. La solución optimizada en Java lee la entrada en bloques de
256 bytes y separa a mano cada nombre de equipo, de a lo sumo 30
caracteres, en lugar de usar `Scanner`: 0.093 s en lugar de 0.156 s y
428 KB en lugar de 3944 KB.

Ordenar los nombres de equipos e imprimir una vez cada nombre adyacente repetido, sin guardar un diccionario de frecuencias. El envío aceptado 11324351 tardó 0.093 s y usó 220 KB. La versión sencilla tardó 0.062 s y usó 336 KB. El tiempo registrado es mayor que el de la versión sencilla.

### Nuevas versiones aceptadas

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

`1496_implementation_optimized.go`. Se conservan el algoritmo y sus casos límite. Se sustituye fmt por conversión de números y palabras y un búfer de salida reutilizable. La entrada completa se guarda en bytes: se intercambia ese espacio por un menor coste de la E/S general.

Accepted #11328561 (Go 1.14 x64): **0.015 s / 992 KB**. Comparación archivada: `1496_implementation.go` (Go 1.14 x64) — 0.015 s / 1116 KB (#11287228).

Pendiente de validar código exacto: `1496_implementation_optimized.go` da nombre a constantes numéricas existentes exigidas por el linter estructural. Valores, condiciones y algoritmo no cambian. Accepted #11328561 y la tabla pertenecen a los bytes anteriores. Las afirmaciones de cobertura de ese archivo describen la revisión Accepted anterior; esta necesita un Accepted nuevo para confirmar métricas y cobertura.

## Notas por lenguaje

C++ y Java optimizados emiten o recogen el nombre en su segunda aparición, omitiendo una lista separada de primera aparición. Go optimizado conserva conteo/orden y cambia entrada/salida; sigue guardando toda la entrada. El diccionario Python sencillo y su alternativa de ordenación son implementaciones distintas. La auditoría actual exacta admite C++, Python y Rust sencillos y los Go/Java optimizados elegidos; la alternativa PyPy ordenada se conserva Accepted por debajo del umbral, como indica su marca. La admisión sigue los [criterios comunes](../../RATING_CRITERIA.md), incluido solo tiempo por debajo de 1024 KB.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1496_implementation.cpp](1496_implementation.cpp) | G++ 13.2 x64 | implementation | O(NL log(N+1)) | AC | 0.015 s | 412 KB | 11287227 |
| [1496_implementation.go](1496_implementation.go) | Go 1.14 x64 | implementation | O(NL) expected; O(N²L) conservative worst | AC | 0.015 s | 1116 KB | 11287228 |
| [1496_implementation.java](1496_implementation.java) | Java 1.8 | implementation | O(NL) expected; O(N²L) conservative worst | AC | 0.156 s | 3944 KB | 11287230 |
| [1496_implementation.py](1496_implementation.py) | Python 3.12 x64 | implementation | O(NL) expected; O(N²L) conservative worst | AC | 0.062 s | 336 KB | 11287229 |
| [1496_implementation.rs](1496_implementation.rs) | Rust 1.75 x64 | implementation | O(NL) expected; O(N²L) conservative worst | AC | 0.031 s | 412 KB | 11287231 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1496_implementation_optimized.cpp](1496_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(NL log(N+1)) | AC | 0.015 s | 184 KB | 11303613 |
| [1496_implementation_optimized.java](1496_implementation_optimized.java) | Java 1.8 | implementation | O(NL) expected; O(N²L) conservative worst | AC | 0.093 s | 428 KB | 11303755 |
| [1496_sorting.py](1496_sorting.py) \* | PyPy 3.10 x64 | sorting | O(NL log(N+1)) | AC | 0.093 s | 220 KB | 11324351 |
| [1496_implementation_optimized.go](1496_implementation_optimized.go) | Go 1.14 x64 | implementation | O(NL) expected; O(N²L) conservative worst | AC | 0.031 s | 976 KB | 11333021 |

\* Accepted; aún no se alcanza el objetivo de [RATING_CRITERIA.md](../../RATING_CRITERIA.md). Esta versión puede optimizarse más.

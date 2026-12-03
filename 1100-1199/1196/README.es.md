# 1196. Cuántas fechas de la lista de un estudiante tiene también el profesor

[Timus 1196](https://acm.timus.ru/problem.aspx?space=1&num=1196) · dificultad 52 · binary_search, hashing

Problema original del folclore, del Quinto Campeonato por Equipos de Programación para Escolares, 2 de marzo de 2002.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Accepted de la revisión actual de comentarios.** `1196_binary_search_optimized.cpp` — #11335527, 0.046 s / 248 KB. Los algoritmos ejecutables no cambian. Cada par de tiempo y memoria procede de un único envío del código exacto; las comparaciones anteriores son históricas.

## Tarea

Un profesor tiene una lista ordenada de `1 ≤ N ≤ 15000` años, y un
estudiante escribe `1 ≤ M ≤ 10⁶` años en cualquier orden; ambas listas
pueden repetir años, cada uno de 1 a `10⁹`. Hay que contar las entradas
de la lista del estudiante que también aparecen en la del profesor.

Límite de tiempo: 1.5 segundos. Límite de memoria: 64 MB.

## Entrada

`N` y los años del profesor, uno por línea, y luego `M` y los del
estudiante.

## Salida

El número de entradas que coinciden.

## Evaluación

Las pruebas comparan exactamente el token entero de respuesta e ignoran blancos y saltos de línea entre tokens. No exigen un formato particular de blancos alrededor.

## Ejemplos

### Ejemplo 1

Entrada:

```
3
1400
1700
2001
6
1700
1400
1700
1600
2001
1999
```

Salida:

```
4
```

## Solución

La lista del profesor ya viene ordenada, así que cada año del estudiante
se busca por bisección; cada coincidencia cuenta, incluidas las
repeticiones del lado del estudiante, mientras que las repeticiones del
lado del profesor no cambian nada. `O(N + M log(N + 1))`. Hay hasta 1 015 002 enteros incluidos ambos recuentos.
El análisis con búfer cambia el coste de entrada; los tiempos del programa
completo no separan la lectura de las búsquedas.

La búsqueda binaria tarda O(N + M log(N + 1)), incluido N = 1; leer I bytes añade O(I). C++/Go/Java conservan O(N) años de la lista del profesor y búferes fijos; Rust optimizado hace lo mismo con 65536 bytes de búfer. Rust sencillo conserva además el String completo de entrada O(I). Python usa O(U + L) de espacio para U años distintos de la lista del profesor y la mayor línea actual de L bytes, con U ≤ N. Ambas versiones Python procesan años estudiantiles en flujo, sin guardar M consultas; tiempo esperado del conjunto hash O(N + M), más lectura. No es garantía de peor caso ante colisiones.

Detalles a tener en cuenta:

- un año que el estudiante escribe dos veces cuenta dos veces;
- la entrada tiene alrededor de un millón de líneas, así que una lectura lenta
  línea a línea puede pasarse de tiempo en algunos lenguajes.

Las respuestas se compararon con una solución escrita aparte, que usa un
conjunto hash, en todas las pruebas.

Las revisiones de los fuentes descritas arriba ya obtuvieron sus propios Accepted. Las tablas de soluciones indican los envíos finales que corresponden a cada fuente y sus mediciones conjuntas de tiempo y memoria; las observaciones anteriores describen revisiones previas. Se conservan todas las implementaciones sencillas con valor didáctico.

## Soluciones optimizadas

**Mediciones históricas anteriores al reenvío de comentarios.** La solución optimizada en C++ analiza a mano hasta 1 015 002 enteros
desde bloques de 64 KB leídos con `fread`, en lugar de llamar a `scanf`
para cada uno: 0.046 s en lugar de 0.687 s, con casi la misma memoria
(260 KB frente a 256 KB). La búsqueda binaria es la misma.

La solución optimizada en Go analiza las fechas a mano desde un lector
con búfer de 4 KB en lugar de un escáner de palabras con búfer de 1 MB,
las guarda como `int32` y las busca con su propia búsqueda binaria:
0.062 s en lugar de 0.171 s y 996 KB en lugar de 5576 KB. La solución
optimizada en Rust analiza las fechas a mano desde un búfer de 64 KB en
lugar de leer toda la entrada en una cadena y las guarda como `u32`:
320 KB en lugar de 9300 KB; el tiempo emparejado sube de 0.031 s a 0.046 s. La solución optimizada
en Python aprovecha que cada línea tiene una sola fecha: convierte cada
línea tal cual y cuenta las fechas conocidas con `map` en lugar de un
bucle de Python: 0.343 s en lugar de 0.687 s y 1324 KB en lugar de
1456 KB.

## Notas por lenguaje

Rigen los [criterios compartidos](../../RATING_CRITERIA.md) y la auditoría guardada ligada a fuentes. Todas las optimizadas cumplen; Rust sencillo también. Las otras bases siguen didácticas sin estrella incluso al fallar metas numéricas. Bajo 1024 KB solo cuenta tiempo. Ambas filas Python y Go/Rust sencillos usan al menos 1024 KB y necesitan ambas métricas; Python optimizado y Rust sencillo cumplen ambas. Go y Rust usan comparación de referencia para sus 7 y 4 rivales exactos respectivamente, con margen temporal de un tic mostrado. No hay requisito separado de primer puesto o mejora del 30%.

Solo se añadió un comentario explicativo del búfer de entrada a `1196_binary_search_optimized.java`; el programa ejecutable no cambia. Su fila #11302071 y 0.218 s / 420 KB permanece como evidencia histórica Accepted emparejada.

- Python guarda los años del profesor en un conjunto; los demás lenguajes
  buscan por bisección en el arreglo ordenado.
- Python lee los años del estudiante línea a línea. Partir toda la
  entrada de una vez deja vivas a la vez un millón de cadenas pequeñas,
  unos 62 MB, y esa versión superó el límite de 64 MB en la prueba 8.

Leer los años directamente de un búfer de bytes y buscarlos en el arreglo ordenado de enteros. El envío aceptado 11302071 tardó 0.218 s y usó 420 KB. La versión sencilla tardó 0.328 s y usó 592 KB.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1196_binary_search.cpp](1196_binary_search.cpp) | G++ 13.2 x64 | binary_search | O(N + M log(N + 1)) | AC | 0.687 s | 256 KB | 11283484 |
| [1196_binary_search.go](1196_binary_search.go) | Go 1.14 x64 | binary_search | O(N + M log(N + 1)) | AC | 0.171 s | 5576 KB | 11283485 |
| [1196_binary_search.java](1196_binary_search.java) | Java 1.8 | binary_search | O(N + M log(N + 1)) | AC | 0.328 s | 592 KB | 11303453 |
| [1196_binary_search.rs](1196_binary_search.rs) | Rust 1.75 x64 | binary_search | O(N + M log(N + 1)) | AC | 0.031 s | 9300 KB | 11283493 |
| [1196_hashing.py](1196_hashing.py) | Python 3.12 x64 | hashing | O(N + M) expected | AC | 0.687 s | 1456 KB | 11283490 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1196_binary_search_optimized.cpp](1196_binary_search_optimized.cpp) | G++ 13.2 x64 | binary_search | O(N + M log(N + 1)) | AC | 0.046 s | 248 KB | 11335527 |
| [1196_binary_search_optimized.go](1196_binary_search_optimized.go) | Go 1.14 x64 | binary_search | O(N + M log(N + 1)) | AC | 0.062 s | 996 KB | 11303718 |
| [1196_binary_search_optimized.rs](1196_binary_search_optimized.rs) | Rust 1.75 x64 | binary_search | O(N + M log(N + 1)) | AC | 0.046 s | 320 KB | 11303720 |
| [1196_hashing_optimized.py](1196_hashing_optimized.py) | Python 3.12 x64 | hashing | O(N + M) expected | AC | 0.343 s | 1324 KB | 11303721 |
| [1196_binary_search_optimized.java](1196_binary_search_optimized.java) | Java 1.8 | binary_search | O(N + M log(N + 1)) | AC | 0.218 s | 456 KB | 11331037 |

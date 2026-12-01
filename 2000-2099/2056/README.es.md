# 2056. Determinar la categoría de beca

[Timus 2056](https://acm.timus.ru/problem.aspx?space=1&num=2056) · difficulty 41 · implementation

Problema popular, del Campeonato de Programación Deportiva de los Urales 2015.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Verificación actual del código fuente.** Las tablas actuales vinculan los archivos revisados con envíos Accepted cuyo código está verificado. Las notas anteriores sobre envíos pendientes o filas históricas describen el estado previo al reenvío; sus afirmaciones de espera de Accepted quedan sustituidas por esta verificación. El tiempo y la memoria de cada fila actual proceden de su único envío indicado. Las versiones sencillas separadas se conservan por claridad y no son objetivos de optimización.

## Tarea

Un estudiante aprobó n exámenes con notas enteras de 3 a 5, ambos extremos incluidos. Indicar la beca:
`None` si hay algún 3; si no, `Named` si todas las notas son 5; si no,
`High` si la media es al menos 4,5; y `Common` en los demás casos. Los
límites son 1 segundo y 64 MB.

## Entrada

El número de exámenes n, 1 ≤ n ≤ 10, y después n líneas con una nota
cada una.

## Salida

Una palabra, respetando mayúsculas.

## Evaluación

Las salidas se comparan token a token.

## Ejemplos

```
6
5
4
4
5
5
4
```

```
High
```

```
5
5
5
3
5
5
```

```
None
```

El primer ejemplo propio tiene seis notas que suman 27: media exactamente 4,5 y resultado High. Incluye cuatros, por lo que no es Named. El segundo tiene cuatro cincos y un tres, media 4,6; el tres tiene prioridad y determina None.

## Solución

Se leen las notas guardando su suma S y su mínimo. Luego se aplican las
reglas en orden: cualquier 3 da `None`; todo cincos da `Named`; una
media de al menos 4.5 da `High`, comprobado en enteros como 2S ≥ 9n; lo
demás es `Common`. `O(n)`.

El recorrido de clasificación cuesta O(n) tiempo y O(1) estado agregado. Sean I el tamaño del texto de entrada y T la longitud máxima de un token o línea. Ambos Python retienen toda la entrada y tokens; Rust sencillo retiene un String: espacio auxiliar O(I). Las bases C++, Go y Java procesan notas incrementalmente; aparte de búferes y un token/línea temporal de como máximo O(T), el estado retenido es constante. Con representación entera ordinaria de longitud acotada, T es constante y estos puertos usan O(1) espacio auxiliar. El lector Go propio conserva solo su búfer fijo de 256 bytes y acumulador numérico: O(1) incluso entre recargas. Leer el texto real cuesta O(I); O(n) para clasificar supone tokens de notas de longitud acotada.

Detalles a tener en cuenta:

- un 3 pesa más que cualquier media;
- todo cincos es `Named`, no `High`;
- el umbral 4.5 es inclusivo: un 4 y un 5 dan `High`.

## Soluciones optimizadas

`2056_implementation_optimized.py`. Analiza notas como enteros, guardando presencia de 3 y cantidad de 4. Para notas 3,4,5 sin ningún 3, media al menos 4.5 equivale a que el doble de cuatros no supere n. Conserva los cuatro textos de beca. Evita actualizar mínimo y suma; a diferencia del experimento descartado por escritura de bytes, interpreta numéricamente signos más y ceros iniciales. O(n) tiempo, O(I) tokens retenidos; conserva la sencilla basada en media. La fila Accepted indica el runtime real y sus medidas emparejadas. Vacía salida antes de os._exit(0), que omite cierre del intérprete; la mejora medida de memoria depende del runtime y no implica aceleración asintótica.

Frente a `2056_implementation.py`: tiempo 0.078 s → 0.125 s; memoria 472 KB → 228 KB.

La solución optimizada en C++ lee con `scanf` e imprime con `puts` en
lugar de `iostream` y `std::string`: 116 KB en lugar de 420 KB, con el
mismo tiempo.

`2056_parsing_optimized.go`. Se analizan las notas decimales con un búfer de bytes acotado, lectura directa de la entrada estándar y escritura completa. Una nota de 3 determina None inmediatamente, sin leer las restantes. En otro caso se mantienen el mínimo, la suma y la comparación entera con el umbral de 4,5. Tiempo máximo O(n) y espacio auxiliar O(1); se conserva la implementación sencilla.

Accepted #11329388 (Go 1.14 x64): **0.015 s / 260 KB**.

La revisión Go actual solo corrige el comentario del bucle de escritura; el código ejecutable no cambia y necesita un nuevo Accepted de la fuente exacta. El envío #11329388 y la fila 0.015 s / 260 KB siguen como evidencia histórica de los bytes anteriores, no como recibo de esta revisión de comentario.

## Notas por lenguaje

La discusión del 18 de noviembre de 2026 usaba una instantánea guardada sin cortes por ID ni fecha; las observaciones Accepted emparejadas conservan su sentido histórico. La política compartida actual excluye resultados ajenos inferiores a 0.015 s antes de contar o seleccionar grupos y solo aplica el mínimo a nuestros tiempos inferiores. Los resultados elegibles iguales comparten puesto. Es comparación de caché, no nueva descarga de la tabla.

`2056_implementation_optimized.py`: puesto de tiempo 272/297 y de memoria 1/297 en esta muestra comparable.

La admisión y los asteriscos actuales siguen los [criterios compartidos](../../RATING_CRITERIA.md): diez primeros o 15% superior, sustituidos por la comparación de referencia indicada en muestras pequeñas del mismo compilador. Si nuestra memoria es inferior a 1024 KB, solo se compara el tiempo. Las mediciones anteriores describen sus propias ejecuciones históricas.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [2056_implementation.cpp](2056_implementation.cpp) | G++ 13.2 x64 | implementation | O(n) | AC | 0.015 s | 420 KB | 11293663 |
| [2056_implementation.go](2056_implementation.go) | Go 1.14 x64 | implementation | O(n) | AC | 0.046 s | 1096 KB | 11293666 |
| [2056_implementation.java](2056_implementation.java) | Java 1.8 | implementation | O(n) | AC | 0.093 s | 420 KB | 11303532 |
| [2056_implementation.py](2056_implementation.py) | Python 3.12 x64 | implementation | O(n) | AC | 0.078 s | 472 KB | 11293667 |
| [2056_implementation.rs](2056_implementation.rs) | Rust 1.75 x64 | implementation | O(n) | AC | 0.015 s | 224 KB | 11293678 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [2056_implementation_optimized.cpp](2056_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(n) | AC | 0.015 s | 116 KB | 11303966 |
| [2056_implementation_optimized.py](2056_implementation_optimized.py) \* | PyPy 3.10 x64 | implementation | O(n) time; O(I) space | AC | 0.125 s | 228 KB | 11325602 |
| [2056_parsing_optimized.go](2056_parsing_optimized.go) | Go 1.14 x64 | parsing | O(n) time; O(1) auxiliary space | AC | 0.015 s | 268 KB | 11333017 |

\* Accepted; aún no se alcanza la meta de clasificación. Esta versión admite más optimización.

# 1700. Despertar

[Timus 1700](https://acm.timus.ru/problem.aspx?space=1&num=1700) · dificultad 482 · implementation

Problema original de Pavel Atnashev, del XIII Campeonato de los Urales de Programación Competitiva, 4 de abril de 2009.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Cada objeto tiene un conjunto de asociaciones. Para cada uno de varios
grupos de objetos, imprimir en orden alfabético las asociaciones comunes
a todos ellos, o «No solution.» si no hay ninguna.

Límite de tiempo: 2 segundos. Memoria: 64 MB.

## Entrada

Primera línea n (2≤n≤1000), después n definiciones `nombre: asociación asociación …`. La siguiente línea separada contiene m (1≤m≤1000), seguida de m grupos con al menos dos nombres existentes. Palabras latinas minúsculas y≤250 caracteres por línea. Se permiten listas vacías, asociaciones repetidas y miembros repetidos, con semántica de conjuntos.

## Salida

Una línea por grupo.

## Evaluación

El manifiesto usa `judging: exact`: compara salida completa tras rstrip(), ignorando solo blancos finales. Importan espacios/saltos internos, orden alfabético, mayúsculas y puntuación de No solution. No compara conjuntos de tokens ni acepta cualquier orden. Pruebas locales aparte comparan todos los bytes, incluido salto final. Ejemplo propio; anterior conservado 13.

## Ejemplos

### Ejemplo 1

Entrada:

```
3
lamp: warm light light
sun: bright warm light
ice: cold
3
lamp sun
lamp sun ice
lamp lamp
```

Salida:

```
light warm
No solution.
light warm
```

## Solución

Se guardan las asociaciones de cada objeto como un conjunto, por su
nombre. Para un grupo se intersecan los conjuntos de sus miembros y se
imprime el resultado ordenado, o «No solution.» si queda vacío. Todas
las líneas son cortas; un grupo requiere `O(L²)` consultas a
conjuntos. `O((n + m · L) · L log(n + L))` para líneas de longitud
L.

Espacio auxiliar: S caracteres guardados de definiciones/nombres, E membresías, J grupo máximo, C respuesta individual máxima y B salida total. C++/Java sencillos guardan diccionarios/conjuntos, copia de intersección y todas las respuestas: O(S+E+n+J+C+B). Go sencillo guarda diccionario y un grupo/resultado más I/O fijo, O(S+E+n+J+C), sin todo B. Python sencillo también guarda entrada dividida completa I y respuestas, O(I+S+E+n+B). Rust sencillo retiene String completo; nombres y palabras BTreeSet lo toman prestado, O(n+E) entradas, referencias/intersección/join actual y B acumulado: O(I+n+E+J+C+B). Se cuenta contenido variable de cadenas, no solo elementos.

C++/Go rápidos conservan membresías enteras, vocabulario compartido y consulta/intersección/resultado actual. C++ posee grafías; claves substring Go pueden mantener viva toda línea de definición: caracteres físicos O(I_def), no solo vocabulario distinto. Python streaming conserva frozensets y cadenas compartidas más grupo/intersección/una respuesta. Java sorting guarda arreglos ordenados y copia actual, BufferedWriter emite al instante. Evitan todo B, pero conservan definiciones. Internar cambia constantes/duplicación, no implica memoria O(1).

Trampas:

- una asociación puede aparecer dos veces en un objeto, pero se
  imprime una vez (test 02);
- un grupo puede nombrar dos veces el mismo objeto (test 03);
- un objeto puede no tener ninguna asociación, y entonces su línea
  acaba justo después de los dos puntos.

Pruebas independientes representan membresía como máscaras enteras y verifican orden, repeticiones y definiciones intactas tras consultas sucesivas.

## Notas por lenguaje

Cobertura actual con [criterios comunes](../../RATING_CRITERIA.md); todas las filas alcanzan 1024 KB y comparan ambas métricas. C++ cubre con IDs (tiempo 2/29,memoria 7/29); sencillo 15/29,19/29 falla. Java sorting 1/25 en ambas cubre; sencillo 3/25,13/25 falla memoria. Las frases antiguas sobre bases admitidas corresponden a instantáneas previas.

CPython tiene dos rivales exactos: segundo #10584929 (0.500 s /12884 KB), límites 0.575 s /14816.60 KB. Sencillo 0.359 s /13596 KB y streaming 0.343 s /8920 KB cumplen ambos; puestos familiares no sustituyen comparación pequeña. Go sin rival actual pero dos Go 1.3 antiguos tras ampliar versiones: ambas fuentes cumplen puestos ordinarios tiempo 1/3/memoria 3/3. Rust un rival exacto #11287438 (0.218 s /5544 KB), límites 0.25070 s /6375.60 KB: optimizado 0.046 s /5216 KB cumple ambos, sencillo 0.546 s /3604 KB falla tiempo. Sin excepciones manuales. Se conservan sencillos; bases Go/Python pueden cubrir sin copias idénticas, alternativas distintas quedan. Pares Accepted intactos.

## Soluciones optimizadas

C++/Go internan asociaciones en IDs compartidos y guardan listas ordenadas sin duplicados. La consulta copia la más corta, intersecta con dos índices y ordena las grafías supervivientes al emitir. No modifica objetos; repeticiones no alteran el conjunto. Python lee frozensets de cadenas internadas y copia el menor. Todos transmiten respuestas. Con T caracteres de entrada, A asociaciones máximas, K miembros y W longitud de palabra: intersección O(KA), ordenación O(A log A·W), hash con cotas esperadas. Se comparten grafías sin guardar toda entrada/salida. Se conservan bases de conjuntos; la cobertura actual Java/Rust usa sus alternativas distintas de arreglos ordenados/IDs enteros.

El envío aceptado en Go 1.14 x64 tarda 0.062 s frente a 0.765 s de la base y usa 10 348 KB frente a 8908 KB.

En la instantánea de comparación anterior, las implementaciones base [1700_implementation.java](1700_implementation.java), [1700_implementation.rs](1700_implementation.rs) cumplían la regla de inclusión del 15% superior o de las diez primeras posiciones en ambas métricas. Sus mediciones se conservan en la tabla de versiones sencillas.

Guardar cada conjunto de asociaciones en un arreglo ordenado e intersectarlos con dos punteros. Escribir cada respuesta al procesarla. El envío aceptado 11324225 tardó 0.250 s y usó 8 536 KB. La versión sencilla tardó 0.437 s y usó 12376 KB.

### Nuevas versiones aceptadas

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

`1700_hashing_sorting_optimized.rs`. Se internan las palabras con identificadores en orden lexicográfico y se intersectan conjuntos enteros ordenados, empezando por el menor. Cada objeto se busca una vez. A cuenta asociaciones, Q los nombres consultados, W las longitudes de conjuntos participantes e I/O el tamaño de entrada y salida. La entrada de C llama directamente al solucionador y vacía la salida de Rust antes de volver; se conserva la implementación de entrada habitual.

Para Rust generalizado, A son todas las apariciones de asociaciones, Q todos los nombres consultados, W suma de longitudes de listas participantes, I/O entrada/salida en caracteres y H≥1 longitud máxima de palabra. Ordenar IDs lexicográficos compara cadenas: O(A log(A+1)·H), cota que cubre ordenar IDs de cada objeto. Ordenar referencias de consulta por tamaño suma O(Q log(Q+1)); intersecciones O(W). Total esperado O(A H log(A+1)+Q log(Q+1)+W+I+O), espacio O(A+I+O). H≤250 aquí, pero no desaparece de fórmula general. Nombres/vocabulario toman prestada entrada retenida; rank/order/vocabulario y listas enteras O(A), y se acumula salida completa.

Accepted #11329024 (Rust 1.75 x64): **0.046 s / 5216 KB**. Comparación archivada: `1700_implementation.rs` (Rust 1.75 x64) — 0.593 s / 3584 KB (#11289079).

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1700_implementation.cpp](1700_implementation.cpp) | G++ 13.2 x64 | implementation | O((n + m · L) · L log(n + L)) | AC | 0.343 s | 7776 KB | 11329300 |
| [1700_implementation.go](1700_implementation.go) | Go 1.14 x64 | implementation | O((n + m · L) · L log(n + L)) | AC | 0.765 s | 8908 KB | 11289071 |
| [1700_implementation.java](1700_implementation.java) | Java 1.8 | implementation | O((n + m · L) · L log(n + L)) | AC | 0.421 s | 12352 KB | 11329305 |
| [1700_implementation.py](1700_implementation.py) | Python 3.12 x64 | implementation | O((n + m · L) · L log(n + L)) | AC | 0.359 s | 13596 KB | 11329306 |
| [1700_implementation.rs](1700_implementation.rs) | Rust 1.75 x64 | implementation | O((n + m · L) · L log(n + L)) | AC | 0.546 s | 3604 KB | 11329307 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1700_hashing_sorting.cpp](1700_hashing_sorting.cpp) | G++ 13.2 x64 | hashing, sorting | O(T + nA log A + m(KA + A log A·W)) expected | AC | 0.046 s | 6148 KB | 11315323 |
| [1700_hashing_sorting.go](1700_hashing_sorting.go) | Go 1.14 x64 | hashing, sorting | O(T + nA log A + m(KA + A log A·W)) expected | AC | 0.062 s | 10348 KB | 11315329 |
| [1700_implementation_optimized.py](1700_implementation_optimized.py) | Python 3.12 x64 | implementation | O(T + m(KA + A log A·W)) expected | AC | 0.343 s | 8920 KB | 11315330 |
| [1700_sorting.java](1700_sorting.java) | Java 1.8 | sorting | O((n + m · L) · L log(n + L)) | AC | 0.250 s | 8 536 KB | 11324225 |
| [1700_hashing_sorting_optimized.rs](1700_hashing_sorting_optimized.rs) | Rust 1.75 x64 | hashing, sorting | O(A H log(A+1) + Q log(Q+1) + W + I + O) expected time; O(A+I+O) space | AC | 0.046 s | 5216 KB | 11329024 |

**Mediciones actuales.** Las tablas registran las últimas ejecuciones Accepted del código exacto conservado. Las comparaciones anteriores describen ejecuciones históricas; la admisión actual sigue los [criterios compartidos](../../RATING_CRITERIA.md).

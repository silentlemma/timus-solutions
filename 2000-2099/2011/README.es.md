# 2011. Al Menos Seis Ordenaciones Distintas

[Timus 2011](https://acm.timus.ru/problem.aspx?space=1&num=2011) · dificultad 103 · combinatorics

Problema original de Alexey Kungurtsev, del Concurso Regional por Equipos de Programación de los Urales 2013.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Dispones de `n` símbolos de tres tipos posibles. Ordena todos para
formar una palabra de longitud `n`; los símbolos iguales son
indistinguibles. Decide si existen al menos seis palabras diferentes.
Cada símbolo disponible debe usarse exactamente una vez.

## Entrada

La primera línea contiene `n`, `1 ≤ n ≤ 100`. La segunda contiene `n`
enteros entre 1 y 3 que indican los tipos. Tiempo límite 0,5 segundos y
memoria 64 MB.

## Salida

Escribe `Yes` si existen al menos seis palabras, y `No` en caso
contrario. Se distinguen mayúsculas y minúsculas. La respuesta única se
compara por tokens.

## Evaluación

Las salidas se comparan token a token.

## Ejemplos

```
6
2 2 2 2 2 3
```

```
Yes
```

Las cinco copias del tipo 2 son indistinguibles. El único símbolo de tipo 3 puede ocupar cualquiera de las seis posiciones: hay exactamente seis palabras y se cumple el umbral inclusivo. El método incremental llega a seis por primera vez en el último símbolo.

## Solución

Las piezas de un mismo tipo son iguales, así que k piezas con c₁, c₂, c₃
de cada tipo forman k!/(c₁!·c₂!·c₃!) palabras distintas. Se leen las
piezas una a una y se mantiene esta cuenta para las leídas: cuando llega
la k-ésima pieza y su tipo aparece ahora c veces, la cuenta se
multiplica por k y se divide exactamente entre c. En cuanto la cuenta
llega a 6, la respuesta es `Yes`: las piezas restantes, añadidas en un
orden fijo, mantienen distintas las palabras. Si nunca llega a 6, la
respuesta es `No`. `O(n)`.

Antes de cada paso la cuenta es a lo sumo 5, así que 5 · 100 cabe en
cualquier tipo entero; se multiplica antes de dividir.

Detalles a tener en cuenta:

- exactamente seis palabras ya es `Yes`;
- no hay que calcular los factoriales completos: se desbordan.

## Soluciones optimizadas

`2011_combinatorics_optimized.py` tiene Accepted exacto CPython 3.12 x64 #11327046, 0.078 s / 732 KB. El grupo guardado el 20 de noviembre de 2026 de compiladores actuales de la familia Python da tiempo 1/52 y memoria 41/52. Bajo 1024 KB solo se exige tiempo: el puesto 1 cumple la regla compartida y la fila correctamente no tiene asterisco, sin meta separada de primer puesto. Los mismos bytes exactos tienen también el Accepted histórico PyPy 3.10 x64 #11325480, 0.156 s / 264 KB. Se conservan las dos parejas por separado: la tabla elige CPython y la comparación antigua de memoria siguiente pertenece a PyPy. No se añade otra copia Python ni otro algoritmo; se conservan las bases.

`2011_combinatorics_optimized.py`. Mantiene la recurrencia multinomial exacta ways=ways*length/count[value] y termina al llegar a seis. Analiza bloques de 4096 bytes a tres frecuencias sin materializar todos los enteros antes de salir. Añadir un elemento no reduce las permutaciones, por lo que el sufijo no leído no anula el éxito. O(n) tiempo peor caso y O(B) espacio para tokens acotados y bloque B. La fila Accepted indica el runtime real y sus medidas emparejadas. Vacía salida antes de os._exit(0), que omite cierre del intérprete; la mejora medida de memoria depende del runtime y no implica aceleración asintótica.

Frente a `2011_combinatorics.py`: tiempo 0.109 s → 0.156 s; memoria 516 KB → 264 KB.

`2011_combinatorics_optimized.java`. Conserva la cuenta multinomial incremental ways=ways*length/count[newType], parando al alcanzar seis. Añadir un símbolo no reduce la cuenta, así que tras Yes se puede ignorar el resto. Java mantiene la parada temprana y sustituye Scanner. Rust elimina String completo y vector de valores, consumiendo cada tipo directamente. Solo tres contadores: tiempo peor caso O(n), espacio auxiliar O(1). Antes de actualizar ways<=5 y n<=100: producto máximo 500, sin factoriales ni enteros grandes. Mantiene umbral >=6 y mayúsculas Yes/No.

Frente a `2011_combinatorics.java`: tiempo 0.125 s → 0.109 s; memoria 1668 KB → 496 KB.

`2011_combinatorics_optimized.rs`. Conserva la cuenta multinomial incremental ways=ways*length/count[newType], parando al alcanzar seis. Añadir un símbolo no reduce la cuenta, así que tras Yes se puede ignorar el resto. Java mantiene la parada temprana y sustituye Scanner. Rust elimina String completo y vector de valores, consumiendo cada tipo directamente. Solo tres contadores: tiempo peor caso O(n), espacio auxiliar O(1). Antes de actualizar ways<=5 y n<=100: producto máximo 500, sin factoriales ni enteros grandes. Mantiene umbral >=6 y mayúsculas Yes/No.

Frente a `2011_combinatorics.rs`: tiempo 0.062 s → 0.046 s; memoria 232 KB → 64 KB.

El C++ optimizado cuenta al leer con scanf y termina al alcanzar seis, sustituyendo iostream y el vector de n valores de la base. Pareja Accepted identificada: base #11292493, 0.031 s / 380 KB; optimizado #11303791, 0.015 s / 116 KB. Los tiempos mostrados difieren en un tick; esta observación emparejada no demuestra una aceleración estable ni otro algoritmo asintótico.

### Nuevas versiones aceptadas

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

`2011_combinatorics_optimized.go`. Se conservan el algoritmo y sus casos límite. Se sustituye fmt por conversión de números y palabras y un búfer de salida reutilizable. La entrada completa se guarda en bytes: se intercambia ese espacio por un menor coste de la E/S general.

Accepted #11328617 (Go 1.14 x64): **0.031 s / 964 KB**. Comparación archivada: `2011_combinatorics.go` (Go 1.14 x64) — 0.046 s / 1112 KB (#11292495).

## Notas por lenguaje

Las cinco familias usan los [criterios compartidos](../../RATING_CRITERIA.md): normalmente diez primeros o 15% superior, sustituidos por referencia y tolerancia de ticks prescritas con 1–10 rivales del compilador exacto. Nuestra memoria inferior a 1024 KB queda exenta. Se excluyen tiempos ajenos inferiores a 0.015 s antes de contar/seleccionar; solo se normalizan nuestros tiempos inferiores. No hay meta separada de primer puesto ni admisión por mejora del 30%. Se conservan las bases correctas y significativas.

Java optimizado #11324782 (0.109 s / 496 KB) tiene puestos guardados tiempo 8/127 y memoria 10/127: solo tiempo basta. La comparación histórica PyPy #11325480 (0.156 s / 264 KB) es tiempo 47/52, memoria 1/52, distinta de la pareja CPython seleccionada arriba. Go tiene dos rivales exactos Go 1.14: el segundo, #9192439 (0.031 s / 1236 KB), fija límite temporal 0.046 s y, cuando se exige memoria, 1421.40 KB. Cumplen tanto base #11292495 (0.046 s / 1112 KB) como optimizado #11328617 (0.031 s / 964 KB).

Rust carece de envíos rivales elegibles en compiladores actuales y antiguos: su clasificación numérica es desconocida, no un fallo medido. La auditoría aplica aparte una aprobación cualitativa del algoritmo vinculada al Rust optimizado #11324869, al C++ optimizado #11303791 y al enunciado inglés intacto. El registro existente procede de revisión asistida por modelo y adjudicación manual de excepciones; no afirma una prueba manual individual ni un puesto numérico. El cambio medido 0.062 s / 232 KB → 0.046 s / 64 KB es descriptivo, no una regla de admisión. Se conserva el marcador Rust mientras faltan datos numéricos. C++ optimizado cumple con tiempo 1/114.

Todos usan la misma recurrencia multinomial exacta por prefijos, multiplican antes de dividir y dejan de actualizar al llegar a seis. Las bases C++/Go/Python/Rust materializan n valores antes de resolver; Java básico ya lee incrementalmente y puede parar pronto. C++/Java/Rust optimizados leen tokens en flujo con estado numérico fijo. Python divide bloques de 4096 bytes y puede preleer un sufijo antes de detener consumo de tokens; retiene O(B) para tokens acotados y B=4096. Go optimizado aún lee todos los bytes y guarda n valores: reduce coste de fmt, no introduce flujo ni otra recurrencia. Con I bytes de entrada, leer cuesta O(I); las bases Python/Rust y Go optimizado retienen además O(I) bytes si el relleno de espacios no está acotado.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [2011_combinatorics.cpp](2011_combinatorics.cpp) | G++ 13.2 x64 | combinatorics | O(n) | AC | 0.031 s | 380 KB | 11292493 |
| [2011_combinatorics.go](2011_combinatorics.go) | Go 1.14 x64 | combinatorics | O(n) | AC | 0.046 s | 1112 KB | 11292495 |
| [2011_combinatorics.java](2011_combinatorics.java) | Java 1.8 | combinatorics | O(n) | AC | 0.125 s | 1668 KB | 11303363 |
| [2011_combinatorics.py](2011_combinatorics.py) | Python 3.12 x64 | combinatorics | O(n) | AC | 0.109 s | 516 KB | 11292497 |
| [2011_combinatorics.rs](2011_combinatorics.rs) | Rust 1.75 x64 | combinatorics | O(n) | AC | 0.062 s | 232 KB | 11292499 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [2011_combinatorics_optimized.cpp](2011_combinatorics_optimized.cpp) | G++ 13.2 x64 | combinatorics | O(n) | AC | 0.015 s | 116 KB | 11303791 |
| [2011_combinatorics_optimized.java](2011_combinatorics_optimized.java) | Java 1.8 | combinatorics | O(n) | AC | 0.109 s | 496 KB | 11324782 |
| [2011_combinatorics_optimized.rs](2011_combinatorics_optimized.rs) \* | Rust 1.75 x64 | combinatorics | O(n) | AC | 0.046 s | 64 KB | 11324869 |
| [2011_combinatorics_optimized.py](2011_combinatorics_optimized.py) | Python 3.12 x64 | combinatorics | O(n) time; O(B) space | AC | 0.078 s | 732 KB | 11327046 |
| [2011_combinatorics_optimized.go](2011_combinatorics_optimized.go) | Go 1.14 x64 | combinatorics | O(n) | AC | 0.031 s | 964 KB | 11328617 |

\* Accepted; la clasificación numérica de esta versión Rust es desconocida, no un fallo medido. La auditoría registra una aprobación cualitativa del algoritmo, que no establece un puesto numérico. Se conserva el marcador existente mientras faltan datos numéricos comparables.

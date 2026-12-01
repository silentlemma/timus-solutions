# 1889. Avisos del aeropuerto

[Timus 1889](https://acm.timus.ru/problem.aspx?space=1&num=1889) · dificultad 308 · bruteforce

Problema original de Denis Dublennykh, de la subregión oriental del NEERC 2011.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Verificación actual del código fuente.** Las tablas actuales vinculan los archivos revisados con envíos Accepted cuyo código está verificado. Las notas anteriores sobre envíos pendientes o filas históricas describen el estado previo al reenvío; sus afirmaciones de espera de Accepted quedan sustituidas por esta verificación. El tiempo y la memoria de cada fila actual proceden de su único envío indicado. Las versiones sencillas separadas se conservan por claridad y no son objetivos de optimización.

## Tarea

Igor oyó n frases de un aviso y conoce el idioma de algunas; las demás
son "unknown". El aviso se leyó en varios idiomas, cada uno como mucho
una vez y con el mismo número de frases en cada uno. ¿En cuántos
idiomas pudo leerse? Hay que listar todas las posibilidades en orden
creciente, o escribir "Igor is wrong." si no hay ninguna.

Tiempo límite: 1 segundo. Memoria: 64 MB. Las frases están en orden cronológico; cada idioma ocupa un bloque consecutivo y todos tienen igual longitud positiva.

## Entrada

Primera línea: entero n (2 ≤ n ≤ 1000). Siguen n líneas, cada una con un nombre de idioma de 4–20 letras latinas minúsculas, o el token reservado "unknown". Al menos una frase tiene idioma conocido.

## Salida

Todos los números de idiomas posibles en orden creciente, o
"Igor is wrong.".

## Evaluación

Las pruebas del repositorio comparan exactamente los tokens de salida; los espacios entre tokens no son significativos.

## Ejemplos

### Ejemplo 1

Entrada:

```
8
unknown
unknown
sami
unknown
unknown
unknown
unknown
unknown
```

Salida:

```
1 2 4 8
```

### Ejemplo 2

Entrada:

```
6
sami
unknown
tamil
unknown
sami
unknown
```

Salida:

```
Igor is wrong.
```

### Ejemplo 3

Entrada:

```
4
tamil
unknown
tamil
tamil
```

Salida:

```
1
```

## Solución

El número k debe dividir n; los bloques consecutivos tienen longitud n/k. Cada bloque admite como máximo un idioma conocido, y un idioma conocido no puede aparecer en dos bloques. Es necesario y suficiente: cada bloque enteramente desconocido recibe un idioma nuevo distinto. Hay más de 1000 nombres de cuatro letras posibles. Se prueban los divisores en orden creciente.

En el primer ejemplo propio solo hay una frase conocida: funcionan todos los divisores de 8, es decir 1, 2, 4, 8. En el segundo, un idioma reaparece tras otro conocido, imposible. En el tercero las repeticiones abarcan el aviso, obligando a un solo bloque. Se conserva exactamente la frase de error con su punto.

Sea I los bytes de entrada y d(n) el número de divisores; los nombres tienen longitud máxima 20. Las bases prueban k de 1 a n y recorren las frases solo para divisores. C++ usa conjunto ordenado: O(I + n d(n) log n). Go/Java/Python/Rust usan hash: tiempo esperado O(I + n d(n)), sin garantía constante en el peor caso de hash. Guardan O(n) frases/conjuntos. Python retiene además texto, tokens y cortes; Rust todo String: espacio total O(I+n). Para C++/Go/Java la cota total conservadora con búferes de entrada/tokens es también O(I+n); datos del algoritmo O(n).

La verificación independiente compara parejas conocidas: nombres iguales si y solo si índices de bloque iguales. Para todos los avisos pequeños sobre dos idiomas conocidos y unknown se enumeran además todas las asignaciones de desconocidos, inspeccionando las rachas máximas de idioma. Cubre nombres de 20 letras, n máximo, repeticiones a través de unknown, colisiones, límites de búfer y ceros decimales iniciales.

## Soluciones optimizadas

Java asigna IDs positivos a nombres conocidos y cero a unknown. El mismo recorrido de divisores/bloques usa un arreglo de generaciones, evitando conjuntos nuevos de cadenas por divisor. IDs y generaciones no superan n: int basta. Entrada de 256 bytes, nombres válidos caben en los 32 bytes iniciales de token. Tiempo esperado O(I + n d(n)), espacio O(n) con nombres/salida acotados. Accepted #11325437: 0.109 s / 708 KB, frente a base intacta #11291124: 0.125 s / 684 KB. Menor tiempo observado y algo más de memoria; una ejecución no prueba aceleración causal estable.

Go ignora unknown al formar grupos consecutivos conocidos y guarda sus índices originales primero/último. Un nombre repetido tras otro conocido hace imposible todo k. Si no, cada grupo debe caber en un bloque y grupos consecutivos distintos ocupar bloques distintos; los índices de bloque no decrecen, así que basta comparación adyacente. Los bloques desconocidos reciben nombres nuevos. Con G grupos, construcción esperada O(I+n), comprobaciones O(n+G d(n)); sondeo lineal puede hacer la construcción O(n²) en el peor caso. Nombres exactos de 20 bytes con relleno cero distinguen colisiones y prefijos. Hay 1000 grupos y 2048 casillas fijas, siempre queda alguna vacía. Índices/IDs caben en uint16. Entrada de 64 bytes; salida inicial de 128 con append. Para cada n ≤ 1000 la lista completa de divisores con salto ocupa como máximo 96 bytes; bastan cuatro dígitos. Compacta #11311147: 0.031 s / 792 KB; antigua base #11291120: 0.031 s / 1236 KB: tiempo mostrado empatado, menos memoria.

Rust con árbol interna nombres prestados en BTreeMap, enumera parejas de divisores hasta sqrt(n), ordena y valida con épocas enteras. Tiempo O(I + n log n + n d(n)); enumeración/ordenación de divisores quedan absorbidas. Retiene toda entrada y O(n) IDs/árbol/marcas/divisores: espacio O(I+n). E/S nativa lee bloques de 4096 bytes y escribe con búfer de 8192; leer por bloques no evita guardar la entrada completa. La entrada no_main vacía salida antes de retornar por runtime C. Accepted #11329230: 0.015 s / 136 KB; base #11325666: 0.046 s / 448 KB, cada par de métricas de su propia ejecución Accepted.

Solo las bases existentes C++ y Python cubren ya el requisito rápido. Java/Rust básicos fallan el criterio de tiempo y quedan como enseñanza junto a sus optimizaciones válidas. Go compacto pasa; el parser básico modificado espera otro Accepted. No se duplican fuentes idénticos por un sufijo optimized.

## Notas por lenguaje

La [política común](../../RATING_CRITERIA.md) rige todas las familias. Con memoria propia estrictamente menor de 1024 KB se compara solo tiempo; en otro caso ambas métricas. Se excluyen tiempos ajenos inferiores a 0.015 s antes del recuento. Grupos exactos de 1–10 usan rival seleccionado y el mayor entre tolerancia temporal del 15% o un tick mostrado; fallback antiguo explícito si procede. No hay exigencia separada de primer puesto ni dispensa por mejora del 30%.

C++ tiene 31 rivales actuales tras excluir 33 registros sub-0.015 s: tiempo 1/32. Java tiene 21, compacta 6/22 pasa top diez y base 11/22 falla. Python tiene 11 de familia actual, tres exactos CPython 3.12: tercero #11167434 a 0.078 s / 924 KB permite 0.093 s; nuestro 0.078 s / 528 KB pasa solo tiempo. Esta comparación escasa exacta sustituye ranking ordinario. Rust tiene un exacto #10836299 a 0.015 s / 404 KB: permite 0.031 s; compacta 0.015 pasa, base 0.046 falla. Ambas consumen menos de 1024 KB: no se compara memoria.

Go tiene un exacto #10234375 a 0.031 s / 1524 KB: límites 0.046 s y, cuando proceda, 1752.60 KB. Compacta pasa solo tiempo; la antigua base pasaba ambas métricas. Go básico ahora lee texto y convierte decimal mediante strconv.Atoi. La fila #11291120, 0.031 s / 1236 KB, es evidencia histórica de los bytes anteriores, no Accepted de esta revisión. Algoritmo sencillo y comentarios conservados; los bytes nuevos esperan su Accepted. Los demás fuentes no cambiaron.

Son instantáneas guardadas, no posiciones recién descargadas: cachés C++/Go/Python/Rust obtenidas el 4 de noviembre de 2026 y Java el 18. Empates comparten puesto, sin corte por ID ni fecha. Bases docentes Java/Rust sin asterisco no afirman cumplir la meta rápida.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1889_bruteforce.cpp](1889_bruteforce.cpp) | G++ 13.2 x64 | bruteforce | O(I + n d(n) log n) time; O(I + n) total space | AC | 0.001 s | 512 KB | 11325660 |
| [1889_bruteforce.go](1889_bruteforce.go) | Go 1.14 x64 | bruteforce | O(I + n d(n)) expected time; O(I + n) total space | AC | 0.015 s | 1228 KB | 11333287 |
| [1889_bruteforce.java](1889_bruteforce.java) | Java 1.8 | bruteforce | O(I + n d(n)) expected time; O(I + n) total space | AC | 0.125 s | 684 KB | 11291124 |
| [1889_bruteforce.py](1889_bruteforce.py) | Python 3.12 x64 | bruteforce | O(I + n d(n)) expected time; O(I + n) total space | AC | 0.078 s | 528 KB | 11325663 |
| [1889_bruteforce.rs](1889_bruteforce.rs) | Rust 1.75 x64 | bruteforce | O(I + n d(n)) expected time; O(I + n) total space | AC | 0.046 s | 448 KB | 11325666 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1889_bruteforce_optimized.go](1889_bruteforce_optimized.go) | Go 1.14 x64 | bruteforce | O(I + n^2 + G d(n)) worst time; O(maxPhrases + tableSize) words | AC | 0.031 s | 792 KB | 11311147 |
| [1889_bruteforce_optimized.java](1889_bruteforce_optimized.java) | Java 1.8 | bruteforce | O(I + n d(n)) expected time; O(n) space | AC | 0.109 s | 708 KB | 11325437 |
| [1889_trees_parsing_optimized.rs](1889_trees_parsing_optimized.rs) | Rust 1.75 x64 | trees, parsing | O(I + n log n + n d(n)) time; O(I + n) total space | AC | 0.015 s | 136 KB | 11329230 |

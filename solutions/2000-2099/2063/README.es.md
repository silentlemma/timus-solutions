# 2063. Colores iguales sin mirar

[Timus 2063](https://acm.timus.ru/problem.aspx?space=1&num=2063) · dificultad 432 · constructive

Problema original de Alexey Danilyuk, del Concurso Regional de Programación por Equipos de los Urales 2015.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Una fila tiene n bolas, negras o blancas, en un orden desconocido. La
consulta `? v u` intercambia las bolas de las posiciones v y u si en v
hay una negra y en u una blanca, y no hace nada en otro caso; el
programa nunca sabe qué pasó. Tras cualquier número de consultas hace
una afirmación `! v u`: dos posiciones que ahora tienen bolas del mismo
color.

Una prueba consta de varias partidas; en la i-ésima n = i + 1. Todas
las pruebas salvo la primera tienen 99 partidas, n = 2, …, 100, y hay
que ganar al menos 80; las pruebas están fijadas de antemano y no se
adaptan al programa. La primera prueba es el ejemplo y solo se comprueba
su formato. Se pueden imprimir como mucho 500 000 líneas por prueba. Los
límites son 1 segundo y 64 MB.

## Entrada

Primero m partidas (99 fuera de la primera prueba), después las filas iniciales. La primera prueba las muestra en claro y las demás las codifican. No se deben descodificar esas disposiciones. Leer sus bytes crudos es opcional y está permitido: estos programas leen y calculan el hash de cada byte sin interpretar las disposiciones.

## Salida

m descripciones de partidas, cada una con líneas `? v u` seguidas de una
línea `! v u`, con 1 ≤ v, u ≤ n y v ≠ u.

## Evaluación

Un comprobador juega cada partida. Con 99 partidas al menos 80
afirmaciones deben ser correctas; en el ejemplo solo se comprueba el
formato.

## Ejemplos

### Ejemplo 1

Entrada:

```
2
10
011
```

Salida:

```
? 1 2
! 1 2
? 3 1
? 2 3
! 1 3
```

## Solución

Ordenar las bolas a ciegas. Una consulta entre vecinas `? i i+1` mueve
una bola blanca a la izquierda de una negra, así que las consultas de la
ordenación de burbuja —para cada extremo de n − 1 a 1, los pares
(1, 2), (2, 3), …, (end, end + 1)— dejan todas las blancas antes que
todas las negras sea cual sea la fila. Son n (n − 1) / 2 consultas por
partida, 166 650 consultas en total para n = 2, …, 100. Con las 99
afirmaciones se imprimen 166 749 líneas, dentro del límite.

Ahora la fila son algunas bolas blancas seguidas de algunas negras. Dos
vecinas (j, j + 1) difieren solo en la única frontera entre colores, y
si la fila es de un solo color no hay frontera. Una afirmación sobre un
par de vecinas elegido uniformemente al azar pierde con probabilidad a
lo sumo 1 / (n − 1) para cualquier fila fija. Con elecciones independientes
y uniformes en las 99 partidas, el número esperado de derrotas es a lo sumo
1/1 + 1/2 + … + 1/99 ≈ 5.2, y perder 20 o más ocurre con probabilidad
de como mucho unos 2.6·10⁻⁹.

Una trampa es afirmar siempre (1, 2): pierde todas las partidas de la
prueba gen9, que pone una sola bola blanca al principio. Afirmar siempre
(n − 1, n) falla de modo similar en gen10. Los programas varían el par
con el generador splitmix64 y usan como semilla el hash FNV-1a de toda la
entrada; las filas codificadas nunca se descifran. Para una entrada fija,
el resultado es determinista. Esta semilla no establece elecciones
independientes y uniformes, así que la cota anterior describe un modelo
aleatorio ideal y no es una garantía para estos programas.

La prueba 01 solo comprueba el formato, pero el comando debe ser
exactamente `?` o `!`; se debe rechazar el comando inválido `?!`.

El ejemplo propio muestra el formato: la primera fila 10 pasa a 01 tras intercambiar y su afirmación (1,2) es falsa. La segunda sigue 011→110→101; las posiciones 1 y 3 son negras y la afirmación no adyacente es verdadera. Esta ilustración de dos partidas solo exige formato.

## Soluciones optimizadas

`2063_constructive_sorting.py`. Python añade Batcher odd-even merge con relleno, junto a ambas versiones de burbuja. Omite comparadores con extremo derecho virtual negro; el prefijo real se ordena exactamente. Conserva hash FNV de todos los bytes y las mismas afirmaciones splitmix64: mismo resultado en cada entrada fija, sin afirmar independencia aleatoria ni victoria determinista por juego. Lee bloques 4096 y vacía bytearray al umbral 4096, sin listas de consultas por tamaño. I bytes y tamaños nᵢ<=100: O(I+Σ nᵢ log² nᵢ) trabajo/O(B+log n_max) auxiliar, B=4096; ancho decimal acotado. Conserva fuentes/recibos de burbuja.

Accepted exacto CPython 3.12 #11326665: 0.14 s / 1008 KB. Comparación guardada 2026-11-20 con compiladores actuales de la familia: tiempo 1/46, memoria 6/46. Por debajo de 1024 KB, admisión estricta solo por tiempo.

- `2063_constructive_sorting.py`: 0.14 s / 1008 KB; base didáctica conservada `2063_constructive.py` (Python 3.12 x64): 0.125 s / 8008 KB; cambio de tiempo +12.0%; cambio de memoria -87.4%.

`2063_constructive_sorting.java`. Java añade la red odd-even merge de Batcher con relleno, junto a las versiones de burbuja legible y compacta. Omite comparadores con extremo derecho virtual negro; el prefijo real se ordena igual. Conserva todos los bytes en la semilla FNV y la misma elección adyacente unsigned splitmix64, por lo que cada entrada fija obtiene el mismo resultado. Sigue la limitación probabilística, sin garantía determinista por juego. Hash en bloques de 1024 bytes, salida en búfer de 16384. Tiempo O(I+Σ nᵢ log² nᵢ), espacio auxiliar O(log n_max) y búferes fijos; índices<=100 de ancho decimal acotado. Conserva archivos y medidas de burbuja.

Accepted de fuente exacto Java 1.8 #11326597: 0.109 s / 604 KB. Comparación guardada de Java actual, 2026-11-20: tiempo 1/25, memoria 1/25. Al usar menos de 1024 KB, la admisión estricta usa solo tiempo.

- `2063_constructive_sorting.java`: 0.109 s / 604 KB; base didáctica conservada `2063_constructive.java`: 0.14 s / 9992 KB; cambio de tiempo -22.1%; cambio de memoria -94.0%.

`2063_constructive_sorting.cpp`. C++ emite la misma red de Batcher mediante un búfer fijo de salida de 16 KiB. Lee bloques de 16 KiB y cada byte original actualiza la misma semilla FNV-1a; solo analiza el número inicial de juegos. Splitmix64, orden de comparadores y afirmaciones adyacentes coinciden para bytes idénticos. Ya no retiene entrada completa ni salida creciente; conserva la estrategia probabilística basada en la entrada sin afirmar independencia aleatoria. Para I bytes y tamaños nᵢ, tiempo O(I+Σ nᵢ log² nᵢ), espacio auxiliar O(log n_max) de recursión y búferes fijos; la salida se transmite. Se conservan las versiones didácticas de burbuja. Los índices son como máximo 100, así que cada comparador imprime un número acotado de cifras decimales.

Accepted del fuente exacto #11326647: 0.015 s / 124 KB. Grupo guardado de compiladores C/C++ actuales, 2026-11-20: tiempo 1/56, memoria 1/56.

`2063_constructive_optimized.java`. Conserva la estrategia probabilística y su semilla determinista derivada de entrada. Recorre los I bytes con el mismo FNV-1a, leyendo solo la cuenta inicial; no decodifica disposiciones. Splitmix64 y la red completa de comparación-intercambio no cambian: mismos bytes producen las mismas afirmaciones adyacentes. Tras ordenar hay como máximo una frontera desigual, pero una afirmación puede fallar: no garantiza cada partida. El juez de99 partidas exige80 aciertos. Para tamaños2..100 emite166650 consultas y99 afirmaciones, menos de500000 líneas. Tiempo O(I+Σ nᵢ²), espacio O(1) de búferes fijos, sin copias completas ni constructor creciente.

Frente a `2063_constructive.java`: tiempo 0.14 s → 0.156 s; memoria 9 992 KB → 580 KB.

`2063_constructive_optimized.py`. Conserva red de burbuja, hash FNV-1a idéntico de todos los bytes crudos y elección splitmix64 por juego. Hashea bloques de 4096 bytes, analiza solo cantidad de juegos y no decodifica disposiciones. Guarda consultas adyacentes de un juego y emite por buffer acotado, sin lista de todas las líneas. Para m juegos, O(m³ log(m+2)) trabajo de salida, O(I) hash, O(B+m log(m+2)) espacio. Secuencia y victorias para entrada fija no cambian; mantiene limitaciones de semilla determinista, sin afirmar independencia aleatoria.

Frente a `2063_constructive.py`: tiempo 0.125 s → 0.187 s; memoria 8008 KB → 2 776 KB.

C++, Go y Rust sustituyen burbuja por la [red odd-even merge de Batcher](https://doi.org/10.1145/1468075.1468121). Se completa a la siguiente potencia de dos con bolas negras virtuales y se omiten comparaciones cuyo extremo derecho sea virtual. Cada comparador va del índice menor al mayor: ningún valor real cambia el relleno negro de su derecha. La parte real queda ordenada como en la red completa. Se fusionan recursivamente subsecuencias pares e impares y luego se comparan pares intermedios adyacentes: O(n log² n) comandos por juego. Se mantienen la semilla FNV de todos los bytes originales y una elección splitmix64 por juego. El orden final y la pareja declarada coinciden con la base, conservando el resultado de cada entrada fija; el hash no implica aleatoriedad independiente. Go calcula el hash por bloques y formatea comandos en un búfer fijo sin asignar cadenas por comando; C++ transmite la misma red como se describe arriba; Rust conserva el texto reducido. Se conservan las burbujas; Java y Python tienen las variantes compactas separadas descritas aquí.

El envío aceptado en Rust 1.75 x64 tarda 0.046 s frente a 0.031 s de la base y usa 1 124 KB frente a 3208 KB.

Las bases Java y Python quedan para aprendizaje. Las variantes nuevas separadas tienen sus propias filas Accepted; no se crean copias idénticas.

## Notas por lenguaje

La comparación del 18 de noviembre de 2026 es una instantánea histórica sin corte por ID/fecha. La admisión y los marcadores actuales siguen los [criterios comunes](../../RATING_CRITERIA.md): diez primeros O 15% superior para todas las familias; ambas métricas con memoria>=1024 KB y solo tiempo por debajo. Con 1–10 rivales del compilador exacto se reemplazan los puestos por la referencia min(3,count), con 15% de margen y al menos un tick mostrado para tiempo; se toma el mayor límite, no su suma. Se excluyen resultados AJENOS inferiores a 0.015 s antes de formar grupos; solo NUESTRO tiempo se limita inferiormente a 0.015 s. Se prefieren compiladores actuales; si no hay rivales, se registra el recurso a versiones históricas del mismo lenguaje. Ni exigir primer puesto a otras familias ni mejorar 30% constituye ya admisión. Se conservan bases didácticas y sus propias parejas Accepted.

`2063_constructive_optimized.java`: puesto de tiempo 13/25 y de memoria 1/25 en esta muestra comparable.

`2063_constructive_optimized.py`: puesto de tiempo 3/46 y de memoria 22/46 en esta muestra comparable.

I son todos los bytes de entrada, n_i los tamaños de las m partidas, Q_b=Σ n_i² y Q_s=Σ n_i log² n_i. Con n_i<=100, los índices tienen como máximo tres cifras y cada comando ocupa texto acotado. Todas las bases toman O(I+Q_b) tiempo total, no solo O(n²) consultas por partida. C++, Java, Python y Rust básicos retienen entrada y salida completas: O(I+Q_b) espacio auxiliar; Python guarda además cadenas de consultas y referencias en la lista de salida. Go básico retiene entrada/tokenización, pero transmite salida por búfer fijo: O(I) espacio. Rust sorting retiene entrada y todos los comandos: O(I+Q_s) tiempo y espacio, incluida recursión. Go sorting transmite entrada y salida: O(I+Q_s) tiempo y O(log n_max) recursión más búferes fijos. Las cotas de C++/Java/Python transmitidos ya incluyen hash y salida. En Java compacto de burbuja I es longitud de entrada; en Python compacto B es el bloque fijo de 4096 bytes y sus cotas con log(m+2) permiten texto decimal de ancho variable.

La cobertura actual guardada usa sorting para C++/Java/Python; Java sorting 604 KB y Python sorting 1008 KB cumplen solo por tiempo. Java compacto de burbuja 580 KB ocupa 13/25 en tiempo y falla; PyPy compacto 2776 KB ocupa 3/46 en tiempo pero 22/46 en memoria y falla. Go no tiene rivales actuales y recurre a un envío Go 1.3: se aplica ranking ordinario de tiempo; ambos archivos usan menos de 1024 KB y cumplen. Rust carece de rivales aun tras recurrir a versiones antiguas; su base sin cambios tiene aprobación cualitativa vinculada al código frente a C++ sorting, sin puesto numérico. Se quitan marcadores de Java/Python sencillos, conservados solo para enseñanza. Se mantienen el marcador desconocido de Rust sorting y los dos fallos conocidos de Java/Python compactos.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2063_constructive.cpp](2063_constructive.cpp) | G++ 13.2 x64 | constructive | O(I+Q_b) time; O(I+Q_b) space | AC | 0.046 s | 3084 KB | 11325591 |
| [2063_constructive.go](2063_constructive.go) | Go 1.14 x64 | constructive | O(I+Q_b) time; O(I) space | AC | 0.046 s | 980 KB | 11294278 |
| [2063_constructive.java](2063_constructive.java) | Java 1.8 | constructive | O(I+Q_b) time; O(I+Q_b) space | AC | 0.14 s | 9992 KB | 11325570 |
| [2063_constructive.py](2063_constructive.py) | Python 3.12 x64 | constructive | O(I+Q_b) time; O(I+Q_b) space | AC | 0.125 s | 8008 KB | 11294295 |
| [2063_constructive.rs](2063_constructive.rs) | Rust 1.75 x64 | constructive | O(I+Q_b) time; O(I+Q_b) space | AC | 0.031 s | 3208 KB | 11325615 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2063_constructive_sorting.cpp](2063_constructive_sorting.cpp) | G++ 13.2 x64 | constructive, sorting | O(I+Σ nᵢ log² nᵢ) time; O(log n_max) space | AC | 0.015 s | 124 KB | 11326647 |
| [2063_constructive_sorting.rs](2063_constructive_sorting.rs) \* | Rust 1.75 x64 | constructive, sorting | O(I+Q_s) time; O(I+Q_s) space | AC | 0.046 s | 1124 KB | 11315037 |
| [2063_constructive_sorting.go](2063_constructive_sorting.go) | Go 1.14 x64 | constructive, sorting | O(I+Q_s) time; O(log n_max) space | AC | 0.031 s | 300 KB | 11315319 |
| [2063_constructive_sorting.java](2063_constructive_sorting.java) | Java 1.8 | constructive, sorting | O(I+Σ nᵢ log² nᵢ) time; O(log n_max) space | AC | 0.109 s | 604 KB | 11326597 |
| [2063_constructive_optimized.java](2063_constructive_optimized.java) \* | Java 1.8 | constructive | O(I+Q_b) time; O(1) space | AC | 0.156 s | 580 KB | 11325124 |
| [2063_constructive_sorting.py](2063_constructive_sorting.py) | Python 3.12 x64 | constructive, sorting | O(I+Σ nᵢ log² nᵢ) time; O(B+log n_max) space | AC | 0.14 s | 1008 KB | 11326665 |
| [2063_constructive_optimized.py](2063_constructive_optimized.py) \* | PyPy 3.10 x64 | constructive | O(I+m³ log(m+2)) time; O(B+m log(m+2)) space | AC | 0.187 s | 2776 KB | 11325494 |

\* Accepted. Java/Python compactos no cumplen el umbral numérico aplicable. Rust sorting tiene puesto numérico desconocido: no hay rivales ni tras recurrir a otras versiones; eso solo no añade ni elimina su marcador. Rust sencillo sin cambios cubre el lenguaje mediante revisión cualitativa explícita frente a C++ sorting, sin asignar puesto numérico. Las bases didácticas no son objetivos de optimización.

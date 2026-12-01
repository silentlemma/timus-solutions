# 1878. El cubo de Rubinchik

[Timus 1878](https://acm.timus.ru/problem.aspx?space=1&num=1878) · dificultad 219 · implementation

Problema original de Denis Mukhametianov, del Concurso Regional por Equipos de Programación de los Urales 2011.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Verificación actual del código fuente.** Las tablas actuales vinculan los archivos revisados con envíos Accepted cuyo código está verificado. Las notas anteriores sobre envíos pendientes o filas históricas describen el estado previo al reenvío; sus afirmaciones de espera de Accepted quedan sustituidas por esta verificación. El tiempo y la memoria de cada fila actual proceden de su único envío indicado. Las versiones sencillas separadas se conservan por claridad y no son objetivos de optimización.

## Tarea

Un rompecabezas consta de cuatro capas transparentes de 4 × 4 en un
eje común. Cada capa tiene cuatro cuadritos de color, uno de cada uno
de cuatro colores, colocados de modo que un cuarto de vuelta de la capa
lleva cada uno al cuadrante siguiente. Los cuatro cuadritos de cada capa
forman una órbita de ese giro. Todas las capas comparten el mismo orden
cíclico de colores en sentido horario, salvo rotación, como en el
[diagrama original de las capas](https://acm.timus.ru/image/get.aspx/a394d0eb-f9d5-4bc2-846a-74ef972e9e4b).
Vistas desde arriba, las capas
llenan la cuadrícula 4 × 4. Está resuelto cuando cada cuadrante de
2 × 2 es de un solo color. Un movimiento gira una capa 90° en cualquier
sentido. Dada la vista desde arriba, hay que hallar el menor número de
movimientos que lo resuelve.

Límite de tiempo: 0,5 segundos. Límite de memoria: 64 MB.

## Entrada

Cuatro líneas con cuatro enteros 1..4 cada una: vista superior del puzzle físico. Distintos números representan distintos colores sin asociar un número con un color nombrado. Las órbitas y el orden cíclico compartido provienen del dibujo de capas; arrays arbitrarios de 16 etiquetas no son estados válidos adicionales.

## Salida

El menor número de movimientos.

## Evaluación

El manifiesto usa tokens: se exige el mismo único token entero que el esperado. Puede variar el espacio, pero no equivalen tokens extra ni distinta escritura como cero inicial. Una BFS independiente desde todos los estados resueltos gira las órbitas físicas de cuatro celdas 90° en ambos sentidos y proporciona distancias exactas de los 1536 tableros, usadas para validar respuestas fijas y generadas.

## Ejemplos

### Ejemplo 1

Entrada:

```
1 1 1 2
3 4 3 2
3 2 1 2
3 4 4 4
```

Salida:

```
3
```

## Solución

Todas las capas comparten el mismo orden cíclico de colores, por lo que
alinear sus cuadritos de color 1 también alinea los demás colores.
Cada capa tiene exactamente un cuadrito de color 1, y su cuadrante
indica la orientación de la capa. Se numeran los cuadrantes en el orden
en que un cuarto de vuelta lleva un cuadrito por ellos (arriba a la
izquierda, arriba a la derecha, abajo a la derecha, abajo a la
izquierda). Está resuelto cuando los cuatro cuadritos de color 1 están
en el mismo cuadrante t. Una capa cuyo cuadrito está en el cuadrante p
necesita min(d, 4 − d) movimientos, con d = (p − t) mod 4. Se prueban
los cuatro t y se toma el más barato. `O(1)`.

Nuestro ejemplo tiene conteos de color 1 por cuadrantes por filas a,b,c,d=(2,1,0,1). Tanto destino superior izquierdo como derecho cuesta 3 movimientos, los dos inferiores 5. El mínimo es 3, con empate entre dos orientaciones resueltas.

Trampas:

- alinear solo el color 1 depende del orden cíclico común de los colores
  (como en la prueba 01); tener cada color una vez por capa no basta;
- en el estado resuelto el color 1 puede estar en cualquier cuadrante:
  el cubo puede quedar girado entero;
- una capa a media vuelta cuesta dos movimientos gire hacia donde gire;
- los cuadrantes deben numerarse en círculo, no por filas, para que las
  distancias salgan bien.

La solución en Python coincide con una búsqueda en anchura independiente
mediante giros de las capas físicas en los 1536 estados resolubles,
incluidas todas las correspondencias entre números y colores.

## Soluciones optimizadas

`1878_math_optimized.java`. Cuadrícula fija 4×4: conserva cuatro conteos y 4−max(|a−d|,|b−c|). O(1) tiempo/espacio. Consume todos los campos numéricos usados antes de emitir. Reutiliza un arreglo de 256 bytes primero para entrada y luego salida, reservando doce bytes por int con signo y revirtiendo solo los dígitos nuevos. Elimina arreglos separados sin sobrescribir datos aún necesarios. Análisis/salida lineales en bytes consumidos, búfer fijo.

Accepted exacto Java 1.8 11327768 sigue 0.093 s/368 KB. Tiempo 4/31 guardado pasa top 10 bajo 1024 KB; memoria 2/31 es descriptiva. No hay meta separada de primera posición en ambas. El math previo 11308562 conserva su par 0.109 s/440 KB y tiempo 12/31, que falla la meta y explica ese asterisco. Métricas pertenecen a sus fuentes; no se afirma nuevo envío.

- `1878_math_optimized.java`: 0.093 s / 368 KB; base didáctica conservada `1878_implementation.java` (Java 1.8): 0.14 s / 1668 KB.

`1878_implementation_optimized.go`. Mantiene barrido de costes hacia cuatro cuadrantes. Lee dieciséis celdas directamente a cuatro contadores y calcula índices horarios aritméticamente, sin guardar celdas. Mismas distancias circulares y empates. Tiempo y espacio constantes para 4×4. Buffers acotados de entrada de 256 bytes y salida de 64 usan syscall.Read/Write de Go 1.14, reintentan EINTR/escrituras parciales y tratan EOF de cero bytes. Elimina inicialización fmt/bufio/os.File. Pruebas Linux y compilación cruzada Windows validan funcionamiento y construcción; las métricas pareadas siguientes vienen de nuestro Accepted exacto en juez Windows. Se conserva fuente didáctica legible.

Frente a `1878_implementation.go`: tiempo 0.031 s → 0.015 s; memoria 1084 KB → 292 KB.

`1878_implementation_optimized.rs`. Mantiene cuatro posibles cuadrantes destino y sus costes. Lee dieciséis celdas a cuatro contadores `u8` del color numérico 1, cada uno hasta cuatro, derivando cuadrante horario aritméticamente sin guardar celdas ni tabla. Salida entera directa. Tiempo y espacio constantes para puzzle 4×4; mantiene distancia circular mínima y empates.

Frente a `1878_implementation.rs`: tiempo 0.046 s → 0.031 s; memoria 208 KB → 60 KB.

Sean a,b,c,d los conteos del color numérico 1 en superior izquierdo,derecho,inferior izquierdo,derecho; suman 4. Los cuatro costes son 4−a+d,4−b+c,4+b−c,4+a−d. Su mínimo es 4−max(|a−d|,|b−c|), entre 0 y 4. Así se prueba el atajo y los empates sin barrer objetivos. Orden horario(a,b,d,c), no el de filas. El ciclo compartido del dibujo físico es esencial; color 1 no tiene por qué ser blanco.

Los cinco implementation son bases didácticas preferidas que prueban cuatro objetivos; Java/Python math usan la identidad probada. Aritmética de 16 celdas y cuatro conteos O(1); con I bytes el análisis es O(I), como las tablas. Python/Rust básicos retienen toda la entrada más listas acotadas de celdas/índices, O(I). Python math conserva solo conteos y fila actual, O(B) para línea mayor B. Los algoritmos básicos C++/Go/Java solo usan arrays fijos, pero contando búferes léxicos de biblioteca una cota conservadora es O(I) espacio de análisis. Los compactos Go/Rust/Java mantienen estado y búferes fijos, O(1) auxiliar incluso con escrituras enteras o espacios más largos. Java math usa 4096 bytes frente a 256 compartidos del compacto, reutilizados tras consumir los 16 valores. Go 256 entrada/64 salida; Rust C-stdio cuatro conteos `u8` y dígitos acotados. Con espacios simples la entrada es fija, pero el análisis de blancos se cuenta explícitamente.

- `1878_math.java`: 0.109 s / 440 KB; base `1878_implementation.java`: 0.140 s / 1668 KB; cambio respecto a la base: tiempo -22.1%, memoria -73.6%.
- Accepted histórico 11309395, bytes previos de `1878_math.py`: 0.125 s / 288 KB; base `1878_implementation.py`: 0.093 s / 432 KB; cambio respecto a la base: tiempo +34.4%, memoria -33.3%.

## Notas por lenguaje

Una [política común](../../RATING_CRITERIA.md): top 10 O top 15% en todas las familias; solo tiempo estrictamente bajo 1024 KB. Con 1–10 exactos se elige referencia primera/segunda/tercera indicada,15% y mínimo un tick mostrado. Se excluyen tiempos ajenos sub 0.015 s antes de elegir cohorte, declarando fallback antiguo. Primer lugar no-C++ y mejora 30% eran históricos, no metas separadas vigentes de admisión/marcadores.

Caché C++45 actuales: tiempo 1/46 a 108 KB pasa. Go sin actual pero con unGo 1.3: fallback ordinario base 0.031 s/1084 KB y compacto 0.015 s/292 KB ambos tiempo 1/2 memoria 1/2 pasan (compacto solo tiempo). Java 30 actuales: base 26/31 tiempo 25/31 memoria a 1668 KB falla y queda didáctica; math previo 12/31 a 440 KB falla y sigue marcado; math compacto 4/31 a 368 KB pasa tiempo solo.

CPython cinco exactos, tercero 11029410 a 0.093 s/860 KB da 0.109 s; base 0.093 s/432 KB pasa tiempo. PyPy siete exactos, tercero 10603381 a 0.109 s/968 KB da 0.12535 s, el Accepted histórico 11309395 a 0.125 s/288 KB pasaba. La revisión actual Python math convierte tokens enteros antes de contar color 1, por lo que 01 sigue siendo ese color. Espera un nuevo Accepted de sus bytes exactos; la tabla conserva el par histórico del fuente previo. PyPy es menor pero más lento que base CPython emparejada, sin reclamar mejora asintótica nueva.

Rust sin actuales pero tres antiguosRust 1.25/1.45 x64/1.58 x64: fallback ordinario base tiempo 4/4 a 208 KB y compacto 3/4 a 60 KB pasan top 10 solo tiempo. Es puesto numérico conocido, no aprobación cualitativa sin rivales ni excepción por memoria. Se conservan bases, alternativas distintas, Accepted IDs, pares y marcas; caché no se presenta como recién descargado corte calendario del 18 noviembre.

## Soluciones

La tabla sencilla incluye las fuentes didácticas preferidas y las alternativas Accepted conservadas. Las notas identifican la base preferida de cada familia.

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1878_implementation.cpp](1878_implementation.cpp) | G++ 13.2 x64 | implementation | O(I), fixed 16-cell work | AC | 0.015 s | 108 KB | 11309211 |
| [1878_implementation.go](1878_implementation.go) | Go 1.14 x64 | implementation | O(I), fixed 16-cell work | AC | 0.031 s | 1084 KB | 11291010 |
| [1878_implementation.java](1878_implementation.java) | Java 1.8 | implementation | O(I), fixed 16-cell work | AC | 0.140 s | 1668 KB | 11291012 |
| [1878_implementation.py](1878_implementation.py) | Python 3.12 x64 | implementation | O(I), fixed 16-cell work | AC | 0.093 s | 432 KB | 11309212 |
| [1878_implementation.rs](1878_implementation.rs) | Rust 1.75 x64 | implementation | O(I), fixed 16-cell work | AC | 0.046 s | 208 KB | 11309213 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1878_math.java](1878_math.java) \* | Java 1.8 | math | O(I), fixed 16-cell work | AC | 0.109 s | 440 KB | 11308562 |
| [1878_math_optimized.java](1878_math_optimized.java) | Java 1.8 | math | O(I), fixed 16-cell work | AC | 0.093 s | 368 KB | 11327768 |
| [1878_math.py](1878_math.py) | PyPy 3.10 x64 | math | O(I), fixed 16-cell work | AC | 0.125 s | 292 KB | 11333970 |
| [1878_implementation_optimized.rs](1878_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(I), fixed 16-cell work | AC | 0.031 s | 60 KB | 11325617 |
| [1878_implementation_optimized.go](1878_implementation_optimized.go) | Go 1.14 x64 | implementation | O(I), fixed 16-cell work | AC | 0.015 s | 292 KB | 11325658 |

\* Java math anterior es Accepted pero tiempo 12/31 falla la meta; el math Java compacto distinto a 4/31 ya cubre la familia.

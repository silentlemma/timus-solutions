# 1923. Dos regiones que se expanden por colores alternadamente

[Timus 1923](https://acm.timus.ru/problem.aspx?space=1&num=1923) · difficulty 545 · bfs

Problema original de folclore, preparado por Dmitry Karpenko; concurso regional por equipos de programación de los Urales de 2012.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Verificación actual del código fuente.** Las tablas actuales vinculan los archivos revisados con envíos Accepted cuyo código está verificado. Las notas anteriores sobre envíos pendientes o filas históricas describen el estado previo al reenvío; sus afirmaciones de espera de Accepted quedan sustituidas por esta verificación. El tiempo y la memoria de cada fila actual proceden de su único envío indicado. Las versiones sencillas separadas se conservan por claridad y no son objetivos de optimización.

## Tarea

Una cuadrícula n×m tiene colores 0..9. Celdas del mismo color conectadas
por lados forman un país. El primer bando posee inicialmente el país
completo de la esquina inferior izquierda; el segundo, el de la superior
derecha. Sus colores iniciales difieren. Alternan turnos, empezando el
primero. En un turno cambian al color indicado, conservan el territorio
y anexan países vecinos de ese color. Nunca eligen su color actual ni
el actual del rival. Dada una secuencia legal, calcular ambas áreas finales.
Cada celda tiene área uno. Límites: 1 segundo, 64 MB.

## Entrada

n,m con 2≤n,m≤50 y luego n cadenas de m dígitos. Después l, 2≤l≤100,
seguido de exactamente l colores 0..9 en orden cronológico.
Los números pueden separarse por cualquier espacio en blanco.

## Salida

Área del primer bando en la primera línea y del segundo en la segunda,
en orden de los países iniciales inferior izquierdo y superior derecho.

## Evaluación

Comparación exacta de los dos tokens enteros, en ese orden.

## Ejemplos

```
3 4
2293
2093
1190
5
2 9 3 0 1
```

```
5
7
```

## Solución

Guardamos un propietario por celda: neutral, primer bando o segundo.
Cada bando conserva una lista de sus celdas. Precalculamos los cuatro
vecinos válidos por lado. El color original de una celda neutral no cambia;
una vez ocupada, su color original deja de determinar la propiedad.

Marcamos ambos puntos iniciales y expandimos cada uno por celdas
neutrales de su color inicial. Así se posee el país completo desde
el principio, no solo una esquina.

Al elegir c, recorremos todas las celdas del territorio activo como cola.
Si un vecino es neutral y tiene color original c, marcamos su propietario
antes de añadirlo a la misma cola. Procesamos los nuevos elementos en
ese mismo turno para anexar países completos, no solo sus fronteras.
Todos los elementos anteriores permanecen pese a cambios posteriores.

No hace falta repintar los dígitos almacenados ni guardar las alianzas
actuales: las elecciones ya son legales. Los colores neutrales siguen
originales y la propiedad se decide exclusivamente con el arreglo.
Una celda rival siempre queda bloqueada, cualquiera que fuera su dígito inicial.

El invariante afirma que cada lista es exactamente el territorio conexo
de su bando. Se cumple tras las expansiones iniciales. Una celda añadida
es neutral, tiene el color elegido y toca territorio previo o recién añadido,
por lo que su país debe anexarse. Recíprocamente, la cola agota caminos
dentro de cada país vecino de ese color, sin omitir anexiones. Marcar antes
de añadir evita duplicados; comprobar propietario protege al rival.
No se elimina territorio anterior, conservando el invariante. Las longitudes
finales de las listas son las áreas pedidas.

Cada expansión recorre como máximo nm celdas y cuatro vecinos por celda.
Tiempo O((l+1)nm). Propietarios, vecinos y listas usan O(nm) espacio;
incluida la secuencia de turnos almacenada, el total es O(nm+l).

Usar las esquinas inferior izquierda y superior derecha. Capturar países
iniciales completos, conservar territorio anterior y procesar celdas nuevas
en el mismo turno. El contacto diagonal no cuenta y los vecinos horizontales
no deben saltar entre filas. El color original no puede anular propietario.
No añadir un turno ficticio si l es impar. Las secuencias de prueba deben
excluir ambos colores actuales.

## Soluciones optimizadas

Las nuevas versiones C++, Go y Rust mantienen una cola de frontera por bando y color original. Al conquistar una celda, ofrecen sus vecinos neutrales a las colas de sus colores. Cada movimiento consume solo el color elegido, incluidas las entradas añadidas durante esa expansión. Los cursores persistentes procesan cada entrada una vez; comprobar el dueño descarta duplicados y celdas del rival. Cada celda ofrece como máximo cuatro vecinos: tiempo total O(n·m+l) y espacio O(n·m), sin recorrer todo el territorio en cada turno. Se expanden ambos países iniciales completos antes de los movimientos. Los identificadores caben en 16 bits para hasta 2500 celdas; colores y dueños, en bytes. Go usa manejadores estándar y Rust E/S acotada del C runtime con entrada C. Se conservan todas las bases; Java y Python también reutilizan sus bases ya admitidas para el conjunto rápido.

Los mismos archivos legibles Java/Python cubren también el conjunto rápido, sin copias. Los motivos difieren: Java usa solo tiempo por sus 656 KB estrictamente bajo 1024 KB; Python compara ambas métricas con la referencia del intérprete exacto. Véanse los grupos guardados abajo. Un asterisco también puede indicar clasificación numérica DESCONOCIDA; aprobación cualitativa es otra evaluación, no fallo ni puesto inventado.

### Nuevas versiones aceptadas

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

`1923_dfs_optimized.rs` sustituye vectores por pilas enlazadas fijas y AÑADE marcas de oferta por bando. BFS vectorial no tiene marcas: admite entradas repetidas y descarta por propietario. El bit 1<<side permite ofrecer cada celda neutral una vez a cada lado; next[side][cell] enlaza su pila. Al extraer se conquista si sigue neutral; la marca permanente no pierde una celda pendiente. Nuevas entradas del color actual se procesan en la misma expansión. Se conservan cierre y áreas; las marcas de deduplicación son nuevas.

Accepted #11328990 (Rust 1.75 x 64): **0.015 s / 80 KB**. Comparación archivada: `1923_bfs_optimized.rs` (Rust 1.75 x 64) — 0.046 s / 80 KB (#11314872).

## Notas por lenguaje

Todas las bases recorren el territorio creciente en cada turno, con hasta cuatro vecinos precalculados por celda. Java usa arrays de territorio con capacidad fija, las demás listas/vectores; Python visita añadidos en la misma iteración. No hay recursión. Con L bytes de entrada, tiempo O(L+(l+1)nm). C++ guarda O(nm+l); Go revisado/Java además el token máximo B. Python/Rust retienen toda entrada: O(L+nm+l). Rápidas C++/Go/Rust procesan turnos al leerlos: O(L+nm+l) tiempo y O(nm) estado bajo límite fijo 50 x 50, sin guardar l turnos. Arrays máximos reservan 2500 celdas incluso en mapas pequeños.

Fronteras vectoriales admiten duplicados; cada celda conquistada ofrece hasta cuatro vecinos, a lo sumo 4 nm entradas ENTRE AMBOS bandos. Cursor persistente consume cada una una vez: trabajo amortizado lineal sin marcas. Rust enlazado limita a 2 nm ofertas con dos bits de offered[cell]. IDs 0..2499 caben en u16/i16 y -1 sirve de fin de lista. Colores/dueños/bits caben en bytes. Áreas 1..2500, suma≤nm. Salida Go/Rust 64 bytes y dígitos temporales 20 bastan para dos líneas≤10 bytes. Entrada Go/Rust vector 256 bytes, Rust enlazado 4096. Rust C-entry completa escrituras parciales; Go syscall también trata EINTR.

Go sencillo ahora lee cadenas numéricas y strconv.Atoi decimal. fmt.Fscan entero infería octal con cero inicial: color legal 0009 daba 9/3 en lugar de 5/7. Solo cambia I/O numérica, conservando algoritmo legible. #11291514 y métricas son Accepted HISTÓRICO; bytes nuevos requieren nuevo Accepted. Otros ocho fuentes, todos los pares compilador/ID/tiempo/memoria y asteriscos intactos.

[Criterio común](../../RATING_CRITERIA.md): top diez/top 15%;1..10 rivales exactos sustituyen puestos por referencia y paso del juez. Memoria propia estrictamente bajo 1024 KB solo tiempo; excluir ajenos bajo 0.015 s. Sin primer puesto ni exención 30%. C++ 30 actuales tras 48 exclusiones, ambos tiempos 1/31 pasan solo tiempo. Java 12 actuales,4/13 pasa SOLOtop 10 (corte 15%=2),656 KB no se compara. Python SIETE exactosCPython 3.12 entre 10 actuales (tresPyPy): TERCERO #11125078,0.125 s/1464 KB, límites 0.14375 s/1683.60 KB. Propia 0.078 s/1308 KB pasa AMBAS. Puestos descriptivos 1/11 y 4/11 no sustituyen referencia exacta. Rust ÚNICO exacto 1.75#10564916,0.031 s/464 KB, límite 0.046 s: vector 0.046/80 y enlazado 0.015/80 pasan solo tiempo; didáctico 0.062/396 falla tiempo pero queda. Go CERO rivales de todas versiones, numéricamente desconocido; fuente rápida intacta tiene aprobación cualitativa aparte. No inventamos rango ni fallo.

Ejemplo propio 3 x 4: países iniciales{(3,1),(3,2)} y{(1,4),(2,4)}; turnos legales 2,9,3,0,1 producen áreas 5 y 7. Último turno no roba celdas rivales por su color original. Oráculo independiente contrae países por union-find y cierra aristas del grafo; otro modelo literal repinta todo el imperio antes de hallar componente de color. No son colas persistentes de frontera. Comprobación compara texto de tokens: espacios flexibles, tokens extra y otras grafías numéricas no coinciden.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1923_bfs.cpp](1923_bfs.cpp) | G++ 13.2 x64 | bfs | O(L+(l+1)nm) time; O(nm+l) space | AC | 0.015 s | 544 KB | 11291513 |
| [1923_bfs.go](1923_bfs.go) | Go 1.14 x64 | bfs | O(L+(l+1)nm) time; O(nm+l+B) space | AC | 0.015 s | 1396 KB | 11333404 |
| [1923_bfs.java](1923_bfs.java) | Java 1.8 | bfs | O(L+(l+1)nm) time; O(nm+l+B) space | AC | 0.109 s | 656 KB | 11328322 |
| [1923_bfs.py](1923_bfs.py) | Python 3.12 x64 | bfs | O(L+(l+1)nm) time; O(L+nm+l) space | AC | 0.078 s | 1308 KB | 11291518 |
| [1923_bfs.rs](1923_bfs.rs) | Rust 1.75 x64 | bfs | O(L+(l+1)nm) time; O(L+nm+l) space | AC | 0.062 s | 396 KB | 11291522 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1923_bfs_optimized.cpp](1923_bfs_optimized.cpp) | G++ 13.2 x64 | bfs | O(L+nm+l) time; O(nm) space | AC | 0.015 s | 200 KB | 11314868 |
| [1923_bfs_optimized.go](1923_bfs_optimized.go) \* | Go 1.14 x64 | bfs | O(L+nm+l) time; O(nm) space | AC | 0.015 s | 384 KB | 11314870 |
| [1923_bfs_optimized.rs](1923_bfs_optimized.rs) | Rust 1.75 x64 | bfs | O(L+nm+l) time; O(nm) space | AC | 0.046 s | 80 KB | 11314872 |
| [1923_dfs_optimized.rs](1923_dfs_optimized.rs) | Rust 1.75 x64 | dfs | O(L+nm+l) time; O(nm) space | AC | 0.015 s | 80 KB | 11328990 |

\* Accepted; la clasificación Go completa guardada no tiene envíos ajenos, tampoco de compiladores antiguos. El objetivo numérico es DESCONOCIDO, no un fallo confirmado. Una revisión cualitativa ligada a fuentes aprueba el algoritmo de frontera frente al C++ Accepted, sin asignar puesto numérico.

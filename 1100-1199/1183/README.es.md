# 1183. La secuencia de paréntesis correcta más corta que contiene una dada

[Timus 1183](https://acm.timus.ru/problem.aspx?space=1&num=1183) · dificultad 197 · dp

Problema original de Andrew Stankevich, del concurso regional ACM ICPC del noreste de Europa 2001–2002.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Verificación actual del código fuente.** Las tablas actuales vinculan los archivos revisados con envíos Accepted cuyo código está verificado. Las notas anteriores sobre envíos pendientes o filas históricas describen el estado previo al reenvío; sus afirmaciones de espera de Accepted quedan sustituidas por esta verificación. El tiempo y la memoria de cada fila actual proceden de su único envío indicado. Las versiones sencillas separadas se conservan por claridad y no son objetivos de optimización.

## Tarea

Dados hasta 100 caracteres de `(`, `)`, `[`, `]`, hay que imprimir una
secuencia correcta de paréntesis lo más corta posible que los contenga
como subsecuencia.

Una secuencia regular es vacía, concatenación de secuencias regulares,
o una regular rodeada de () o [] del mismo tipo. Cada apertura
se cierra con su tipo y anidamiento correcto. Una subsecuencia
se obtiene borrando caracteres sin reordenar los retenidos; aquí
solo se insertan caracteres.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

Los paréntesis en una línea, que puede estar vacía.

## Salida

Una secuencia correcta más corta que los contenga.

## Evaluación

Verificar equilibrio por tipos, entrada como subsecuencia y longitud mínima añadida. El nuevo Java pasó 507 main con cargador nuevo; oráculo independiente de pares no cruzados, incluidas cadena vacía y longitud 100.

## Ejemplos

### Ejemplo 1

Entrada:

```
][(][
```

Salida:

```
[][()][]
```

## Solución

Sea `d[i][j]` el mínimo de inserciones para regularizar `s[i..j)`.
El intervalo vacío cuesta cero; un símbolo, uno. Para intervalos mayores,
prueba envolver `d[i+1][j−1]` si los extremos forman una pareja de apertura
y cierre, y todas las divisiones `d[i][k]+d[k][j]`, `i<k<j`.

Las parejas de una secuencia regular no se cruzan. Un óptimo no necesita
dos símbolos insertados emparejados entre sí: quitarlos mantiene regularidad
y la subsecuencia original. Si el primer símbolo original no tiene pareja
original, complétalo como singleton y divide. Si la tiene, es el último
original (envolver) o uno anterior (dividir tras él). El no cruce hace
independientes las partes. Inducción por longitud prueba la recurrencia;
guardar la elección reconstruye una supersecuencia óptima sin perder letras.
Tiempo `O(n³)`, espacio `O(n²)`, `n≤100`.

Lee una línea completa, incluida la vacía, cuya salida también es vacía.
Se permite cualquier respuesta regular mínima con la entrada como subsecuencia.
Las cinco bases Accepted guardan decisiones; Python reconstruye con pila
explícita y los otros lenguajes con recursión de profundidad a lo sumo `n`.

## Soluciones optimizadas

`1183_dp_optimized.rs`. Conserva DP de intervalos y reconstrucción envolviendo/dividiendo, incluida entrada vacía. Tablas planas de bytes: N≤100 acota costes/índices,255 marca envolver. Emite reconstrucción sin cadena acumulada. O(N³) tiempo, O(N²) espacio; preserva recurrencia y fuente didáctica.

Frente a `1183_dp.rs`: tiempo 0.001 s → 0.031 s; memoria 308 KB → 80 KB.

Se mantiene la DP de inserciones mínimas. C++ guarda costes en bytes, corta las particiones al alcanzar la cota de paridad y reconstruye sin tabla de decisiones. Java almacena solo intervalos semiabiertos `i≤j`, incluidos los vacíos, en el triángulo superior: índice `i(2N+1−i)/2+j`, con `(N+1)(N+2)/2` bytes. Los costes están entre cero y N≤100 y caben en bytes con signo. La reconstrucción Java usa una pila acotada: extremos emparejados programan el interior y el cierre; una partición programa derecha y luego izquierda. Conserva la entrada como subsecuencia y emite una solución óptima de hasta 2N corchetes. Permanecen `O(N^3)` tiempo y `O(N^2)` espacio; se reducen representación y reconstrucción. Se conservan todas las bases claras.

- `1183_dp_optimized.cpp`: 0.015 s / 80 KB; base `1183_dp.cpp`: 0.015 s / 460 KB; cambio respecto a la base: tiempo -0.0%, memoria -82.6%.
- `1183_dp_optimized.java`: 0.109 s / 416 KB; base `1183_dp.java`: 0.078 s / 616 KB; cambio respecto a la base: tiempo +39.7%, memoria -32.5%.

### Nuevas versiones aceptadas

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

`1183_dp_optimized.go`: ambas fuentes Go leen una línea con
bufio.Reader.ReadString y recortan blancos extremos. No cambia
el análisis de entrada ni se añade almacenamiento de toda ella.
La DP de intervalos, decisiones y reconstrucción recursiva con
strings.Builder son iguales. Solo fmt.Println cambia a fastPrint,
que añade cadena ya construida y salto a un búfer reutilizable
y escribe. Esta llamada no ejecuta conversiones decimales del
auxiliar genérico. Se conserva la base.

Accepted #11328515 (Go 1.14 x64): **0.015 s / 1124 KB**. Comparación archivada: `1183_dp.go` (Go 1.14 x64) — 0.031 s / 1232 KB (#11283344).

La revisión Go optimizada solo nombra el modo de salida flotante
de 64 bits intacto del auxiliar genérico para el linter. Esta
tarea imprime una cadena y no usa esa rama. Accepted #11328515
(0.015 s / 1124 KB), comparaciones y tabla son de bytes previos.
Espera Accepted exacto propio; Go sencillo y algoritmos se conservan.

## Notas por lenguaje

La cobertura actual usa los [criterios compartidos](../../RATING_CRITERIA.md)
y la caché ligada a fuentes, no el perfil viejo de abajo. C++
básico/optimizado y Python básico cumplen tiempo, bajo 1024 KB.
Java lo cubre la base 0.078 s / 616 KB, puesto temporal 1/50;
la variante distinta 0.109 s / 416 KB queda 14/50, fuera tanto
de top-10 como top-15%, conservando su asterisco. Ambos Go cumplen
tiempo y memoria contra tres rivales exactos: límites 0.031 s /
2737 KB. Rust carece de rivales actuales, pero recurre a uno
Rust 1.58: tiempo base 1/2, optimizado 2/2, ambos top-10. El
0.001 s crudo se conserva; se compara como 0.015 s. Una muestra
vacía o desconocida no demuestra primer puesto. Bases aptas no
se duplican; filas didácticas sin estrellas. No se exige primer
puesto ni ganancia independiente del 30%.

Solo perfil histórico, sustituido por los criterios compartidos: Instantáneas guardadas: 1–2 de noviembre de 2026. C++ exige el 15% superior o los primeros 10 puestos en ambas métricas; las otras familias exigen el primer puesto en ambas. Los empates comparten puesto. Las muestras vacías solo acreditan cobertura formal.

Solo perfil histórico, sustituido por los criterios compartidos: Se usa el perfil guardado de compiladores actuales, sin nuestro autor ni registros antiguos inferiores a 0,015 s; salvo C++, se exige ID de envío ≥10770000. La memoria de C++ se compara con las primeras 1000 filas admisibles. Los tiempos propios inferiores a 0,015 s se consideran 0,015 s. El corte por ID es una regla fija, no un filtro exacto de fechas.

Las selecciones y puestos de las notas archivadas siguientes
son históricos, no la asignación actual de fuente que cubre.

- C++: base didáctica preferida `1183_dp.cpp`; fuente que cubre `1183_dp_optimized.cpp`; puestos tiempo/memoria 1/1, registros de otros autores 89/89.

- Go: base didáctica preferida `1183_dp.go`; fuente que cubre `1183_dp.go`; puestos tiempo/memoria 1/1, registros de otros autores 0/0.

- Java: base didáctica preferida `1183_dp.java`; fuente que cubre `1183_dp_optimized.java`; puestos tiempo/memoria 2/1, registros de otros autores 6/6.

- Python/PyPy: base didáctica preferida `1183_dp.py`; fuente que cubre `1183_dp.py`; puestos tiempo/memoria 1/1, registros de otros autores 23/23.

- Rust: base didáctica preferida `1183_dp.rs`; fuente que cubre `1183_dp.rs`; puestos tiempo/memoria 1/1, registros de otros autores 0/0.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1183_dp.cpp](1183_dp.cpp) | G++ 13.2 x64 | dp | O(N^3) time; O(N^2) space | AC | 0.015 s | 460 KB | 11283343 |
| [1183_dp.go](1183_dp.go) | Go 1.14 x64 | dp | O(N^3) time; O(N^2) space | AC | 0.031 s | 1232 KB | 11283344 |
| [1183_dp.java](1183_dp.java) | Java 1.8 | dp | O(N^3) time; O(N^2) space | AC | 0.078 s | 616 KB | 11283347 |
| [1183_dp.py](1183_dp.py) | Python 3.12 x64 | dp | O(N^3) time; O(N^2) space | AC | 0.078 s | 876 KB | 11283345 |
| [1183_dp.rs](1183_dp.rs) | Rust 1.75 x64 | dp | O(N^3) time; O(N^2) space | AC | 0.001 s | 308 KB | 11283349 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1183_dp_optimized.cpp](1183_dp_optimized.cpp) | G++ 13.2 x64 | dp | O(N^3) time; O(N^2) space | AC | 0.015 s | 80 KB | 11308418 |
| [1183_dp_optimized.java](1183_dp_optimized.java) \* | Java 1.8 | dp | O(N^3) time; O(N^2) space | AC | 0.109 s | 416 KB | 11309557 |
| [1183_dp_optimized.rs](1183_dp_optimized.rs) | Rust 1.75 x64 | dp | O(N³) time; O(N²) space | AC | 0.031 s | 80 KB | 11325520 |
| [1183_dp_optimized.go](1183_dp_optimized.go) | Go 1.14 x64 | dp | O(N^3) time; O(N^2) space | AC | 0.031 s | 1116 KB | 11331012 |

\* Accepted; aún no se alcanza el objetivo de [RATING_CRITERIA.md](../../RATING_CRITERIA.md). Esta versión puede optimizarse más.

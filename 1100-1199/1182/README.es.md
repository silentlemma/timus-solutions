# 1182. Dos equipos de conocidos mutuos, lo más iguales posible

[Timus 1182](https://acm.timus.ru/problem.aspx?space=1&num=1182) · dificultad 507 · graphs

Problema original de Vladimir Kotov y Roman Elizarov, del concurso regional ACM ICPC del noreste de Europa 2001–2002.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

`2 ≤ N ≤ 100` personas dicen a quién conocen; conocerse no tiene por qué
ser mutuo. Hay que repartir a todos en dos equipos no vacíos de modo que
en cada equipo cada miembro conozca a todos los demás, con tamaños lo más
parecidos posible, o decir que no hay reparto.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

Primera línea: entero N, 2<=N<=100. Identificadores 1..N. Las
siguientes N líneas van en orden de persona; línea i contiene
identificadores distintos en 1..N excepto i, en cualquier orden,
y termina en 0. Puede estar vacía (solo 0). Que i enumere j
no implica que j enumere i.

## Salida

`No solution`, o dos líneas, cada una con el tamaño de un equipo y sus
miembros.

## Evaluación

Se acepta cualquier reparto en el que ambos equipos no estén vacíos,
cubran a todos, sean grupos de conocidos mutuos y difieran en tamaño lo
menos posible; el comprobador toma la mejor diferencia de la respuesta
guardada.

## Ejemplos

### Ejemplo 1

Entrada:

```
4
3 4 0
1 4 0
2 4 0
1 2 3 0
```

Salida:

```
No solution
```

### Ejemplo 2

Entrada:

```
6
3 4 5 6 0
1 4 5 6 0
1 2 5 6 0
2 3 5 6 0
1 2 3 4 6 0
1 2 3 4 5 0
```

Salida:

```
3 1 3 5
3 2 4 6
```

## Solución

Dos personas son desconocidas salvo que cada una conozca a la otra. Los
desconocidos deben ir en equipos distintos, así que el grafo de
desconocidos debe ser bipartito, lo que comprueba un coloreado en
anchura; un ciclo impar significa `No solution`. Cada componente conexa
de ese grafo tiene dos lados, que deben ir a equipos distintos, en
cualquiera de los dos sentidos. Las personas de componentes distintas se
conocen mutuamente, así que cualquier combinación de elecciones vale.

Lo que queda es una mochila: `reach[k][s]` dice si las primeras `k`
componentes pueden dar exactamente `s` personas al primer equipo, y
recuerda el lado usado. Se toma el `s` alcanzable más cercano a `N/2` y
se recorre hacia atrás para formar los equipos. `O(N²)`.

Sea C el número de componentes incompatibles. Las versiones
escalares, incluido Java con búfer, usan O(N²+CN)=O(N²) memoria
viva para matriz y tabla/historia de reconstrucción; miembros,
colas BFS y equipos suman O(N). Python también conserva tokens
de entrada; Rust conserva I bytes. La salida puede ocupar
O(N log(N+1)) caracteres. Go/Rust empaquetados usan O(N) registros
fijos de 128 bits para filas, componentes e historia, válido solo
con N<=100. Reservan realmente para U=100 incluso con N pequeño,
más 512 bytes de entrada y 1024 de salida: capacidad O(U).
Tiempo escalar O(N²+CN), empaquetado O(N²), dominado por entrada
y construcción de parejas mutuas; sumar O(I) contando todos los
bytes, no solo identificadores acotados.

Detalles a tener en cuenta:

- conocer es unidireccional en la entrada, así que un par cuenta como
  conocido solo si ambos se nombran;
- una componente de una sola persona puede ir a cualquier equipo, lo que
  permite igualar tamaños;
- ambos equipos quedan no vacíos por sí solos: una componente con
  desconocidos tiene los dos lados no vacíos, y la mochila reparte a las
  personas sueltas.

Las respuestas se compararon con una solución escrita aparte en 300
grupos aleatorios de hasta 41 personas, doce de ellos sin solución, y
cada reparto impreso pasó el comprobador.

## Soluciones optimizadas

La aprobación cualitativa anterior de `1182_graphs_bitmask.go` se ha revalidado individualmente frente a `1182_graphs.cpp` con las restricciones y la regla de comprobación actuales. Ambos hashes de fuentes Accepted siguen iguales y candidato y referencia superaron las pruebas actuales del repositorio. El registro privado guarda el vínculo actualizado al enunciado. Esta evidencia corresponde a ese fuente; no asigna un puesto numérico ni aprueba todas las implementaciones distintas.

Go y Rust conservan bipartición y mochila de orientaciones. Una pareja es incompatible salvo conocimiento en ambas direcciones. Cada fila usa dos palabras64 en Go o u128 en Rust. BFS detecta conflicto por intersección con su color y enumera solo vecinos nuevos con ceros finales. Cada componente guarda dos máscaras y tamaños a,b; tamaños alcanzables (old<<a)|(old<<b), una historia por capa. Al intercambiar los nombres de los equipos se puede tomar el primer tamaño s≤floor(N/2). La diferencia es N−2s, así que se elige el mayor s alcanzable con s≥1. Si no existe, no hay dos equipos no vacíos. Las orientaciones se recuperan con la historia anterior. N≤100 cabe en 128 bits. Tiempo O(N²), dominado por entrada y parejas; máscaras sustituyen matrices. Se conservan bases. C++/Python reutilizan bases aptas; Java tiene la versión distinta con búfer indicada abajo.

La caché ligada a fuentes confirma bases C++ y Python: cubren
el conjunto rápido sin copias. Java simple 0.171 s / 5732 KB no
cumple comparación exacta; Java con búfer 0.109 s / 652 KB sí,
solo tiempo bajo 1024 KB. Rust básico y empaquetado cumplen
el recurso histórico al mismo lenguaje. Go empaquetado carece
de rivales ajenos en todas las versiones: puesto desconocido.
Su revisión asistida por modelo ligada a fuentes es aparte del
puesto, con adjudicación manual de excepciones del lote, no
prueba independiente de cada fuente. La Entrada ampliada requiere
renovar el vínculo del enunciado en la auditoría final. Se conserva
marca histórica sin afirmar fracaso conocido; bases didácticas
sin estrellas. Rigen los [criterios compartidos](../../RATING_CRITERIA.md),
no requisito separado del 30% ni de primer puesto.

### Nuevas versiones aceptadas

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

`1182_graphs_optimized.java`: misma matriz, BFS y mochila escalar;
Scanner se cambia por lector de bytes con búfer reutilizable.
Ambos Java ya construyen la salida con StringBuilder y la imprimen
una vez: no hay cambio de Formatter a salida ordinaria en esta
pareja. Admite EOF sin salto final; se conserva la base.

Accepted #11328638 (Java 1.8): **0.109 s / 652 KB**. Comparación archivada: `1182_graphs.java` (Java 1.8) — 0.171 s / 5732 KB (#11283340).

## Notas por lenguaje

Las bases y Java con búfer usan matriz dirigida y mochila escalar
de orientaciones. Se comprueban ambas direcciones al construir/
recorrer conflictos, antes de reconstruir. Go/Rust empaquetados
usan máscaras de filas/historia; Go maneja cruces de palabras
de 64 bits, Rust usa u128. El retroceso elige orientación según
la alcanzabilidad anterior, no vuelve a comprobar conocidos.
El tamaño alcanzable más cercano a N/2 con N>=2 excluye equipos
vacíos.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1182_graphs.cpp](1182_graphs.cpp) | G++ 13.2 x64 | graphs | O(N²) | AC | 0.015 s | 280 KB | 11283330 |
| [1182_graphs.go](1182_graphs.go) | Go 1.14 x64 | graphs | O(N²) | AC | 0.031 s | 1400 KB | 11283331 |
| [1182_graphs.java](1182_graphs.java) | Java 1.8 | graphs | O(N²) | AC | 0.171 s | 5732 KB | 11283340 |
| [1182_graphs.py](1182_graphs.py) | Python 3.12 x64 | graphs | O(N²) | AC | 0.078 s | 1332 KB | 11283339 |
| [1182_graphs.rs](1182_graphs.rs) | Rust 1.75 x64 | graphs | O(N²) | AC | 0.046 s | 384 KB | 11283341 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1182_graphs_bitmask.go](1182_graphs_bitmask.go) \* | Go 1.14 x64 | graphs, bitmask | O(N²) | AC | 0.031 s | 816 KB | 11315485 |
| [1182_graphs_bitmask.rs](1182_graphs_bitmask.rs) | Rust 1.75 x64 | graphs, bitmask | O(N²) | AC | 0.015 s | 204 KB | 11315493 |
| [1182_graphs_optimized.java](1182_graphs_optimized.java) | Java 1.8 | graphs | O(N²) | AC | 0.109 s | 652 KB | 11328638 |

\* Marca Go histórica conservada con puesto numérico desconocido; la revisión cualitativa y la renovación pendiente del vínculo son comprobaciones aparte.

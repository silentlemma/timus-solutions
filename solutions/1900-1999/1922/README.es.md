# 1922. Equipos que impiden cualquier incorporación individual

[Timus 1922](https://acm.timus.ru/problem.aspx?space=1&num=1922) · difficulty 322 · sorting

Problema original de Grigoriy Nazarov, del concurso regional de programación por equipos de los Urales de 2012.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Verificación actual del código fuente.** Las tablas actuales vinculan los archivos revisados con envíos Accepted cuyo código está verificado. Las notas anteriores sobre envíos pendientes o filas históricas describen el estado previo al reenvío; sus afirmaciones de espera de Accepted quedan sustituidas por esta verificación. El tiempo y la memoria de cada fila actual proceden de su único envío indicado. Las versiones sencillas separadas se conservan por claridad y no son objetivos de optimización.

## Tarea

Hay n participantes. La persona i acepta un equipo solo si su tamaño
total es al menos aᵢ, contando a esa misma persona. Un equipo no vacío
es efectivo si todos sus miembros aceptan el tamaño. Es fiable si
añadir cualquier persona externa, una sola, lo vuelve inefectivo.
Un equipo efectivo con todas las personas también es fiable.
Enumerar todos los equipos fiables distintos. El vacío no se cuenta.
Límites: 1 segundo, 64 MB.

## Entrada

Primero n, 1≤n≤1000. Después n líneas con aᵢ, 1≤aᵢ≤1000.
Un umbral puede superar n. Los índices originales son de 1 a n.
n y todos los umbrales son enteros.

## Salida

Imprimir la cantidad k. En cada una de las siguientes k líneas, escribir
el tamaño y los índices originales del equipo. Tanto los equipos como
sus miembros admiten cualquier orden. Si no hay equipos, imprimir `0`
sin descripción adicional.

## Evaluación

Un comprobador propio verifica equipos no vacíos, índices válidos distintos,
efectividad, fallo de cada incorporación individual, ausencia de equipos
repetidos y completitud. Ignora los órdenes y no exige una salida canónica.

## Ejemplos

```
7
6
1
3
6
3
5
9
```

```
3
6 6 5 4 3 2 1
1 2
3 5 2 3
```

## Solución

Sea S un equipo efectivo de tamaño s. Todos sus miembros tienen aᵢ≤s,
por lo que aumentar a s+1 no perjudica a ninguno. Añadir una persona
externa j funciona exactamente si aⱼ≤s+1. La fiabilidad equivale a que
todas las personas externas tengan umbral mayor que s+1.

Por tanto, cada persona con aᵢ≤s debe pertenecer a S. Nadie puede tener
umbral s+1: dentro rompería la efectividad y fuera podría incorporarse.
Existe como máximo un equipo fiable por tamaño: todas las personas
con umbral a lo sumo s, siempre que sean exactamente s y ninguna tenga s+1.

Ordenamos pares (umbral, índice original). Para cada s=1..n comprobamos:

```text
máximo umbral de los primeros s pares ≤ s;
y s=n, o el siguiente umbral > s+1.
```

Si se cumplen, imprimimos esos primeros s índices. La primera condición
garantiza efectividad y la segunda bloquea a todas las personas externas.
Recíprocamente, el argumento anterior fuerza a cualquier equipo fiable
a ser ese prefijo, así que no hay omisiones ni repeticiones. Umbrales
iguales no pueden separarse en una frontera válida; su orden no añade equipos.

Para s=n aún hay que comprobar efectividad: un umbral mayor que n
impide que el conjunto completo sea efectivo.

La definición habla de una incorporación, no de maximalidad entre todos
los superconjuntos efectivos. Con umbrales 1,3,3, tanto el equipo de una
persona como el de tres son fiables. Las dos personas de umbral 3 no
pueden incorporarse por separado al primero, aunque juntas sí podrían.

Sea R la cantidad total de índices impresos. Tiempo O(n log n+R) y
espacio O(n+R) al almacenar equipos y salida. Esta puede ser cuadrática:
2,2,4,4,…,1000,1000 genera 500 equipos y 250 500 índices.
Enumerarlos exige ese trabajo de salida.

El umbral externo debe ser estrictamente mayor que s+1, no solo s.
Los internos pueden igualar s. Excluir el vacío, permitir cero respuestas
y mantener índices desde uno. Los umbrales repetidos son personas distintas,
pero no crean equipos fiables alternativos del mismo tamaño.
No sustituir la incorporación individual por maximalidad global ni omitir R.

## Soluciones optimizadas

`1922_sorting_optimized.java`. Conserva equipos fiables como prefijos ordenados: umbral del último<=size y del siguiente ajeno, si existe,>size+1. Empaqueta umbral e ID en long y guarda solo longitudes válidas. Emite miembros desde el orden al necesitarlos, sin copiar prefijos ni retener toda la salida. Con Z IDs emitidos y coste S(N) de ordenar, tiempo O(L+N+S(N)+Z), usualmente O(N log N+Z), y espacio O(N) aunque Z sea cuadrático. Cero equipos emite solo cero. Empates siguen ID; cualquier orden válido se acepta.

Frente a `1922_sorting.java`: tiempo 0.109 s → 0.125 s; memoria 9 504 KB → 512 KB.

Las versiones en C++, Go y Rust guardan el umbral y el índice original en un solo entero. El índice ocupa los diez bits inferiores, así que al ordenar estos enteros se compara primero el umbral. La condición en cada frontera sigue siendo la misma. Se guardan solo los tamaños de los equipos fiables y luego se imprime directamente cada prefijo ordenado. Para R índices, tiempo O(L+n log n+R); espacio total C++ O(n), Go O(n+B), Rust O(L+n), pues Rust aún retiene String completo de entrada.

La revisión C++ conserva la ordenación empaquetada y la misma prueba de prefijos válidos, con búferes de entrada y salida de 16 KB. Su Accepted de fuente exacto mide 0.015 s / 152 KB; la base didáctica, 0.015 s / 1452 KB. La comparación anterior de C++ usó la instantánea del 20 de noviembre de 2026; la comparación guardada actual está abajo.

La cobertura rápida Java/Python usa sus fuentes optimizadas DISTINTAS, no esas bases. Tiempos básicos históricos pasan, memoria falla; se conservan fuentes legibles que copian equipos para enseñanza. Cada familia tiene alternativa rápida válida y ningún porcentaje de mejora sustituye criterio común.

### Nuevas versiones aceptadas

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

`1922_sorting_optimized.py` lee TODOS los n participantes con bloques `os.read` de 4096 bytes y token parcial entre lecturas; ordena TODOS los pares(umbral,índice). Guarda solo longitudes válidas y una lista de índices textuales, generando filas de salida una por una. No ordena un subconjunto ni lee registros posteriores de equipos. Mismas dos fronteras. Antes de `os._exit(0)` vacía stdout/stderr; cambia cierre, no matemáticas. Para números de anchura habitual acotada, tiempo O(L+n log n+R), espacio O(n+B), B token parcial máximo; fila temporal O(n), no toda salida cuadrática.

Accepted #11328776 (Python 3.12 x 64): **0.078 s / 1788 KB**. Comparación archivada: `1922_sorting.py` (Python 3.12 x 64) — 0.093 s / 7584 KB (#11325598).

## Notas por lenguaje

Las bases guardan R índices en copias de equipos; Java/Python/Rust también texto completo, espacio O(n+R), más O(L) entrada completa Python/Rust y O(B) token numérico de Go revisado. C++/Go rápidos usan O(n) arrays y salida acotada, Go además token Scanner B. Rust rápido aún guarda String completo: O(L+n). Python rápido guarda n pares/strings y una fila, lector parcial O(B). L bytes de entrada, B token máximo, R IDs emitidos. Lectura O(L) para números originales de anchura acotada. S(n) es coste de ordenar primitivos Java, explícito sin promesa incondicional.

C++/Go/Rust empaquetan IDs desde uno en diez bits:1000<1024, clave máxima 1025000<2²⁰. Java usa OTROS 32 bits bajos de long para ID desde cero,32 altos para umbral; desplazamiento sin signo recupera umbral, cast int más uno ID. Sus búferes 1024 bytes y dígitos 20; C++ 16384 bytes, Go campo reutilizable 8 bytes, Rust BufWriter por filas. Solo longitudes retenidas. Python/Rust bases leen entrada completa, sus alternativas difieren; toda salida debe vaciarse.

Go sencillo ahora lee texto y strconv.Atoi decimal, corrigiendo inferencia octal de fmt.Fscan con cero inicial. Conserva participantes, copias y algoritmo. #11291507 es Accepted HISTÓRICO; revisión espera Accepted nuevo. Otros nueve fuentes y pares compilador/ID/tiempo/memoria intactos. Bases son didácticas, rápidos alternativas separadas.

[Criterios comunes](../../RATING_CRITERIA.md): top diez/top 15% todas;1–10 rivales exactos usan referencia y paso del juez. Tiempos ajenos bajo 0.015 s se excluyen, no redondean. Memoria propia estrictamente bajo 1024 KB solo tiempo. Sin primer puesto separado, exención 30% ni aprobación automática vacía. Grupos completos guardados, no posiciones en vivo.

C++ 33 actuales tras 10 exclusiones: optimizada tiempo 1/34 pasa solo tiempo, base memoria 25/34 falla. Java 17: optimizada tiempo 4/18 pasa solo top diez y 512 KB excluyen memoria; base tiempo 1/18 pasa, memoria 15/18 falla. Go ÚNICO exacto 1.14 #10234321,0.171 s/3212 KB, límite 0.19665 s y 3693.80 KB si aplica; optimizada 0.031 s/932 KB pasa solo tiempo, base histórica 0.062 s/5648 KB falla memoria. Python CUATRO exactosCPython 3.12 entre 12 actuales(ochoPyPy), TERCERO #11172060,0.375 s/2652 KB, límites 0.43125 s/3049.80 KB. Optimizada 0.078 s/1788 KB pasa AMBAS; base 0.093 s/7584 KB falla memoria pese a rango descriptivo 8/13. Rust ÚNICO exacto 1.75 #10564507,0.031 s/280 KB, límites 0.046 s y 322 KB si aplica; optimizada 0.015 s/216 KB pasa solo tiempo, base 0.015 s/4040 KB falla memoria. Rangos descriptivos pequeños no sustituyen referencia.

Ejemplo propio tamaños 1,3,6, conjuntos {2},{2,3,5},{1,2,3,4,5,6}; su salida reordenada es válida. Los siete no son efectivos por umbral 9. Pruebas pequeñas enumeran subconjuntos y cada incorporación individual; grandes resuelven pertenencia forzada en orden original, sin ordenar ni usar frecuencias del checker. Este convierte enteros, admite ceros/signo más, rechaza decimales; calcula completitud desde entrada sin leer archivo esperado.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1922_sorting.cpp](1922_sorting.cpp) | G++ 13.2 x64 | sorting | O(L+n log n+R) time; O(n+R) space | AC | 0.015 s | 1452 KB | 11291505 |
| [1922_sorting.go](1922_sorting.go) | Go 1.14 x64 | sorting | O(L+n log n+R) time; O(n+R+B) space | AC | 0.046 s | 5828 KB | 11333267 |
| [1922_sorting.java](1922_sorting.java) | Java 1.8 | sorting | O(L+n log n+R) time; O(n+R) space | AC | 0.109 s | 9504 KB | 11325561 |
| [1922_sorting.py](1922_sorting.py) | Python 3.12 x64 | sorting | O(L+n log n+R) time; O(L+n+R) space | AC | 0.093 s | 7584 KB | 11325598 |
| [1922_sorting.rs](1922_sorting.rs) | Rust 1.75 x64 | sorting | O(L+n log n+R) time; O(L+n+R) space | AC | 0.015 s | 4040 KB | 11291512 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1922_sorting_optimized.cpp](1922_sorting_optimized.cpp) | G++ 13.2 x64 | sorting | O(L+n log n+R) time; O(n) space | AC | 0.015 s | 152 KB | 11326637 |
| [1922_sorting_optimized.go](1922_sorting_optimized.go) | Go 1.14 x64 | sorting | O(L+n log n+R) time; O(n+B) space | AC | 0.031 s | 932 KB | 11310396 |
| [1922_sorting_optimized.rs](1922_sorting_optimized.rs) | Rust 1.75 x64 | sorting | O(L+n log n+R) time; O(L+n) space | AC | 0.015 s | 216 KB | 11310393 |
| [1922_sorting_optimized.java](1922_sorting_optimized.java) | Java 1.8 | sorting | O(L+n+S(n)+R) time; O(n) space | AC | 0.125 s | 512 KB | 11325025 |
| [1922_sorting_optimized.py](1922_sorting_optimized.py) | Python 3.12 x64 | sorting | O(L+n log n+R) time; O(n+B) space | AC | 0.078 s | 1788 KB | 11328776 |

# 2010. Casillas Atacadas en un Tablero Vacío

[Timus 2010](https://acm.timus.ru/problem.aspx?space=1&num=2010) · dificultad 133 · math

Problema popular, del Concurso Regional por Equipos de Programación de los Urales 2013.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Verificación actual del código fuente.** Las tablas actuales vinculan los archivos revisados con envíos Accepted cuyo código está verificado. Las notas anteriores sobre envíos pendientes o filas históricas describen el estado previo al reenvío; sus afirmaciones de espera de Accepted quedan sustituidas por esta verificación. El tiempo y la memoria de cada fila actual proceden de su único envío indicado. Las versiones sencillas separadas se conservan por claridad y no son objetivos de optimización.

## Tarea

Coloca una pieza en `(x,y)` de un tablero vacío de `n×n`. Calcula por
separado cuántas casillas ataca en un movimiento un rey, caballo, alfil,
torre y dama. Las coordenadas van de 1 a `n`. No se cuenta la casilla
inicial y no existen otras piezas que bloqueen las líneas. El rey avanza una casilla en cualquiera de las ocho direcciones. El caballo cambia una coordenada en ±1 y la otra en ±2, o al revés. El alfil recorre una distancia positiva cualquiera en diagonal; la torre, por una fila o columna; la dama puede usar cualquiera de esas direcciones. Solo se cuentan destinos dentro del tablero.

## Entrada

La primera línea contiene `n`, `1 ≤ n ≤ 100 000 000`; la siguiente
contiene `x y`, `1 ≤ x,y ≤ n`. Límite de tiempo 0,5 segundos y memoria
64 MB.

## Salida

Escribe exactamente cinco líneas, en orden: `King: cantidad`, `Knight:
cantidad`, `Bishop: cantidad`, `Rook: cantidad`, `Queen: cantidad`. Las
etiquetas distinguen mayúsculas. Las etiquetas y los enteros únicos se
comparan por tokens.

## Evaluación

Las salidas se comparan token a token.

## Ejemplos

```
9
1 6
```

```
King: 5
Knight: 4
Bishop: 8
Rook: 16
Queen: 24
```

Nuestro tablero propio es 9×9 y (1,6) está en el borde izquierdo. El rey tiene cinco vecinos. El caballo llega a (2,4), (2,8), (3,5), (3,7). Los dos rayos no vacíos del alfil miden 5 y 3: total 8. La torre ataca 8+8=16 casillas; la dama, 8+16=24.

## Solución

Solo hacen falta distancias a los bordes; no se construye ni recorre el tablero.

Para el rey, la primera coordenada puede ser `x` o cualquiera de los
vecinos existentes `x−1,x+1`. Hay `a=1+[x>1]+[x<n]` opciones, donde los
corchetes valen 1 si la condición se cumple y 0 en otro caso.
Análogamente hay `b=1+[y>1]+[y<n]` segundas coordenadas. Cada pareja
está como máximo a un paso; `a·b−1` elimina la casilla inicial. También
da cero para `n=1`.

Para el caballo se prueban los ocho desplazamientos distintos `(±1,±2)`
y `(±2,±1)`. Se cuenta cada destino solo si ambas coordenadas están en
`1..n`. No hay repeticiones ni desplazamiento al origen.

Un rayo del alfil termina al alcanzar el más cercano de sus dos bordes.
Sus cuatro longitudes son `min(x−1,y−1)`, `min(x−1,n−y)`, `min(n−x,y−1)`
y `min(n−x,n−y)`. La suma cuenta exactamente una vez cada destino
diagonal: todos pertenecen a uno de los rayos, y estos solo se cruzan en
el origen excluido.

La torre ataca todas las otras casillas de su fila y columna: `n−1` en
cada una. Su única intersección es el origen ya excluido, de modo que
son `2(n−1)`. La dama une los ataques del alfil y la torre, disjuntos
fuera del origen; basta sumarlos sin restar nada más. Así se incluyen
todos los destinos legales y ninguno ilegal, demostrando las cinco
respuestas.

Hay un número fijo de operaciones y ocho comprobaciones del caballo:
tiempo `O(1)` y espacio adicional `O(1)`. Ninguna respuesta supera
`4(n−1) ≤ 399 999 996`; los programas usan enteros de 64 bits o enteros
de Python. Las coordenadas con signo permiten rechazar destinos
negativos del caballo. Como alternativa, se pueden intersectar las dos
diagonales completas con el tablero y quitar el origen de cada una.

## Soluciones optimizadas

La solución optimizada en C++ lee con `scanf` e imprime con `printf` en
lugar de `iostream`, así que el programa no lleva la biblioteca de
flujos; las fórmulas y la aritmética de 64 bits son las mismas:
{2010_math_optimized.cpp}.

### Mejora medida

Las cinco familias usan los [criterios compartidos](../../RATING_CRITERIA.md): normalmente diez primeros o 15% superior, sustituidos por la referencia y tolerancia de ticks prescritas con 1–10 rivales del compilador exacto. Nuestra memoria inferior a 1024 KB queda exenta. Se excluyen tiempos ajenos inferiores a 0.015 s antes de contar/seleccionar; solo se normalizan nuestros tiempos inferiores. Los porcentajes siguientes describen mediciones históricas emparejadas, no otra regla de admisión por mejora del 30%. Se conservan las bases.

- `2010_math_optimized.cpp`: reducción de tiempo +51.61%; reducción de
  memoria +75.00%; base: `2010_math.cpp`.

`2010_math_optimized.rs`. Cuenta las direcciones disponibles de uno y dos pasos en cada eje. Sus combinaciones independientes dan el rey y el caballo; cuatro mínimos diagonales dan el alfil, 2(N-1) la torre y la suma la reina. Imprime los cinco conteos etiquetados directamente. Trabajo y espacio auxiliar O(1), también en bordes y esquinas. Rust usa el entorno de C para entrada y salida, evitando cadenas String completas decodificadas y el formato de Rust. La fuente sencilla aceptada se conserva sin cambios.

Frente a `2010_math.rs`: tiempo 0.046 s → 0.046 s; memoria 236 KB → 60 KB.

### Nuevas versiones aceptadas

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

`2010_math_parsing_implementation_optimized.go`. Sustituye fmt.Fscan con búfer y fmt.Printf de la base por lectura propia de tokens int64 y formato de cadenas/enteros. La base ya lee un flujo: no retiene toda la entrada ni contiene ramas genéricas propias que eliminar. El lector añade un búfer recargable de 8192 bytes detrás de bufio.Reader y trata lecturas parciales y EOF. El único formato de salida usado es `%s: %d\n`. Ambos archivos tienen las mismas fórmulas del tablero. La revisión actual solo corrige el comentario del formateador; conserva código ejecutable y demás comentarios, y requiere nuevo Accepted del fuente exacto. #11328932 y las métricas tabuladas pertenecen a los bytes del comentario anterior, no a un recibo nuevo.

Accepted #11328932 (Go 1.14 x64): **0.031 s / 908 KB**. Comparación archivada: `2010_math.go` (Go 1.14 x64) — 0.046 s / 1120 KB (#11292488).

## Notas por lenguaje

La base intacta Java #11304434 (0.109 s / 512 KB) tiene puesto temporal guardado 8/95, y CPython #11292489 (0.093 s / 552 KB), 5/32; ambas cumplen por tiempo con memoria exenta. Ambos Rust tienen puesto temporal 2/2 bajo una transición explícita a todas las versiones del mismo lenguaje: cero rivales actuales y uno Rust 1.25. Cumplen numéricamente sin inventar rivales Rust 1.75 exactos. Go básico #11292488 (0.046 s / 1120 KB) cumple ambas métricas: tres rivales del compilador exacto seleccionan el tercero, #9211252 (0.031 s / 1116 KB), con límites 0.046 s y 1283.40 KB. La base intacta sigue cubriendo Go mientras la revisión optimizada del comentario espera Accepted. C++ optimizado #11304435 cumple con puesto temporal 1/109; se conserva la base más lenta para claridad. Son comparaciones en caché, no clasificaciones en vivo.

Todos excluyen origen y destinos externos, y usan las mismas fórmulas con n=1. Go necesita un mínimo auxiliar. Java StreamTokenizer lee exactamente enteros acotados mediante double antes de convertir a long. Rust básico lee un String completo, Python lee y divide todos los bytes; Rust optimizado llama a getchar/putchar y combina direcciones independientes de uno/dos pasos por eje para el caballo. Se usan enteros con signo de 64 bits o enteros Python. Cálculo y estado numérico O(1); leer requiere O(I) bytes de entrada, y Python/Rust básico retienen O(I) bytes si el relleno de espacios no está acotado.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2010_math.cpp](2010_math.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.031 s | 400 KB | 11292487 |
| [2010_math.go](2010_math.go) | Go 1.14 x64 | math | O(1) | AC | 0.046 s | 1120 KB | 11292488 |
| [2010_math.java](2010_math.java) | Java 1.8 | math | O(1) | AC | 0.109 s | 512 KB | 11304434 |
| [2010_math.py](2010_math.py) | Python 3.12 x64 | math | O(1) | AC | 0.093 s | 552 KB | 11292489 |
| [2010_math.rs](2010_math.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.046 s | 236 KB | 11292492 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2010_math_optimized.cpp](2010_math_optimized.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 100 KB | 11304435 |
| [2010_math_optimized.rs](2010_math_optimized.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.046 s | 60 KB | 11324982 |
| [2010_math_parsing_implementation_optimized.go](2010_math_parsing_implementation_optimized.go) | Go 1.14 x64 | math, parsing, implementation | O(1) | AC | 0.031 s | 940 KB | 11333032 |

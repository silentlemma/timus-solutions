# 1966. Conectividad por segmentos que se cruzan

[Timus 1966](https://acm.timus.ru/problem.aspx?space=1&num=1966) · difficulty 682 · dsu, geometry

Problema original del Concurso Individual Abierto de la UrFU 2013.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Verificación actual del código fuente.** Las tablas actuales vinculan los archivos revisados con envíos Accepted cuyo código está verificado. Las notas anteriores sobre envíos pendientes o filas históricas describen el estado previo al reenvío; sus afirmaciones de espera de Accepted quedan sustituidas por esta verificación. El tiempo y la memoria de cada fila actual proceden de su único envío indicado. Las versiones sencillas separadas se conservan por claridad y no son objetivos de optimización.

## Tarea

Hay n puntos marcados y m segmentos rectos cerrados que unen pares de
ellos. Se permite recorrer cada segmento en ambos sentidos y cambiar
de segmento en cualquier punto común, aunque no esté marcado. También
se puede visitar una marca interior a un segmento. Determinar si todas
las marcas son alcanzables desde la marca inicial. No hace falta su
índice: equivale a que todas pertenezcan a una red geométrica conexa.
Límites: 1 segundo, 64 MB.

## Entrada

n,m con 1≤m<n≤200. Después n pares enteros distintos x,y, cada coordenada
de valor absoluto como máximo 30 000. Las m líneas siguientes contienen
dos índices distintos entre 1 y n, los extremos de cada segmento. Se
permiten segmentos repetidos y extremos en orden inverso.

## Salida

`YES` si todas las marcas son alcanzables por los segmentos; si no, `NO`.

## Evaluación

Las salidas se comparan token a token.

## Ejemplos

```
4 2
0 0
1 0
1 1
0 1
1 3
4 2
```

```
YES
```

```
4 3
0 0
1 0
1 1
0 1
1 2
2 1
3 4
```

```
NO
```

```
3 2
0 0
1 0
1 1
1 3
3 2
```

```
YES
```

## Solución

En el primer ejemplo las diagonales del cuadrado se cruzan en el centro,
permitiendo llegar a los cuatro extremos aunque el grafo de extremos
tenga dos componentes. En el segundo se repite el primer segmento al
revés; no une los lados inferior y superior, por lo que resulta NO. En
el tercero dos segmentos forman una cadena por un extremo común y se
alcanzan las tres marcas.

Mantener una estructura de conjuntos disjuntos sobre las n marcas.
Unir los extremos de cada segmento. Por cada par de segmentos cerrados
que se intersecten, unir un extremo de uno con un extremo del otro.
Por cada marca contenida en un segmento, unirla con un extremo de este.
Devolver YES exactamente cuando todas las marcas tengan el mismo representante.

Cada unión corresponde a un recorrido real: por un segmento, cambiando
en un punto común o desde una marca interior a un extremo. A la inversa,
todo recorrido permitido sigue una secuencia de segmentos y cambia solo
en intersecciones. Los extremos de cada segmento ya están unidos, todo
cambio posible está representado y las marcas interiores están añadidas.
Así se representa toda conexión geométrica. Una marca fuera de todos
los segmentos queda aislada, como debe ser. Esto prueba el criterio.

Usar predicados enteros exactos. Definir
cross(a,b,c)=(b_x−a_x)(c_y−a_y)−(b_y−a_y)(c_x−a_x).
Un punto pertenece al segmento cerrado si este valor es cero y ambas
coordenadas están en los intervalos inclusivos de sus extremos.

Dos segmentos cerrados se cortan si sus intervalos de x e y se solapan
y los extremos de cada uno están a lados opuestos de la recta del otro,
permitiendo cero. La caja descarta segmentos colineales separados; los
signos no estrictos incluyen extremos comunes, uniones en T y solapamientos.

Tiempo `O((nm+m²)·α(n))` y espacio `O(n+m)` con compresión de caminos
y unión por tamaño. Hay nm pruebas punto/segmento y m(m−1)/2 pares de
segmentos. α es la función inversa de Ackermann de los conjuntos disjuntos.

Un grafo solo de extremos omite cruces y marcas interiores. Ni m=n−1
garantiza conexión, especialmente con duplicados. Los contactos cuentan,
pero colinealidad no implica solapamiento. Usar coordenadas de 64 bits
con signo antes de multiplicar: un producto vectorial puede superar
32 bits. No multiplicar dos productos vectoriales ni siquiera en 64 bits:
magnitudes de 3,6·10⁹ dan 1,296·10¹⁹, fuera de rango. Comparar signos
directamente; no hace falta epsilon.

## Notas por lenguaje

Las cinco implementaciones DSU sencillas unen por tamaño y reducen los caminos iterativamente por mitades. C++, Go, Java y Rust calculan orientaciones con enteros de 64 bits con signo y comparan signos sin multiplicar productos vectoriales. Python usa enteros exactos: su base también compara signos, mientras el optimizado multiplica orientaciones de forma segura con precisión arbitraria. La advertencia anterior sobre productos de 64 bits no prohíbe este cálculo exacto de Python.

Los dos DSU optimizados unen por tamaño sin comprimir caminos. Buscar la raíz solo lee enlaces y no tiene cota de Ackermann inversa. Los BFS de Go y Rust no usan DSU: comprueban que cada marca sin extremo incidente pertenece a algún segmento y recorren el grafo implícito de intersecciones usando el prefijo alcanzado como cola. Su trabajo geométrico es O(nm + m²), con O(n + m) estado en arreglos acotados por 200.

Las cotas de las tablas cuentan geometría y estructuras de datos; leer L bytes añade O(L) tiempo. Los DSU Python y Rust que guardan toda la entrada añaden O(L) almacenamiento; con números de ancho acotado y espacios habituales, L = O(n + m). Se conservan todas las bases y los comentarios útiles.

## Soluciones optimizadas

Los DSU optimizados Python y Rust unen primero los extremos, conectan cada marca todavía aislada con un segmento que la contiene, ordenan por x izquierda y recorren pares candidatos. Se detienen cuando el siguiente borde izquierdo supera el derecho actual; los límites verticales y los componentes ya iguales también descartan pares. Python elimina pares de extremos no orientados repetidos y Rust los conserva. Ambos unen por tamaño y solo leen enlaces al buscar raíces: cada aumento de profundidad al menos duplica el tamaño del componente, dando O(log n) por búsqueda. Hay O(nm) pruebas de puntos, O(m log m) trabajo de ordenación y como máximo O(m² + n + m) búsquedas. Una cota conservadora de peor caso es O(nm + m log m + (m² + n + m) log n), con O(n + m) estado geométrico. Es distinta de la cota del DSU sencillo con compresión; la poda ayuda en algunas entradas sin prometer mejor peor caso.

Python ordena los segmentos por su coordenada x izquierda y descarta pares con rectángulos envolventes disjuntos antes de probar la intersección. El envío 11317361 usó 836 KB frente a 816 KB de la versión sencilla.

Rust ordena los segmentos por su coordenada x izquierda y descarta pares con rectángulos envolventes disjuntos antes de probar la intersección. El envío 11317367 tardó 0,015 s y usó 224 KB frente a 0,015 s y 220 KB de la versión sencilla. Los tiempos mostrados iguales y el par de 224 KB frente a 220 KB describen una contrapartida histórica, no un incumplimiento numérico. No hay envíos ajenos en Rust ni al recurrir a compiladores antiguos, por lo que la clasificación numérica es desconocida.

**Envíos de las versiones sencillas en Timus**

G++ 13.2 x64 №11321790 · Java 1.8 №11321976 · Python 3.12 x64 №11321971 · Go 1.14 x64 №11322323 · Rust 1.75 x64 №11322324.

Go recorre en anchura los segmentos conectados y comprueba sus cruces mediante productos vectoriales enteros. Go 1.14 x64, envío 11323106. Tiempo 0,015 → 0,031 s, memoria 1096 → 292 KB.

Rust recorre en anchura los segmentos conectados y comprueba sus cruces mediante productos vectoriales enteros. Rust 1.75 x64, envío 11323254. Tiempo 0,015 → 0,015 s, memoria 220 → 52 KB.

Las métricas BFS históricas #11323106 (Go: 0,031 s / 292 KB) y #11323254 (Rust: 0,015 s / 52 KB) describen los bytes anteriores a la corrección del signo más explícito. Ambos BFS actuales aceptan + opcional además de - y necesitan nuevos Accepted de los fuentes exactos. La regresión case_064 cubre signos en cantidades, coordenadas e índices. La aprobación cualitativa Rust anterior estaba vinculada al antiguo BFS y queda sin aplicar hasta el Accepted del candidato modificado; la referencia C++ y el enunciado no cambian.

El Go sencillo conservado también convierte ahora tokens de texto habituales con strconv.Atoi para leer cantidades como 0009 en decimal, sin la base inferida por fmt.Fscan al leer enteros. Solo cambia la conversión de entrada; se conserva el DSU claro. Su par anterior #11322323 (0,015 s / 1096 KB) es histórico hasta el Accepted propio del archivo revisado. La regresión case_065 cubre nueve marcas colineales unidas por un segmento.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1966_dsu_geometry.cpp](1966_dsu_geometry.cpp) | G++ 13.2 x64 | dsu, geometry | O((n*m+m*m)*alpha(n)) | AC | 0.015 s | 396 KB | 11321790 |
| [1966_dsu_geometry.go](1966_dsu_geometry.go) | Go 1.14 x64 | dsu, geometry | O((n*m+m*m)*alpha(n)) | AC | 0.015 s | 1092 KB | 11333464 |
| [1966_dsu_geometry.java](1966_dsu_geometry.java) | Java 1.8 | dsu, geometry | O((n*m+m*m)*alpha(n)) | AC | 0.125 s | 2180 KB | 11321976 |
| [1966_dsu_geometry.py](1966_dsu_geometry.py) | Python 3.12 x64 | dsu, geometry | O((n*m+m*m)*alpha(n)) | AC | 0.14 s | 816 KB | 11321971 |
| [1966_dsu_geometry.rs](1966_dsu_geometry.rs) | Rust 1.75 x64 | dsu, geometry | O((n*m+m*m)*alpha(n)) | AC | 0.015 s | 220 KB | 11322324 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1966_dsu_geometry_optimized.py](1966_dsu_geometry_optimized.py) | Python 3.12 x64 | dsu, geometry | O(n*m + m*log(m) + (m*m+n+m)*log(n)) | AC | 0.078 s | 836 KB | 11317361 |
| [1966_dsu_geometry_optimized.rs](1966_dsu_geometry_optimized.rs) \* | Rust 1.75 x64 | dsu, geometry | O(n*m + m*log(m) + (m*m+n+m)*log(n)) | AC | 0.015 s | 224 KB | 11317367 |
| [1966_bfs_geometry.go](1966_bfs_geometry.go) | Go 1.14 x64 | bfs, geometry | O(M(N + M)) | AC | 0.031 s | 280 KB | 11333467 |
| [1966_bfs_geometry.rs](1966_bfs_geometry.rs) \* | Rust 1.75 x64 | bfs, geometry | O(M(N + M)) | AC | 0.015 s | 60 KB | 11333968 |

\* La clasificación numérica Rust es desconocida, no un fallo medido. Se conservan los dos asteriscos. La aprobación cualitativa anterior del BFS Rust no se aplica al analizador modificado hasta obtener nuevo Accepted de sus bytes exactos y revisar el vínculo; no aprobaba por separado el DSU optimizado.

# 1656. El ejército del Reino Lejano

[Timus 1656](https://acm.timus.ru/problem.aspx?space=1&num=1656) · dificultad 206 · constructive

Problema original de Vladimir Yakovlev (idea de Magaz Asanov), del cuarto de final de la subregión oriental del NEERC 2008.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Hay que colocar n² soldados de alturas dadas en un cuadrado de n × n de
modo que en cada fila y cada columna el más alto esté en el medio y las
alturas no crezcan del medio hacia ningún extremo.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

La primera línea contiene entero impar n, 3≤n≤9. Cada una de las n² líneas siguientes da una altura entera entre 170 y 200 inclusive. Se permiten alturas repetidas.

## Salida

El cuadrado, n filas de n alturas. Se acepta cualquier disposición
válida.

## Evaluación

El repositorio usa `judging: checker`: acepta cualquier disposición con multiconjunto exacto e igualdades/desigualdades exigidas por filas y columnas. Divide en exactamente n² tokens enteros solo de dígitos y los agrupa por filas, sin exigir saltos reales. Int admite ceros iniciales, pero la prueba de dígitos rechaza signos más/menos y puntos. Falla salida vacía, extra, incompleta o con alturas cambiadas. Se admiten iguales y espejos no simétricos: cada lado por separado nunca aumenta al alejarse del centro de su fila/columna. Ignora el argumento de referencia. Se muestra una disposición; la muestra publicada queda en 09.

## Ejemplos

### Ejemplo 1

Entrada:

```
3
178
170
177
171
176
172
175
173
174
```

Salida:

```
173 177 172
176 178 175
171 174 170
```

## Solución

Se ordenan las casillas por el par (menor, mayor) de sus distancias a la
fila central y a la columna central, y los soldados más altos van a los
rangos más bajos. En una fila a distancia a del centro, una casilla a
distancia b tiene rango (b, a) mientras b < a y (a, b) desde ahí: de
cualquier modo el rango crece con b, así que a cada lado del medio las
alturas no aumentan hacia fuera. Las columnas, igual por simetría. Las
casillas de igual rango son imágenes especulares y nunca quedan del mismo
lado de una misma línea. `O(n² log n)`; ordenación estable de Go: `O(n² log² n)`.

Detalles a tener en cuenta:

- «no crecer hacia los extremos» permite alturas iguales (prueba 02);
- hay muchas disposiciones válidas, así que un verificador comprueba las
  reglas y el conjunto de alturas.

Se comprueban directamente multiconjunto y todos los pares comparables de celdas de cada rayo exterior de fila/columna, sin reutilizar orden de asignación. Ambas construcciones Python y el checker real se prueban con multiconjuntos pequeños exhaustivos y entradas aleatorias, cubriendo todos los tamaños.

## Soluciones optimizadas

C++ `1656_constructive_optimized.cpp` y Java `1656_constructive_optimized.java` cuentan H=31 alturas y enumeran las mismas claves lexicográficas (cercana,lejana) que el didáctico, no niveles Manhattan. Por clave emiten reflejos de signos y, si difieren distancias, transponen desplazamientos. Omiten signos repetidos en cero y transposición de iguales: cada celda una vez. Claves iguales no ocupan diferentes distancias en un mismo rayo exterior de fila/columna; su orden interno es libre. El puntero de altura baja H veces en total: O(n²+H). C++ tiene int counts[31] y grid[9][9] fijos, 448 bytes de elementos incluso n=3, antes de escalares/stdio. Java usa counts[31], cuadrícula int de n real, cabeceras/E/S/StringBuilder.

Solo Python `1656_constructive_optimized.py` usa niveles Manhattan r=|row-mid|+|column-mid|. Alejarse aumenta r, por lo que consumir alturas descendentes por nivel también vale. Tamaños: 1 con r=0, 4 r con 1≤r≤mid, después 4(n−r). Los prefijos particionan n² alturas. Guarda bytearray n², H recuentos y n offsets; imprime filas sin cuadrícula completa, con una altura por línea de entrada. O(n²+H) tiempo, O(n²+H+n) registros/bytes; no tiene por qué coincidir con C++/Java.

Rust `1656_constructive_sorting.rs` usa (cercana,lejana), pero revisa n² celdas para cada una de O(n²) claves: O(n⁴+H), no emisión directa C++/Java. Arrays fijos de 31 u8 recuentos y 81 u8 celdas: 112 bytes de elementos, más veinte bytes de dígitos y E/S C. Frecuencias≤81 y alturas≤200 caben en u8. Con n≤9 son hasta 15 claves y 1215 pruebas. Se conserva comparación simple. Par bruto Rust 0,031 s / 220 KB→0,001 s / 44 KB intacto.

Go nuevo `1656_constructive_parsing_optimized.go` mantiene orden estable de coordenadas; especializa int/impresión, sin cambiar a Manhattan ni asintótica. A diferencia de fmt didáctico, fastScan retiene entrada completa con ioutil.ReadAll. #11328887: 0,015 s / 980 KB, didáctico #11288581: 0,031 s / 1152 KB. Se conservan comentarios útiles y bases distintas.

- `1656_constructive_optimized.cpp`: 0.001 s / 108 KB; base `1656_constructive.cpp`: 0.001 s / 180 KB; cambio respecto a la base: tiempo -0.0%, memoria -40.0%.
- `1656_constructive_optimized.java`: 0.078 s / 472 KB; base `1656_constructive.java`: 0.156 s / 4188 KB; cambio respecto a la base: tiempo -50.0%, memoria -88.7%.
- `1656_constructive_optimized.py`: 0.109 s / 268 KB; base `1656_constructive.py`: 0.046 s / 436 KB; cambio respecto a la base: tiempo +137.0%, memoria -38.5%.

## Notas por lenguaje

La cobertura actual usa [criterios comunes](../../RATING_CRITERIA.md): solo tiempo estrictamente bajo 1024 KB, referencia exacta pequeña y ticks. No exige primer puesto ni mejora 30%, ni muestra vacía prueba rango. Se conservan Accepted brutos menores de 0,015 s: auditoría eleva nuestro tiempo a 0,015 y excluye rivales más rápidos. La muestra de abajo es política/mediciones históricas, no decisión actual.

Cubren ahora C++ didáctico `1656_constructive.cpp` (también alternativa de conteos); Go `1656_constructive_parsing_optimized.go`; Java `1656_constructive_optimized.java`; CPython didáctico `1656_constructive.py`; Rust didáctico `1656_constructive.rs` (también conteos). Bases Go/Java que fallan métricas se conservan por claridad/corrección, sin copias idénticas. Go tiene un rival exacto #10218734 a 0,015 s / 976 KB: base 0,031 s / 1152 KB cumple tick temporal pero supera 1122,40 KB; nuevo 0,015 s / 980 KB bajo 1024 solo compara tiempo y pasa.

CPython tiene siete rivales exactos: tercero #11125724 a 0,046 s / 1088 KB, límite 0,062 s. Base #11308832 a 0,046 s / 436 KB pasa solo tiempo. PyPy conservado #11309461 a 0,109 s / 268 KB tiene once rivales exactos y ranking ordinario: puesto temporal 12/19 falla diez primeros y 15%, conserva estrella y no cubre Python actualmente. Más tiempo mostrado y menos memoria que base CPython, con intérprete distinto, no comparación controlada del algoritmo. Rust sin rival actual elegible tiene uno Rust 1.58 tras ampliar versiones del mismo lenguaje: ranking ordinario, no referencia exacta pequeña ni muestra vacía. Diez fuentes, comentarios y pares Accepted/compilador/tiempo/memoria intactos.

### Muestra histórica: 1–2 de noviembre de 2026

Las entradas conservan informe antiguo y sus mediciones. Entonces aplicaba diez primeros/15% en ambas para C++ y primer puesto para otros, y llamaba cobertura formal a muestras vacías. Esas reglas y fuentes entonces declaradas obsoletas no sustituyen el mapa actual anterior.

- C++: base didáctica preferida `1656_constructive.cpp`; versión que cubre `1656_constructive.cpp`; puestos tiempo/memoria 1/1, registros de otros autores 48/48.

- Go: base didáctica preferida `1656_constructive.go`; versión que cubre `1656_constructive.go`; puestos tiempo/memoria 1/1, registros de otros autores 0/0.

- Java: base didáctica preferida `1656_constructive.java`; versión que cubre `1656_constructive_optimized.java`; puestos tiempo/memoria 1/1, registros de otros autores 2/2.

- Python/PyPy: base didáctica preferida `1656_constructive.py`; versión que cubre `1656_constructive_optimized.py`; puestos tiempo/memoria 9/2, registros de otros autores 13/13.

- Rust: base didáctica preferida `1656_constructive.rs`; versión que cubre `1656_constructive.rs`; puestos tiempo/memoria 1/1, registros de otros autores 0/0.

## Soluciones

La tabla sencilla incluye las fuentes didácticas preferidas y las alternativas Accepted conservadas. Las notas identifican la base preferida de cada familia.

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1656_constructive.cpp](1656_constructive.cpp) | G++ 13.2 x64 | constructive | O(n² log n) | AC | 0.001 s | 180 KB | 11308831 |
| [1656_constructive.go](1656_constructive.go) | Go 1.14 x64 | constructive | O(n² log² n) | AC | 0.031 s | 1152 KB | 11288581 |
| [1656_constructive.java](1656_constructive.java) | Java 1.8 | constructive | O(n² log n) | AC | 0.156 s | 4188 KB | 11288583 |
| [1656_constructive.py](1656_constructive.py) | Python 3.12 x64 | constructive | O(n² log n) | AC | 0.046 s | 436 KB | 11308832 |
| [1656_constructive.rs](1656_constructive.rs) | Rust 1.75 x64 | constructive | O(n² log n) | AC | 0.031 s | 220 KB | 11308833 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1656_constructive_optimized.cpp](1656_constructive_optimized.cpp) | G++ 13.2 x64 | constructive | O(N^2+H) | AC | 0.001 s | 108 KB | 11308068 |
| [1656_constructive_optimized.java](1656_constructive_optimized.java) | Java 1.8 | constructive | O(N^2+H) | AC | 0.078 s | 472 KB | 11308073 |
| [1656_constructive_optimized.py](1656_constructive_optimized.py) \* | PyPy 3.10 x64 | constructive | O(N^2+H) time, O(N^2+H+N) compact bytes/counts; H31 | AC | 0.109 s | 268 KB | 11309461 |
| [1656_constructive_sorting.rs](1656_constructive_sorting.rs) | Rust 1.75 x64 | constructive, sorting | O(n⁴+H) time; O(n²+H) space | AC | 0.001 s | 44 KB | 11325532 |
| [1656_constructive_parsing_optimized.go](1656_constructive_parsing_optimized.go) | Go 1.14 x64 | constructive, parsing | O(n² log² n) | AC | 0.015 s | 980 KB | 11328887 |

\* Accepted; aún no se alcanza el objetivo de [RATING_CRITERIA.md](../../RATING_CRITERIA.md). Esta versión puede optimizarse más.

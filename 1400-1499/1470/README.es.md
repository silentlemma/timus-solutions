# 1470. OVNI

[Timus 1470](https://acm.timus.ru/problem.aspx?space=1&num=1470) · dificultad 253 · fenwick

Problema original de Dmitry Zhukov, del concurso de la Universidad Estatal de los Urales y la Universidad Técnica Estatal de Oriol en el campus de verano de Petrozavodsk, agosto de 2006.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un cubo de N × N × N sectores unitarios (1 ≤ N ≤ 128, coordenadas de 0
a N − 1) empieza vacío. Los registros llegan uno por línea. «1 x y z K»
cambia en K (−20000 ≤ K ≤ 20000) el número de objetos del sector
(x, y, z); ningún sector baja nunca de cero. «2 x1 y1 z1 x2 y2 z2»
pregunta cuántos objetos hay en la caja x1 ≤ x ≤ x2, y1 ≤ y ≤ y2,
z1 ≤ z ≤ z2. «3» termina la entrada. Hay como mucho 100002 registros.

Límite de tiempo: 2 segundos. Límite de memoria: 64 MB.

## Entrada

N y luego los registros, el último de ellos «3».

## Salida

La respuesta a cada pregunta en su propia línea.

## Evaluación

Se compara toda la salida exactamente tras quitar sólo espacio en blanco final. Espacios iniciales, espacios internos, saltos, capitalización y tokens extra siguen siendo significativos.

## Ejemplos

### Ejemplo 1

Entrada:

```
2
2 1 1 1 1 1 1
1 0 0 0 1
1 0 1 0 3
2 0 0 0 0 0 0
2 0 0 0 0 1 0
1 0 1 0 -2
2 0 0 0 1 1 1
3
```

Salida:

```
0
1
4
2
```

## Solución

Un árbol de Fenwick funciona en cualquier número de dimensiones: la
celda (i, j, w) guarda la suma de un bloque de sectores cuyos índices
terminan en i, j y w y cuyas longitudes son sus bits más bajos. Un
cambio recorre i hacia arriba y, dentro, j y w hacia arriba; una suma
de prefijo sobre [1, x] × [1, y] × [1, z] recorre los tres hacia abajo.
Cada recorrido da como mucho 8 pasos por eje, así que un cambio o suma
de prefijo visita como mucho 8³ celdas. La suma sobre una caja sale de la
inclusión-exclusión en sus ocho esquinas, con las esquinas inferiores
desplazadas en uno. El árbol ocupa (N + 1)³ celdas de 64 bits, unos
17 MB. `O(log³ N)` por registro.

Detalles a tener en cuenta:

- las coordenadas empiezan en 0 y un árbol de Fenwick en 1, así que
  cada índice sube en uno (pruebas 03, 04);
- los objetos de todos los sectores juntos llegan a 2·10⁹ y las sumas
  parciales de la fórmula de las ocho esquinas salen del rango de 32
  bits, así que las sumas son de 64 bits (gen4);
- puede haber preguntas antes de cualquier cambio y un cambio puede
  valer 0 (pruebas 01, 02).

## Soluciones optimizadas

La revisión C++ conserva las celdas planas Fenwick de 32 bits con signo y los totales amplios de inclusión–exclusión. Búferes numéricos de 16 KB sustituyen scanf y printf por respuesta. No cambian rangos, signos ni las cotas de desbordamiento demostradas.

Accepted del fuente exacto (G++ 13.2 x64, #11326644: 0.062 s / 8124 KB); base didáctica `1470_fenwick.cpp`: 0.375 s / 16552 KB. La medición optimizada anterior era 0.359 s / 8144 KB. En la comparación guardada del 20 de noviembre de 2026, el puesto de tiempo es 1/90 y de memoria 1/90; por debajo de 1 MiB la regla evalúa solo el puesto de tiempo.

Se mantiene Fenwick tridimensional con sumas de nodos en 32 bits. Al ser no negativos los sectores, cada nodo queda acotado por la masa legal total, inferior al máximo de 32 bits con signo. Las sumas de prefijos y los términos intermedios de inclusión–exclusión usan aritmética suficientemente ancha. Disminuye la memoria sin cambiar rangos ni signos. Python también procesa cada operación sin retener todos los tokens y respuestas.

- `1470_fenwick_optimized.cpp`: reducción de tiempo +83.47%; reducción de memoria +50.92%; base: `1470_fenwick.cpp`.
- `1470_fenwick_optimized.go`: 0.140 s / 10320 KB; base `1470_fenwick.go`: 0.156 s / 20044 KB; cambio respecto a la base: tiempo -10.3%, memoria -48.5%.
- `1470_fenwick_optimized.java`: 0.187 s / 12064 KB; base `1470_fenwick.java`: 0.281 s / 20908 KB; cambio respecto a la base: tiempo -33.5%, memoria -42.3%.
- `1470_fenwick_optimized.py`: 0.734 s / 16836 KB; base `1470_fenwick.py`: 0.890 s / 61120 KB; cambio respecto a la base: tiempo -17.5%, memoria -72.5%.
- `1470_fenwick_optimized.rs`: 0.046 s / 11476 KB; base `1470_fenwick.rs`: 0.125 s / 19804 KB; cambio respecto a la base: tiempo -63.2%, memoria -42.1%.

## Notas por lenguaje

El árbol ocupa O(N³), pero no es toda la memoria auxiliar de cada fuente. Python sencillo retiene entrada separada, Q respuestas y salida final; Rust sencillo/optimizado retienen I bytes de entrada y O caracteres de salida; Java acumula salida. Añadir O(I+Q+O) donde se retienen esos búferes. Versiones por flujo sólo necesitan búferes acotados además del árbol; Python optimizado procesa un registro y escribe respuestas progresivamente. Inicialización O(N³), después O(log³N) por operación.

Rigen los [criterios comunes](../../RATING_CRITERIA.md), sin regla aparte de primer puesto/mejora del30%; muestra vacía no implica admisión numérica. Memoria se ignora sólo estrictamente bajo1024KB; aquí todos los optimizados exceden ese umbral y requieren ambas métricas.

Comparaciones guardadas optimizadas: tiempo/memoria C++1/90 ambos, Go1/3 ambos en su cohorte registrada, Java1/50 ambos. PyPy tiene cuatro rivales exactos y0.734s/16836KB cumple1.65255s/36298.60KB. Rust tiene dos y0.046s/11476KB cumple0.32315s/20815.00KB. Cohortes exactas pequeñas usan referencia/fluctuación/tick, no alternativa topdiez ordinaria. Se conservan bases y medidas históricas emparejadas.

## Soluciones

La tabla sencilla incluye las fuentes didácticas preferidas y las alternativas Accepted conservadas. Las notas identifican la base preferida de cada familia.

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1470_fenwick.cpp](1470_fenwick.cpp) | G++ 13.2 x64 | fenwick | O(log^3 N) per record | AC | 0.375 s | 16552 KB | 11286549 |
| [1470_fenwick.go](1470_fenwick.go) | Go 1.14 x64 | fenwick | O(log^3 N) per record | AC | 0.156 s | 20044 KB | 11286550 |
| [1470_fenwick.java](1470_fenwick.java) | Java 1.8 | fenwick | O(log^3 N) per record | AC | 0.281 s | 20908 KB | 11286552 |
| [1470_fenwick.py](1470_fenwick.py) | PyPy 3.10 x64 | fenwick | O(log^3 N) per record | AC | 0.890 s | 61120 KB | 11286551 |
| [1470_fenwick.rs](1470_fenwick.rs) | Rust 1.75 x64 | fenwick | O(log^3 N) per record | AC | 0.125 s | 19804 KB | 11286553 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1470_fenwick_optimized.cpp](1470_fenwick_optimized.cpp) | G++ 13.2 x64 | fenwick | O(log^3 N) per operation | AC | 0.062 s | 8124 KB | 11326644 |
| [1470_fenwick_optimized.go](1470_fenwick_optimized.go) | Go 1.14 x64 | fenwick | O(log^3 N) per operation | AC | 0.140 s | 10320 KB | 11308810 |
| [1470_fenwick_optimized.java](1470_fenwick_optimized.java) | Java 1.8 | fenwick | O(log^3 N) per operation | AC | 0.187 s | 12064 KB | 11308811 |
| [1470_fenwick_optimized.py](1470_fenwick_optimized.py) | PyPy 3.10 x64 | fenwick | O(log^3 N) per operation | AC | 0.734 s | 16836 KB | 11308813 |
| [1470_fenwick_optimized.rs](1470_fenwick_optimized.rs) | Rust 1.75 x64 | fenwick | O(log^3 N) per operation | AC | 0.046 s | 11476 KB | 11308812 |

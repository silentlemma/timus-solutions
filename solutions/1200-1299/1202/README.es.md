# 1202. El camino más corto a través de una cadena de rectángulos

[Timus 1202](https://acm.timus.ru/problem.aspx?space=1&num=1202) · dificultad 442 · greedy

Problema original de Leonid Volkov, del Concurso por Equipos de la Universidad Estatal de los Urales, marzo de 2002.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Menos de `10⁵` rectángulos en papel cuadriculado forman una cadena de
izquierda a derecha: el primero tiene la esquina inferior izquierda en
`(0, 0)`, cada uno empieza donde termina horizontalmente el anterior y
cada lado mide de 2 a 100 casillas. Donde dos vecinos se tocan, su borde
común desaparece. Un viajero camina por las líneas de la cuadrícula
desde `(1, 1)` hasta el punto una casilla hacia dentro de la esquina
superior derecha del último rectángulo, no puede andar por ningún borde
de rectángulo y solo pasa de un rectángulo al siguiente por la parte
desaparecida del borde. Hay que hallar la longitud del camino más corto,
o `-1` si no existe.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

La primera línea contiene el entero positivo n, 1 ≤ n < 100000. Cada una de las n siguientes da coordenadas enteras x1 y1 x2 y2 de las esquinas inferior izquierda y superior derecha, cumpliendo la cadena y las longitudes indicadas.

## Salida

La longitud del camino más corto, o `-1`.

## Evaluación

Las pruebas del repositorio comparan exactamente los tokens de salida; los espacios entre tokens no son significativos.

## Ejemplos

### Ejemplo 1

Entrada:

```
4
0 0 3 8
3 4 6 10
6 0 9 8
9 -2 12 3
```

Salida:

```
17
```

## Solución

El camino debe ir de `x = 1` a `x = x2 − 1` del último rectángulo, y
siempre puede hacerlo sin dar ningún paso a la izquierda, así que la
parte horizontal es fija. Entre los rectángulos `i` e `i + 1` el camino
cruza la recta `x = x2ᵢ` a una altura entera estrictamente dentro de
ambos, es decir en `[max(y1) + 1, min(y2) − 1]`; si ese rango está
vacío, no hay camino. Dentro de un rectángulo la altura se puede cambiar
libremente por una línea vertical interior, así que la longitud vertical
es el cambio total de altura entre el inicio, las alturas de cruce
elegidas y la meta.

Para minimizarla, se mueve solo cuando es obligado: se mantiene la altura
actual y en cada borde se lleva al rango permitido. Por inducción, la
forma más barata de estar a altura `h` tras el borde `i` cuesta el total
voraz hasta ahí más `|h − altura voraz|`, así que la elección voraz nunca
es peor. `O(n)`.

Las bases C++/Go/Java procesan un rectángulo cada vez: estado algorítmico O(1) y búferes fijos. Python conserva toda la lista de coordenadas, listas copiadas de rectángulos y otro corte de lista: O(n) objetos más O(I) de entrada/tokens en el pico, con I longitud de entrada. Rust sencillo conserva String, vector de coordenadas y vector de vistas de rectángulos: espacio O(I + n). El trabajo voraz de ambos sigue siendo O(n). Las alternativas en flujo mantienen estado constante y entrada O(B + L), B tamaño de bloque/búfer y L longitud del token mayor, sin lista de todos los rectángulos. Para tokens de coordenadas de anchura fija, no depende de n.

Detalles a tener en cuenta:

- los rectángulos que se tocan en menos de dos unidades, o solo por una
  esquina, no dejan paso alguno;
- los rectángulos pueden extenderse por debajo de cero;
- con un solo rectángulo la respuesta es la distancia de `(1, 1)` a la
  meta, y 0 para un rectángulo de 2×2.

Las respuestas se compararon con una solución escrita aparte en 400
cadenas aleatorias y en todas las pruebas.

## Soluciones optimizadas

La aprobación cualitativa anterior de `1202_greedy_optimized.go` se ha revalidado individualmente frente a `1202_greedy_optimized.cpp` con las restricciones y la regla de comprobación actuales. Ambos hashes de fuentes Accepted siguen iguales y candidato y referencia superaron las pruebas actuales del repositorio. El registro privado guarda el vínculo actualizado al enunciado. Esta evidencia corresponde a ese fuente; no asigna un puesto numérico ni aprueba todas las implementaciones distintas.

`1202_greedy_optimized.py`. Mantiene el ajuste voraz de altura al punto más cercano del solapamiento de rectángulos. Lee cuatro coordenadas por bloques de 4096 bytes, guardando intervalo anterior, altura y recorrido vertical. Elimina lista entera de entrada y lista copiada de rectángulos. Solapamiento vacío da -1; si no, usa límites derecho/superior del último rectángulo como antes. O(n) tiempo, O(B) espacio para tokens acotados y bloque B. Vacía respuesta antes de salir del intérprete.

Comparación histórica del registro PyPy anterior en flujo frente a la base CPython: Frente a `1202_greedy.py`: tiempo 0.328 s → 0.203 s; memoria 39384 KB → 6 920 KB.

C++ y Go mantienen la misma proyección sobre el intervalo de cada borde compartido. Ya bastan el rectángulo anterior, la altura actual y la distancia vertical acumulada; no se añade una lista. C++ sustituye scanf por un lector de 8192 bytes, y Go cambia bufio/fmt por E/S acotada de manejadores estándar. Se analizan signos negativos y se conservan cálculos de 64 bits en los destinos. Un intervalo vacío devuelve −1 inmediatamente. Tiempo O(n), espacio auxiliar acotado. Se conservan las bases. Java reutiliza su base apta; el conjunto rápido actual de Python y Rust usa los archivos en flujo indicados por separado.

Rigen los [criterios compartidos](../../RATING_CRITERIA.md) y la caché de fuentes exactas. Cumplen C++ optimizado, Java sencillo, CPython actual en flujo y Rust en flujo. Las bases C++/Python/Rust siguen didácticas sin estrella al fallar metas numéricas. Bajo 1024 KB solo cuenta tiempo; el par Python actual es CPython 0.421 s / 844 KB. PyPy anterior 0.203 s / 6920 KB es un par histórico separado, sin puesto actual deducido de la muestra vieja 3/15 y 8/15. Con 1–10 rivales exactos se usa referencia y margen de un tic temporal. No hay primer puesto o mejora del 30% separados.

### Nuevas versiones aceptadas

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

`1202_greedy_optimized.py`. Se reutiliza exactamente el código en flujo bajo CPython 3.12 en vez de PyPy. No cambian los rectángulos ni el búfer acotado. La nueva medición tarda más pero usa menos memoria; por debajo de 1024 KB supera el criterio basado solo en tiempo. No se duplica el archivo.

Accepted #11328666 (Python 3.12 x64): **0.421 s / 844 KB**. Comparación archivada: `1202_greedy_optimized.py` (PyPy 3.10 x64) — 0.203 s / 6920 KB (#11325482).

### Nuevas versiones aceptadas

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

`1202_greedy_parsing_optimized.rs`. La cadena de rectángulos se procesa en flujo, guardando solo los adyacentes, la altura de paso y la distancia vertical acumulada. Ajustar la altura solo cuando es necesario conserva el óptimo voraz con estado constante. Se leen tokens con un búfer nativo acotado; los cortos se guardan dentro del objeto y solo los largos reservan espacio extra. La conversión decimal conserva las cotas con signo sin guardar toda la entrada de comandos. Esta alternativa conserva el inicio y cierre habituales de Rust con el mismo estado compacto.

Accepted #11329005 (Rust 1.75 x64): **0.015 s / 188 KB**. Comparación archivada: `1202_greedy.rs` (Rust 1.75 x64) — 0.031 s / 8696 KB (#11283565).

## Notas por lenguaje

Esta revisión solo nombra en `1202_greedy_parsing_optimized.rs` el índice superior y la capacidad existente de 32 bytes para tokens en línea, cumpliendo el linter estructural. Expandir las constantes restaura el texto ejecutable original. La tabla conserva Accepted histórico #11329005 y su par 0.015 s / 188 KB; los bytes actuales requieren nuevo Accepted exacto en el lote posterior. Rust sencillo y todos los comentarios significativos permanecen intactos.

Go carece de rivales en todas sus versiones; ninguna fuente Go tiene ranking numérico conocido. La revisión guardada de Go optimizado asistida por modelo y adjudicación manual de excepciones del lote es una evaluación cualitativa aparte, no prueba independiente individual ni admisión solo por ahorrar memoria. Los bytes candidato/referencia no cambian; el contrato inglés revisado requiere comprobar el vínculo del enunciado en la auditoría final. Se conserva la marca histórica Go sin afirmar fracaso medido. Todas las bases y pares Accepted permanecen.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1202_greedy.cpp](1202_greedy.cpp) | G++ 13.2 x64 | greedy | O(n) | AC | 0.234 s | 132 KB | 11283557 |
| [1202_greedy.go](1202_greedy.go) | Go 1.14 x64 | greedy | O(n) | AC | 0.046 s | 1088 KB | 11283561 |
| [1202_greedy.java](1202_greedy.java) | Java 1.8 | greedy | O(n) | AC | 0.14 s | 540 KB | 11283564 |
| [1202_greedy.py](1202_greedy.py) | Python 3.12 x64 | greedy | O(n) | AC | 0.328 s | 39384 KB | 11283563 |
| [1202_greedy.rs](1202_greedy.rs) | Rust 1.75 x64 | greedy | O(n) | AC | 0.031 s | 8696 KB | 11283565 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1202_greedy_optimized.cpp](1202_greedy_optimized.cpp) | G++ 13.2 x64 | greedy | O(n) | AC | 0.015 s | 88 KB | 11315050 |
| [1202_greedy_optimized.go](1202_greedy_optimized.go) \* | Go 1.14 x64 | greedy | O(n) | AC | 0.046 s | 312 KB | 11315069 |
| [1202_greedy_optimized.py](1202_greedy_optimized.py) | Python 3.12 x64 | greedy | O(n) time; O(B) space | AC | 0.421 s | 844 KB | 11328666 |
| [1202_greedy_parsing_optimized.rs](1202_greedy_parsing_optimized.rs) | Rust 1.75 x64 | greedy, parsing | O(n) time; O(1) state + bounded input buffer | AC | 0.015 s | 196 KB | 11331125 |

\* Marca Go histórica conservada con ranking numérico desconocido; no demuestra incumplimiento del umbral. La revisión cualitativa guardada es aparte y su vínculo con el enunciado revisado requiere comprobación.

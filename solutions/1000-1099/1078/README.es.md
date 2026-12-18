# 1078. La cadena más larga de segmentos anidados uno dentro del siguiente

[Timus 1078](https://acm.timus.ru/problem.aspx?space=1&num=1078) · dificultad 356 · dp

Problema original de Emil Kelevedzhiev, del Torneo de Informática del Festival Matemático de Invierno, Varna 2001.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

`N` segmentos en una recta (`0 < N < 500`) tienen extremos enteros en
`[−10000, 10000]`. Un segmento está dentro de otro si cabe en él y ninguno
de sus extremos coincide con un extremo del otro. Halla la secuencia más
larga de segmentos en la que cada uno está dentro del siguiente, e
imprime su longitud y los números de sus segmentos del más corto al más
largo.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

`N` y luego `N` líneas con los extremos izquierdo y derecho de un
segmento. Los segmentos se numeran del 1 al N en orden de entrada.

## Salida

La longitud de la secuencia y luego los números de sus segmentos.

## Evaluación

Se acepta cualquier secuencia más larga. El comprobador verifica que su
longitud es la mayor posible y que cada segmento listado está
estrictamente dentro del siguiente.

## Ejemplos

### Ejemplo 1

Entrada:

```
4
-2 2
-1 1
-3 3
4 5
```

Salida:

```
3
2 1 3
```

## Solución

«Dentro» significa `L₂ < L₁` y `R₁ < R₂`, así que un segmento dentro de
otro es estrictamente más corto. Ordenados por longitud, los segmentos
forman un orden topológico de la relación de anidamiento, y el camino más
largo en este orden es una programación dinámica sencilla:
`best[i] = 1 + max best[j]` sobre los segmentos más cortos `j` que están
dentro de `i`, y `prev[i]` recuerda la elección. La respuesta termina en
el segmento con el mayor `best`, y siguiendo `prev` se obtiene la cadena
de fuera hacia dentro, así que se imprime al revés. `O(N^2)`.

El DP cuadrático guarda O(N) extremos, índices de orden, longitudes,
padres y cadena reconstruida, sin tabla N×N. Ordenación y corte temporal
de índices de Python usan como máximo O(N). Ordenación/subsecuencia
también guarda O(N) claves, colas y padres. Texto de entrada/salida
retenido añade sus longitudes en bytes cuando corresponda.

Detalles a tener en cuenta:

- los extremos comunes no cuentan: `[0, 1]` no está dentro de `[0, 3]`, y
  los segmentos iguales no están uno dentro del otro;
- un segmento de longitud cero puede estar dentro de otro, y nada puede
  estar dentro de él;
- el orden debe ir del segmento más corto al más largo;
- si un segmento viene con los extremos en el otro orden, las soluciones
  los intercambian, lo que describe el mismo segmento.

El comprobador halla la mayor longitud con una búsqueda memorizada sobre
todos los segmentos y comprueba la cadena listada.

## Soluciones optimizadas

`1078_binary_search_sorting.java`. Sustituye la DP cuadrática de inclusión por ordenación y subsecuencia estrictamente decreciente de extremos derechos. Normaliza extremos, empaqueta izquierdo/derecho/ID en long y ordena claves primitivas. Dentro de iguales izquierdos, derechos crecientes impiden extender una cadena decreciente. Busca tails por binaria y guarda padres para reconstruir desde dentro hacia fuera. N<=500 cabe en nueve bits de ID, coordenadas [-10000,10000]. O(N log N) tiempo, O(N) espacio, entrada/salida de 4096 bytes. binary_search_sorting distingue este algoritmo de las DP legible y optimizada conservadas.

Fuente exacto: Java 1.8 Accepted #11327521: 0.109 s / 428 KB. Puestos guardados del grupo de compilador del 2026-11-20, tiempo y luego memoria: 6/44; 1/44. Admisión estricta usa solo tiempo bajo 1024 KB: diez primeros o 15% superior, empates comparten puesto y corte se redondea arriba. La caché actual confirma admisión temporal y la fila Java por ordenación/subsecuencia sin asterisco; no hay meta separada de primer puesto. La variante anterior conservada tiene su par propio #11324973 (Java 1.8): 0.156 s / 2768 KB; no mezclar métricas ni runtimes. Bases didácticas intactas.

- `1078_binary_search_sorting.java`: 0.109 s / 428 KB; base didáctica conservada `1078_dp.java` (Java 1.8): 0.14 s / 4608 KB.

Go ordena por extremo izquierdo decreciente y busca una subsecuencia estrictamente creciente de extremos derechos. Si hay empate a la izquierda, ordena por extremo derecho decreciente para impedir que ambos entren en la cadena. Rust invierte las dos comparaciones y busca una subsecuencia estrictamente decreciente. Ambas versiones buscan por bisección y guardan predecesores para reconstruir la cadena. Rust usa matrices fijas con extremos e índices de 16 bits, suficientes para las cotas de entrada, y búferes de bytes para entrada y salida.

La caché actual confirma las bases C++/Python/Rust solo por puesto
temporal bajo 1 MiB. Java didáctico y el antiguo DP Java optimizado
fallan su comparación, pero Java por ordenación/subsecuencia cumple
solo por tiempo. Go optimizado cumple la referencia temporal pequeña
del compilador exacto. Rigen los
[criterios compartidos](../../RATING_CRITERIA.md); se reutilizan bases
sin copias iguales y se conservan filas didácticas sin asteriscos.

`1078_dp_optimized.java`. Java conserva el algoritmo y las estructuras descritas para la versión sencilla. Un búfer fijo de bytes y FastInput sustituyen Scanner y su maquinaria de expresiones regulares y configuración regional. Los enteros se analizan directamente; las cadenas siguen decodificándose como UTF-8 cuando se solicitan y los decimales mantienen conversión numérica explícita. La anticipación guarda un token solo cuando hace falta. El algoritmo de salida no cambia. Se elimina el coste del análisis general; la tabla describe el trabajo algorítmico, con lectura lineal en bytes y un búfer acotado.

Frente a `1078_dp.java`: tiempo 0.140 s → 0.156 s; memoria 4608 KB → 2 768 KB.

## Notas por lenguaje

Estas notas describen las implementaciones sencillas.

- Python lee los extremos con cortes con paso y construye `left` y
  `right` con `min` y `max`.
- Rust elige el último segmento con `max_by_key`.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1078_dp.cpp](1078_dp.cpp) | G++ 13.2 x64 | dp | O(N^2) | AC | 0.015 s | 204 KB | 11278988 |
| [1078_dp.go](1078_dp.go) | Go 1.14 x64 | dp | O(N^2) | AC | 0.031 s | 3448 KB | 11278990 |
| [1078_dp.java](1078_dp.java) | Java 1.8 | dp | O(N^2) | AC | 0.140 s | 4608 KB | 11278994 |
| [1078_dp.py](1078_dp.py) | Python 3.12 x64 | dp | O(N^2) | AC | 0.093 s | 888 KB | 11278993 |
| [1078_dp.rs](1078_dp.rs) | Rust 1.75 x64 | dp | O(N^2) | AC | 0.031 s | 292 KB | 11278995 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1078_binary_search_sorting.go](1078_binary_search_sorting.go) | Go 1.14 x64 | binary_search, sorting | O(N log N) | AC | 0.015 s | 964 KB | 11310522 |
| [1078_dp_binary_search.rs](1078_dp_binary_search.rs) | Rust 1.75 x64 | dp, binary_search | O(N log N) | AC | 0.015 s | 196 KB | 11311144 |
| [1078_dp_optimized.java](1078_dp_optimized.java) \* | Java 1.8 | dp | O(N^2) | AC | 0.156 s | 2768 KB | 11324973 |
| [1078_binary_search_sorting.java](1078_binary_search_sorting.java) | Java 1.8 | binary_search, sorting | O(N log N) time; O(N) storage | AC | 0.109 s | 428 KB | 11327521 |

\* Accepted; aún no se alcanza la meta de clasificación. Esta versión admite más optimización.

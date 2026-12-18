# 1018. Conservar las ramas conexas más valiosas de un árbol binario

[Timus 1018](https://acm.timus.ru/problem.aspx?space=1&num=1018) · dificultad 281 · dp, graphs, trees

Problema original del Ural State University Internal Contest '99 #2.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un árbol tiene `N` vértices (`2 ≤ N ≤ 100`) numerados `1..N` con raíz `1`;
cada vértice tiene cero o dos hijos. Cada una de las `N - 1` aristas (ramas)
lleva entre 0 y 30 000 manzanas. Conserva exactamente `Q` ramas
(`1 ≤ Q ≤ N - 1`) de modo que sigan conectadas a la raíz —una rama quitada
se lleva todo lo que hay por encima— y el número de manzanas en las ramas
conservadas sea máximo. Imprime ese número.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

`N` y `Q`, y luego `N - 1` líneas `a b c`: una rama entre los vértices `a`
y `b` (en cualquier orden) con `c` manzanas.

## Salida

El mayor número de manzanas.

## Evaluación

Se comparan los tokens exactos; los espacios no afectan.

- `1018_dp_graphs.java` (Java 1.8): 12 pruebas del repositorio; 514 comparaciones adicionales de fuente exacta.

- `1018_dp_graphs.py` (PyPy 3.10 x64): 12 pruebas del repositorio.

## Ejemplos

### Ejemplo 1

Entrada:

```
7 3
1 2 1
1 3 5
2 4 9
2 5 9
3 6 2
3 7 3
```

Salida:

```
19
```

### Ejemplo 2

Entrada:

```
3 1
2 1 30000
1 3 0
```

Salida:

```
30000
```

## Solución

Las ramas conservadas forman un subárbol que contiene la raíz. Se enraíza el
árbol en 1 (la entrada da las aristas en dirección arbitraria) y se calcula,
para cada vértice `v`, la tabla `best_v[k]`: el máximo de manzanas en `k`
ramas conservadas en el subárbol de `v` y conectadas a `v`.

**Mochila en árbol.** Se empieza con `best = [0]` (nada conservado). Para
cada hijo `c` de `v` con `w` manzanas en la arista `v–c`: conservar `j ≥ 1`
ramas de ese lado significa conservar la propia arista y `j - 1` ramas bajo
`c`, lo que vale `w + best_c[j - 1]`. Se combina con la tabla actual como en
una mochila:

`new[i + j] = max(new[i + j], best[i] + (j = 0 ? 0 : w + best_c[j - 1]))`.

La respuesta es `best_1[Q]`. Cortando cada tabla a `Q + 1` entradas, las
combinaciones cuestan en total `O(N · Q^2)`, como mucho unos `10^6` pasos;
con tablas del tamaño del subárbol es incluso `O(N^2)`.

Una cota conservadora del espacio auxiliar es `O(N*(Q + 1))` palabras
para vectores DP/mezcla vivos en la recursión, incluida adyacencia y pila
`O(N)`. Python y Rust leen toda la entrada, añadiendo `O(I)` bytes para
su preparación, con `I` igual a la longitud de entrada. La cota DP cuenta
datos de trabajo alcanzables, no todas las mezclas asignadas durante la ejecución.

Por qué se mantiene la conexión: una rama bajo `c` solo se cuenta junto con
la arista `v–c` (el caso `j ≥ 1`), así que ninguna rama conservada queda en
el aire.

Detalles a tener en cuenta:

- cada vértice del árbol de entrada debe tener cero o dos hijos, así que el
  árbol válido más pequeño tiene tres vértices; se permite conservar una sola
  rama (prueba 02);
- una arista puede venir como «hijo padre»: construye una lista de
  adyacencia no dirigida y enraízala con una DFS desde 1;
- elegir con voracidad la rama disponible más pesada falla: una rama ligera
  puede llevar a otras pesadas.

## Soluciones optimizadas

`1018_dp_graphs_optimized.java`. Conserva DP de preorden saltando subárboles con menor dimensión de aristas conservadas/eliminadas. Atajos exactos: cero aristas o peso total cero dan cero; todas dan total; una toca raíz; dos son dos hijos o cadena raíz-hijo-nieto; quitar solo una exige hoja no raíz. Pesos no negativos justifican casos. Resto usa DP intacta. Peor caso O(N(1+min(Q,N−1−Q))) tiempo/espacio; entrada/adyacencia O(N) incluso con atajo. Conserva DP anterior.

Fuente exacto: Java 1.8 Accepted #11327749: 0.078 s / 432 KB. Puestos guardados del grupo de compilador del 2026-11-20, tiempo y luego memoria: 1/74; 1/74. Admisión estricta usa solo tiempo bajo 1024 KB: diez primeros o 15% superior, empates comparten puesto y corte se redondea arriba. Ambas son primeras, sin asterisco. La variante anterior conservada tiene su par propio #11309309 (Java 1.8): 0.125 s / 368 KB; no mezclar métricas ni runtimes. Bases didácticas intactas.

- `1018_dp_graphs_optimized.java`: 0.078 s / 432 KB; base didáctica conservada `1018_dp_trees.java` (Java 1.8): 0.14 s / 1912 KB.

`1018_dp_trees_optimized.rs`. Conserva mochila de árbol para Q ramas conectadas a raíz. Fusiona hijo en orden descendente del total, preservando estados menores sin segundo vector. Aristas en estrella directa sustituyen vectores anidados; vértices u8, enlaces i16 y totales i32 seguros para N≤100 y 99·30000 manzanas. Cota conservadora O(NQ²) tiempo, O(NQ+N) memoria viva con vectores recursivos.

Frente a `1018_dp_trees.rs`: tiempo 0.015 s → 0.015 s; memoria 260 KB → 76 KB.

Se conserva la mochila sobre subárboles. El preorden convierte cada vértice no raíz y sus descendientes en[pos,end), con los pesos de sus aristas entrantes. Para maximizar aristas conservadas, tomar la actual avanza una posición; descartarla salta todo el subárbol. Para minimizar eliminadas, conservar cuesta cero eliminaciones, o se quita el intervalo completo con suma prefija. Saltar un ancestro salta sus descendientes: todo estado alcanzado ya conserva sus ancestros. Con K=min(Q,N-1-Q), maximizar Q conservadas o minimizar la pérdida complementaria y restarla del total. Dos transiciones por celda dan O(N(1+K)) tiempo/espacio incluida preparación; conservar todas devuelve directamente la suma. Python usa listas nativas de enteros del PyPy indicado.

- `1018_dp_graphs.java`: 0.125 s / 368 KB; base `1018_dp_trees.java`: 0.140 s / 1912 KB; cambio respecto a la base: tiempo -10.7%, memoria -80.8%.
- `1018_dp_graphs.py`: 0.125 s / 408 KB; base `1018_dp_trees.py`: 0.078 s / 596 KB; cambio respecto a la base: tiempo +60.3%, memoria -31.5%.

### Nuevas versiones aceptadas

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

`1018_dp_trees_parsing_optimized.go`. Se especializan la conversión de tokens y la salida numérica para los tipos usados, eliminando ramas generales innecesarias y conservando algoritmo y comentarios.

Accepted #11328891 (Go 1.14 x64): **0.015 s / 996 KB**. Comparación archivada: `1018_dp_trees.go` (Go 1.14 x64) — 0.031 s / 1152 KB (#11278201).

## Notas por lenguaje

Las notas conservan instantáneas históricas del 1–2 de noviembre de 2026.
La admisión vigente de todas las familias sigue los
[criterios compartidos](../../RATING_CRITERIA.md): diez primeros o 15% superior,
sustituidos por la comparación del compilador exacto con 1–10 rivales;
solo tiempo bajo 1024 KB. No existe una meta independiente de primer puesto.
Una muestra vacía no demuestra clasificación numérica y necesita una revisión
de algoritmo registrada, no cobertura automática.

Las viñetas históricas indican fuentes elegidas entonces, no la admisión
vigente. En la auditoría actual en caché, Java queda cubierto por
`1018_dp_graphs_optimized.java`; el antiguo `1018_dp_graphs.java` no cumple
la meta temporal actual. C++, Go, Python y Rust ya tienen bases didácticas
que cumplen. Se conservan esas fuentes y las alternativas Accepted distintas.

Los filtros históricos de esas instantáneas incluían ID mínimo 10770000
fuera de C++ y las primeras 1000 filas para memoria C++. No son reglas de
admisión vigentes ni filtros de calendario exactos. La auditoría actual usa
el grupo de compiladores registrado y el respaldo del mismo lenguaje,
excluye nuestros envíos y tiempos rivales inferiores a 0.015 s, y aplica
el mínimo temporal solo a nuestro tiempo. Conserva las mediciones
históricas pareadas.

- C++: base didáctica preferida `1018_dp_trees.cpp`; fuente que cubre `1018_dp_trees.cpp`; puestos tiempo/memoria 1/1, registros de otros autores 126/126.

- Go: base didáctica preferida `1018_dp_trees.go`; fuente que cubre `1018_dp_trees.go`; sin puesto numérico en la muestra histórica vacía, registros de otros autores 0/0.

- Java: base didáctica preferida `1018_dp_trees.java`; fuente que cubre `1018_dp_graphs.java`; puestos tiempo/memoria 4/1, registros de otros autores 4/4.

- Python/PyPy: base didáctica preferida `1018_dp_trees.py`; fuente que cubre `1018_dp_graphs.py`; puestos tiempo/memoria 11/1, registros de otros autores 13/13.

- Rust: base didáctica preferida `1018_dp_trees.rs`; fuente que cubre `1018_dp_trees.rs`; sin puesto numérico en la muestra histórica vacía, registros de otros autores 0/0.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1018_dp_trees.cpp](1018_dp_trees.cpp) | G++ 13.2 x64 | dp, trees | O(N · Q^2) | AC | 0.015 s | 212 KB | 11278199 |
| [1018_dp_trees.go](1018_dp_trees.go) | Go 1.14 x64 | dp, trees | O(N · Q^2) | AC | 0.031 s | 1152 KB | 11278201 |
| [1018_dp_trees.java](1018_dp_trees.java) | Java 1.8 | dp, trees | O(N · Q^2) | AC | 0.140 s | 1912 KB | 11278206 |
| [1018_dp_trees.py](1018_dp_trees.py) | Python 3.12 x64 | dp, trees | O(N · Q^2) | AC | 0.078 s | 596 KB | 11278203 |
| [1018_dp_trees.rs](1018_dp_trees.rs) | Rust 1.75 x64 | dp, trees | O(N · Q^2) | AC | 0.015 s | 260 KB | 11278211 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1018_dp_graphs.java](1018_dp_graphs.java) \* | Java 1.8 | dp, graphs | O(N(1+min(Q,N-1-Q))) time and space | AC | 0.125 s | 368 KB | 11309309 |
| [1018_dp_graphs_optimized.java](1018_dp_graphs_optimized.java) | Java 1.8 | dp, graphs | O(N(1+min(Q,N-1-Q))) time and space | AC | 0.078 s | 432 KB | 11327749 |
| [1018_dp_graphs.py](1018_dp_graphs.py) | PyPy 3.10 x64 | dp, graphs | O(N(1+min(Q,N-1-Q))) time and space | AC | 0.125 s | 408 KB | 11309731 |
| [1018_dp_trees_optimized.rs](1018_dp_trees_optimized.rs) | Rust 1.75 x64 | dp, trees | O(NQ²) time; O(NQ+N) space | AC | 0.015 s | 76 KB | 11325538 |
| [1018_dp_trees_parsing_optimized.go](1018_dp_trees_parsing_optimized.go) | Go 1.14 x64 | dp, trees, parsing | O(N · Q^2) | AC | 0.015 s | 996 KB | 11328891 |

\* Accepted; aún no se alcanza el objetivo de [RATING_CRITERIA.md](../../RATING_CRITERIA.md). Esta versión puede optimizarse más.

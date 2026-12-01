# 1242. Sospechosos de ser el hombre lobo en una aldea de parientes

[Timus 1242](https://acm.timus.ru/problem.aspx?space=1&num=1242) · dificultad 175 · graphs

Problema original de Leonid Volkov, del Concurso Individual de la Universidad Estatal de los Urales, 1 de marzo de 2003.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Una aldea tiene N habitantes (1 < N ≤ 1000), y de algunos se sabe quiénes
son sus padres (como mucho dos cada uno, sin ciclos). Entre ellos vive un
hombre lobo, que nunca ataca a sus antepasados ni a sus descendientes.
Dada la lista de víctimas, hay que imprimir en orden creciente a todos los
que pueden ser el hombre lobo, o 0 si no puede serlo nadie.

Cada línea ancestral es completa dentro de la aldea: si un antepasado de esa línea también vive allí, el antepasado inmediato de esa línea vive allí. Así los enlaces entre padres residentes describen la ascendencia residente, sin inferir generaciones intermedias ausentes.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

Entero `2 ≤ N ≤ 1000`, habitantes numerados `1..N`. Siguen cero o más líneas `hijo padre`, ambos en ese rango. Datos válidos: como máximo dos padres distintos por persona y sin ciclos. Una línea `BLOOD` termina las relaciones; después viene un número de víctima por línea hasta EOF. La lista puede estar vacía; no se da otro límite de registros de víctimas ni prohibición explícita de números repetidos.

## Salida

Los posibles hombres lobo en orden creciente, o 0.

## Evaluación

Las pruebas del repositorio comparan exactamente los tokens de salida; los espacios entre tokens no son significativos.

## Ejemplos

### Ejemplo 1

Entrada:

```
7
1 2
3 2
4 3
5 6
BLOOD
3
```

Salida:

```
1 5 6 7
```

### Ejemplo 2

Entrada:

```
4
1 2
2 3
3 4
BLOOD
2
```

Salida:

```
0
```

## Solución

Basta una víctima para descartar a alguien: a la propia víctima, a
cualquier antepasado de una víctima (la víctima sería descendiente del
hombre lobo) y a cualquier descendiente de una víctima (la víctima sería
su antepasado). Todos los demás son compatibles con cada ataque.

Se buscan por separado padres hacia arriba e hijos hacia abajo desde las víctimas, uniendo lo alcanzado, sin mezclar direcciones en una componente. Sean M registros de relaciones, V registros de víctimas, I bytes de entrada y Q caracteres de salida. Las bases descubren cada vértice por enlaces como máximo una vez por dirección, pero las entradas iniciales pueden volver a recorrer adyacencias. T suma longitudes de adyacencia padre/hijo sobre todos los registros de víctimas, incluidas repeticiones. Tiempo total O(I+N+M+T), con V leído dentro de I. Para víctimas distintas T≤2M y queda O(I+N+M); con registros repetidos no se puede omitir T. Grafos y recorridos ocupan O(N+M+V) entradas. C++/Go añaden búferes acotados; Python/Java/Rust retienen toda la entrada o tokens O(I) y salida O(Q), total O(I+N+M+V+Q). Caso 06 repite una víctima de grado alto sin cambiar la respuesta.

Detalles a tener en cuenta:

- una víctima también puede ser antepasado o descendiente de otra víctima,
  por lo que su entrada inicial en la pila puede procesarse de nuevo (prueba 02);
- los parientes que no son antepasados ni descendientes, como primos o
  hermanos, siguen siendo sospechosos (prueba 05);
- la lista de víctimas puede estar vacía, y entonces todos son
  sospechosos;
- una sola línea de 1000 generaciones necesita una pila explícita en vez
  de una recursión profunda.

## Soluciones optimizadas

`1242_graphs_optimized.rs` mantiene búsquedas independientes y listas forward-star con IDs u16. Lee en flujo mediante C I/O e imprime números directamente, sin guardar toda la entrada/tokens/salida. Pero conserva los V registros de víctimas y apila cada registro inicial; marcar seen antes no deduplica repeticiones. Tiempo O(I+N+M+T), espacio O(N+M+V) más E/S acotada. Con víctimas distintas se recupera O(I+N+M) / O(N+M). Se conservan fuente y versión docente.

Frente a `1242_graphs.rs`: tiempo 0.031 s → 0.015 s; memoria 312 KB → 96 KB.

La solución optimizada en Java lee las palabras byte a byte en bloques
de 4 KB en lugar de juntar toda la entrada en un `StringBuilder`, y
guarda los enlaces a los padres y a los hijos como dos listas enlazadas
de aristas en arreglos `int`, con sitio para `2N` aristas porque cada
uno tiene como mucho dos padres, que se duplica si las líneas repetidas
lo llenan, en lugar de listas de `Integer` empaquetados. Las víctimas se
marcan como vistas antes de entrar en la pila, así que cada persona se
apila como mucho una vez y la pila tiene `N` elementos:
{1242_graphs_optimized.java}.

Python rápido usa bitsets enteros para adyacencia y visitados, con cierres independientes arriba/abajo. Con B=ceil(N/W) palabras por máscara, acumulación de entrada y recorridos cuestan O(I+(N+M+V)·B): incluso registros repetidos realizan operaciones de bits, aunque la máscara final deduplica. Máscaras de grafo ocupan O(N·B) palabras; lector por líneas retiene la línea H y cadenas de respuesta O(Q) caracteres. Estos búferes cuentan en el espacio total; no es un programa de espacio escalar. Se mantiene el recorrido por listas como versión sencilla.

{1242_graphs_bitmask.py}.

Se conservan pares Accepted ligados al fuente: Python base 0.078 s / 912 KB y bitset 0.062 s / 628 KB (#11307446). La afirmación de objetivo en 2026-10-31 es histórica; la caché actual admite ambos solo por tiempo.

### Mejora medida

Los porcentajes siguientes son observaciones de pares Accepted, no una regla de mejora del 30%. Las ocho versiones pasan los [criterios compartidos](../../RATING_CRITERIA.md). C++, ambos Python y ambos Rust solo exigen tiempo por debajo de 1024 KB; Rust amplía a todos los compiladores del lenguaje. Go 1120 KB compara ambas métricas con su único rival exacto. Java base 1100 KB pasa ambas clasificaciones ordinarias; rápido 732 KB solo exige tiempo. Se conservan bases significativas, variantes distintas y pares de medidas originales.

- `1242_graphs_optimized.java`: reducción de tiempo +0.00%; reducción de
  memoria +33.45%; base: `1242_graphs.java`.

- `1242_graphs_bitmask.py`: reducción de tiempo +20.51%; reducción de
  memoria +31.14%; base: `1242_graphs.py`.

## Notas por lenguaje

C++/Go analizan palabras en flujo; Python/Rust sencillos retienen toda la entrada y tokens/extremos/víctimas, Java sencillo guarda toda la entrada antes de tokenizar. Java optimizado lee bloques de 4096 bytes, deduplica víctimas en array booleano y usa listas forward-star: O(I+N+M) tiempo y O(N+M+Q) espacio con StringBuilder de salida. Rust optimizado conserva vector de víctimas; las máscaras Python acumulan cada registro y deduplican el conjunto. Bases Go/Rust ya admitidas, sin copias rápidas idénticas.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1242_graphs.cpp](1242_graphs.cpp) | G++ 13.2 x64 | graphs | O(I + N + M + T) | AC | 0.015 s | 232 KB | 11283878 |
| [1242_graphs.go](1242_graphs.go) | Go 1.14 x64 | graphs | O(I + N + M + T) | AC | 0.015 s | 1120 KB | 11283881 |
| [1242_graphs.java](1242_graphs.java) | Java 1.8 | graphs | O(I + N + M + T) | AC | 0.093 s | 1100 KB | 11283893 |
| [1242_graphs.py](1242_graphs.py) | Python 3.12 x64 | graphs | O(I + N + M + T) | AC | 0.078 s | 912 KB | 11283888 |
| [1242_graphs.rs](1242_graphs.rs) | Rust 1.75 x64 | graphs | O(I + N + M + T) | AC | 0.031 s | 312 KB | 11283897 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1242_graphs_optimized.java](1242_graphs_optimized.java) | Java 1.8 | graphs | O(I + N + M) | AC | 0.093 s | 732 KB | 11307268 |
| [1242_graphs_bitmask.py](1242_graphs_bitmask.py) | Python 3.12 x64 | graphs, bitmask | O(I + (N + M + V) · B) | AC | 0.062 s | 628 KB | 11307446 |
| [1242_graphs_optimized.rs](1242_graphs_optimized.rs) | Rust 1.75 x64 | graphs | O(I + N + M + T) | AC | 0.015 s | 96 KB | 11325526 |

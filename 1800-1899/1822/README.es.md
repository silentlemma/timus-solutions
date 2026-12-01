# 1822. La guerra de Hugo II

[Timus 1822](https://acm.timus.ru/problem.aspx?space=1&num=1822) · dificultad 686 · binary_search

Problema original de Kirill Butin, del XII Concurso Individual Abierto de la Universidad Estatal de los Urales, 19 de marzo de 2011.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Los nobles de un reino forman un árbol bajo el rey, el noble 1. Una
orden con un número x baja desde el rey. Un noble sin vasallos reúne
sus tropas enseguida, en tᵢ días. Un noble con vasallos espera a que
estén listos al menos el x% de sus vasallos directos y luego reúne
tropas en tᵢ días. El rey parte en cuanto está listo al menos el x% de
sus vasallos directos. Hallar el mayor x con el que el rey parte en no
más de t días.

Límite de tiempo: 0.5 segundos. Límite de memoria: 64 MB.

## Entrada

n y t (1 ≤ n ≤ 10⁴, 0 ≤ t ≤ 10⁶), seguidos por n−1 líneas para los nobles 2 a n. La línea i da el padre pᵢ (1 ≤ pᵢ ≤ n) y el tiempo propio tᵢ (0 ≤ tᵢ ≤ 100). Los padres forman un árbol con raíz 1; el padre puede tener mayor número que el hijo. El rey no añade demora propia. Se busca un porcentaje entre 0 y 100.

## Salida

El mayor x, con error absoluto de como mucho 10⁻⁴.

## Evaluación

El juez pide error absoluto≤10⁻⁴. Las pruebas locales usan float:1e-6: exactamente un token numérico finito y |real−esperado| ≤ 10⁻⁶·max(1,|esperado|), otra comparación mixta absoluta/relativa. Se rechazan NaN, infinitos y tokens extra. El espacio en blanco puede variar; la notación decimal usa punto y no coma. El analizador numérico local también admite notación científica.

## Ejemplos

### Ejemplo 1

Entrada:

```
7 4
1 1
1 2
1 5
2 1
2 2
2 5
```

Salida:

```
66.66666667
```

## Solución

Sea q=x/100. Para q=a/b fijo, un nodo con c hijos espera a ceil(a·c/b) de ellos. Si son cero, no espera; si no, toma ese estadístico de orden de los días de preparación y suma su demora. El orden inverso de un recorrido desde el rey admite etiquetas arbitrarias. La demora propia del rey es cero. Aumentar q nunca acelera a nadie, así que las proporciones factibles de la raíz forman un intervalo cerrado desde cero.

El máximo pertenece a m/c, 0≤m≤c, para grados positivos c; si solo está el rey es 1. Reunir fracciones una vez por cada c distinto, ordenarlas y buscar en binario la última factible, con cuotas enteras exactas. Los grados positivos distintos suman≤n−1, por lo que hay≤2(n−1) candidatos, incluidos duplicados. C++/Go/Java/Rust ordenan por productos cruzados; Python básico usa float pero conserva numerador/denominador exactos. Los denominadores≤9999 separan fracciones distintas al menos 1/9999², muy por encima del redondeo `binary64` en[0, 1].

Ordenar todos los tiempos de hijos cuesta O(n log n) por comprobación y O(n log² n) total. C++ usa nth_element y Rust select_nth_unstable para seleccionar solo el estadístico necesario. Aristas, recorrido, fracciones, días y listas de trabajo ocupan O(n) auxiliar. Ambos Python y ambos Rust retienen además entrada completa O(I); los demás leen incrementalmente. En formato normal acotado I=O(n). El recorrido es iterativo incluso para una cadena de 10000 nodos.

En el ejemplo propio, q=2/3 hace que el nodo 2 espere dos días de preparación entre 1, 2, 5 y añada su día: queda listo en el día 3. El rey espera dos entre 3, 2, 5 y sale el día 3≤4. Por encima de 2/3, el nodo 2 requiere los tres y queda listo el día 6; el rey también necesita los tres y sale el día 6>4. Respuesta x=200/3, impresa como 66.66666667.

Redondear 100·a/b a ocho decimales con enteros, mitad hacia arriba: error≤5·10⁻⁹. Productos cruzados≤9999²<2³¹, demora de camino≤999900, salida escalada dentro de 64 bits con signo. Con cuota cero el rey sale inmediatamente; el límite cero de un subárbol tardío significa que no admite proporción POSITIVA, no que termine a tiempo para cuota cero. Sin hijos el rey permite 100%.

## Soluciones optimizadas

La DP elimina la búsqueda binaria. Primero acumula s[v], suma del camino desde el rey incluida la demora de v. F[v] es la mayor proporción de una orden positiva bajo el plazo global; cero significa ninguna proporción positiva. Si s[v]>t, F[v]=0; una hoja a tiempo tiene F[v]=1. En un nodo interno a tiempo con c hijos, ordenar b₁≥…≥b_c:

`F[v] = max_{1 <= r <= c} min(b_r, r/c).`

q≤b_r garantiza al menos r hijos compatibles y q≤r/c una cuota de como máximo r. Recíprocamente cualquier q factible satisface una de esas cotas. r/c crece y b_r decrece. En el primer r con r/c≥b_r, el máximo es max(b_r,(r−1)/c); el código elige por productos cruzados y termina, incluidos empates. Trabajo total O(Σ c log c)⊆O(n log n), memoria de árbol/límites/trabajo O(n), más entrada retenida.

Python usa listas de hijos y tuplas numerador/denominador, ordenadas por float; records es un iterador compartido consumido por pares con zip(records, records). Go usa enlaces head/sibling, días y fracciones `int32`, con comparación exacta. Rust usa enlaces/índices `u16` (cero es centinela), días/fracciones `u32` y ordenación inestable exacta, reteniendo también el String de entrada. n≤10000 garantiza índices dentro de `u16` y productos dentro de `u32`/`int32`.

Java usa arreglos primitivos head/sibling/days/order y claves long empaquetadas, sin objetos de fracción/comparador. La clave guarda floor(2³²·a/b), luego 14 bits del numerador y 14 del denominador. Ambos≤9999; fracciones distintas distan más de 2⁻³², así que sus claves altas preservan el orden. Racionales iguales pueden diferir en campos bajos sin cambiar la recurrencia. Los valores son positivos y menores que 2⁶¹; se reutiliza el arreglo long de trabajo.

Pares seleccionados intactos: Python 0.125 s/4116 KB→0.109 s/3356 KB; Rust 0.015 s/1368 KB→0.062 s/552 KB; Go 0.031 s/3820 KB→0.031 s/1608 KB; Java 0.156 s/6636 KB→0.093 s/808 KB. Rust cambia tiempo por memoria; Go empata en tiempo mostrado. La mejora asintótica no demuestra que cada ejecución del juez sea más rápida. Se conservan todos los básicos.

## Notas por lenguaje

Rigen los [criterios de clasificación](../../RATING_CRITERIA.md): solo tiempo bajo 1024 KB, diez primeros o 15% superior y referencia/tic para pocos rivales del compilador exacto. C++ básico ya cumple, sin duplicado tree-DP.

Java básico guarda hijos en rangos contiguos start/kids y asigna ready/tiempos en cada comprobación. Java compacto usa head/sibling y racionales empaquetados. C++/Go/Java leen incrementalmente; ambos Python y ambos Rust retienen entrada/tokens en el pico. El árbol ocupa espacio lineal.

El test 10 solo comprueba el extremo 100% del rey solo; el runner normal no fuerza configuración rusa. Java básico ya usa Locale.US y partes enteras en `%d.%08d`: el punto es literal, no formato decimal de coma flotante. Java compacto concatena el punto explícitamente. La afirmación anterior de que este test revelaba una coma rusa no estaba demostrada.

Go carece de rivales elegibles incluso con otras versiones del mismo lenguaje; su clasificación numérica es desconocida. Una revisión individual ligada al fuente cierra la cobertura cualitativa. Se conserva el marcador histórico: la aprobación cualitativa no asigna un puesto ni cambia marcadores automáticamente. No se afirma un nuevo Accepted ni nuevas métricas.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1822_binary_search.cpp](1822_binary_search.cpp) | G++ 13.2 x64 | binary_search | O(n log^2 n) | AC | 0.031 s | 552 KB | 11321968 |
| [1822_binary_search.go](1822_binary_search.go) | Go 1.14 x64 | binary_search | O(n log^2 n) | AC | 0.031 s | 3820 KB | 11322431 |
| [1822_binary_search.java](1822_binary_search.java) | Java 1.8 | binary_search | O(n log^2 n) | AC | 0.156 s | 6636 KB | 11321961 |
| [1822_binary_search.py](1822_binary_search.py) | Python 3.12 x64 | binary_search | O(n log^2 n) | AC | 0.125 s | 4116 KB | 11322432 |
| [1822_binary_search.rs](1822_binary_search.rs) | Rust 1.75 x64 | binary_search | O(n log^2 n) | AC | 0.015 s | 1368 KB | 11321962 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1822_trees_dp.py](1822_trees_dp.py) | Python 3.12 x64 | trees, dp | O(n log n) | AC | 0.109 s | 3356 KB | 11318642 |
| [1822_trees_dp.rs](1822_trees_dp.rs) | Rust 1.75 x64 | trees, dp | O(n log n) | AC | 0.062 s | 552 KB | 11318846 |
| [1822_trees_dp.go](1822_trees_dp.go) \* | Go 1.14 x64 | trees, dp | O(n log n) | AC | 0.031 s | 1608 KB | 11321995 |
| [1822_trees_dp.java](1822_trees_dp.java) | Java 1.8 | trees, dp | O(n log n) | AC | 0.093 s | 808 KB | 11321996 |

\* Accepted; marcador histórico Go conservado: no hay rivales elegibles para establecer el puesto numérico. Una revisión individual del algoritmo cierra la cobertura cualitativa.

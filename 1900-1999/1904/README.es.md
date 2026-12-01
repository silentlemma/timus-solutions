# 1904. Reversing Absolute Folds

[Timus 1904](https://acm.timus.ru/problem.aspx?space=1&num=1904) · difficulty 478 · math, sorting

Original problem by Alexander Ipatov, from Ural Championship 2012.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Verificación actual del código fuente.** Las tablas actuales vinculan los archivos revisados con envíos Accepted cuyo código está verificado. Las notas anteriores sobre envíos pendientes o filas históricas describen el estado previo al reenvío; sus afirmaciones de espera de Accepted quedan sustituidas por esta verificación. El tiempo y la memoria de cada fila actual proceden de su único envío indicado. Las versiones sencillas separadas se conservan por claridad y no son objetivos de optimización.

## Tarea

Para una entrada real x, aplica k operaciones en orden, reemplazando el
valor actual y por |y−aᵢ|. Describe todas las entradas cuyo resultado final
es como máximo 1 mediante intervalos cerrados, ordenados y disjuntos,
con extremos enteros. x puede ser negativo. Límites: 1 segundo y 64 MB.

## Entrada

Primero k, con 1 ≤ k ≤ 10. Después k referencias enteras a₁,…,aₖ en
orden de procesamiento, con −1000 ≤ aᵢ ≤ 1000.

## Salida

El número de intervalos, seguido de un par l ≤ r por línea en orden
creciente. Se permiten puntos aislados; imprime 0 para el conjunto vacío.
Incluye los extremos cuyo valor final es exactamente 1.

## Evaluación

El modo `tokens` compara exactamente las componentes conexas ordenadas.
Los intervalos solapados o que comparten extremo se fusionan.

## Ejemplos

```
4
-2 6 2 1
```

```
2
-12 -4
0 8
```

## Solución

Invierte las operaciones desde el rango final aceptado [0,1]. Si una
salida debe estar en [l,r], elimina el intervalo si r < 0; de lo contrario,
recorta l a max(l,0), pues un valor absoluto no es negativo.
La preimagen completa de `z = |y−a|` es

`[a−r, a−l] ∪ [a+l, a+r]`.

Genera ambas ramas para cada intervalo, ordena y fusiona intersecciones,
incluidos extremos compartidos. Repite para aₖ,aₖ₋₁,…,a₁. Cada salida
invertida es no negativa, por lo que ese recorte es necesario. Tras la
última inversión conserva las entradas originales negativas: no recortes
el conjunto final a valores no negativos.

El invariante afirma que la unión actual contiene exactamente los valores
que pasan el sufijo ya invertido. Las dos ramas reflejadas son todas las
soluciones de una restricción absoluta. Intersectar la salida con [0,∞)
solo elimina imposibles; ordenar y fusionar conserva la unión. Por inducción,
al invertir toda la cadena se obtienen exactamente las entradas buscadas.

Referencias y extremos iniciales son enteros. Trasladar, reflejar, recortar
en cero y unir mantiene extremos enteros. Toda entrada válida cumple
`|x| ≤ 1 + Σ|aᵢ| ≤ 10001`, por lo que bastan enteros de 32 bits con signo.

Cada paso como máximo duplica los intervalos. Hay a lo sumo `2^k`
candidatos; al ordenar cada nivel, el tiempo es `O(k·2^k)` y el espacio
`O(2^k)`. k ≤ 10 es pequeño. Una unión vacía permanece vacía.

En el ejemplo propio, invertir 1 da [0,2], luego 2 da [0,4] y 6 da [2,10]. Al invertir −2 se obtienen [−12,−4] y [0,8]. Se fusionan ramas que se tocan y se conservan entradas negativas.

## Soluciones optimizadas

C++/Rust eliminan ordenar las preimágenes. Tras recortar salidas no negativas, recorrer la lista al revés ordena [a−r,a−l], todas a la izquierda de a; recorrer hacia delante ordena [a+l,a+r], todas a la derecha. Concatenar y fusionar al emitir conserva exactamente la unión, puntos aislados y entradas negativas. La primera inversión de[0,1] es un intervalo; después como máximo se duplica: k≤10 necesita512. Extremos en±10001 caben en int16; dos búferes512 ocupan4096 bytes de campos. Tiempo y espacio O(2^k). Se conservan bases ordenadas; Java/Python reutilizan bases válidas; Go usa su revisión aceptada de E/S distinta.

El envío aceptado en Rust 1.75 x64 tarda 0.031 s frente a 0.015 s de la base y usa 52 KB frente a 260 KB.

Las bases Java/Python cubren el conjunto rápido sin copias idénticas. Go usa [1904_math_sorting_optimized.go](1904_math_sorting_optimized.go), distinta: 1020 KB está estrictamente bajo 1024 y solo compara tiempo. La Go sencilla histórica de 1252 KB falla el límite de memoria de grupo pequeño y se conserva para enseñanza. Rust no tiene rivales numéricos; la fuente legible tiene revisión individual cualitativa, mientras la compacta conserva marcador de incertidumbre, no de fallo numérico medido.

### Nuevas versiones aceptadas

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

`1904_math_sorting_optimized.go`. Se conservan el algoritmo y sus casos límite. Se sustituye fmt por conversión de números y palabras y un búfer de salida reutilizable. La entrada completa se guarda en bytes: se intercambia ese espacio por un menor coste de la E/S general.

Accepted #11328607 (Go 1.14 x64): **0.031 s / 1020 KB**. Comparación archivada: `1904_math_sorting.go` (Go 1.14 x64) — 0.031 s / 1252 KB (#11291260).

## Notas por lenguaje

Las cinco bases invierten los mismos intervalos reales cerrados, ordenan ambos extremos, recortan salidas negativas imposibles antes de cada inversión y fusionan si next.left ≤ previous.right. Conservar puntos aislados y x ORIGINAL negativo. Java solo cambia un intervalo combinado recién creado. C++/Rust compactos emiten ramas negativas ordenadas recorriendo la lista al revés, luego positivas hacia delante: negativas acaban a la izquierda de a y positivas empiezan a su derecha. Unión vacía sigue vacía.

La primera inversión de [0,1] fusiona dos ramas que se tocan en un intervalo; luego el número como máximo se duplica, así k≤10 requiere 512. Todo extremo intermedio cumple |valor|≤1+Σ|aᵢ|≤10001 y cabe en i16. Campos de extremos de dos arrays de 512 ocupan 4096 bytes, no memoria del proceso. Ordenar todos los niveles cuesta O(k·2^k), recorrer en orden O(2^k), estado O(2^k+k). Leer L bytes añade O(L) tiempo. Python/Rust base/Go rápido guardan entrada completa, añadiendo O(L) espacio; el token de Go simple cuesta O(B), longitud máxima de token. C++/Java leen por flujo; Java acumula O(I) salida para I≤512 intervalos. C++ compacto lee bloques de 8192, Rust C getchar/putchar con estado fijo de dígitos. Se conservan signos decimales, extremos compartidos y x final negativo.

Go sencillo ahora lee texto y usa strconv.Atoi decimal explícito sin cambiar algoritmo. Tabla conserva Accepted histórico #11291260 y métricas, pero nuevos bytes requieren Accepted nuevo. Otros siete fuentes intactos. C++ compacto #11315316 coincide tras normalizar saltos, no recibo byte a byte. Java, Go rápido y Rust compacto tienen recibos exactos; demás bases, archivo Accepted verificado.

La [política común](../../RATING_CRITERIA.md) usa top diez/top 15%; con 1–10 rivales exactos usa referencia seleccionada y margen de paso del juez. Excluye tiempos ajenos bajo 0.015 s; memoria propia estrictamente bajo 1024 KB solo tiempo. Sin exención del 30% ni primer lugar aparte. C++ 29 rivales actuales tras excluir ocho tiempos menores, ambas tiempo 1/30 pasan solo tiempo. Java 11, tiempo/memoria 10/12, ambas pasan top diez. Python tres exactos CPython 3.12 entre cinco actuales: TERCERO #11167386, 0.093 s / 1004 KB, límite temporal 0.109 s; propia 0.093 s / 540 KB pasa solo tiempo. Go ÚNICO exacto #10802773, 0.031 s / 1024 KB, límite 0.046 s y memoria cuando corresponda 1177.60 KB. Base histórica 0.031 s / 1252 KB falla memoria, rápida 0.031 s / 1020 KB pasa solo tiempo. Rango descriptivo 1/2 no sustituye prueba. Rust no tiene rivales ni antiguos; aprobación cualitativa del algoritmo ordenado intacto se separa del rango desconocido. Son grupos guardados, no posiciones en vivo.

Pruebas independientes propagan ramas afines por partes hacia delante sobre dominio x original y solo al final filtran resultado ≤1. Otra evaluación directa en puntos enteros y medios de celdas unitarias reconstruye intervalos reales y puntos aislados; no depende solo de inversión C++. Referencias negativas pueden vaciar: [0,−2] es vacío, [2,−1] solo x=2.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1904_math_sorting.cpp](1904_math_sorting.cpp) | G++ 13.2 x64 | math, sorting | O(L+k 2^k) time; O(2^k+k) space | AC | 0.015 s | 436 KB | 11291258 |
| [1904_math_sorting.go](1904_math_sorting.go) | Go 1.14 x64 | math, sorting | O(L+k 2^k) time; O(B+2^k+k) space | AC | 0.031 s | 1164 KB | 11333379 |
| [1904_math_sorting.java](1904_math_sorting.java) | Java 1.8 | math, sorting | O(L+k 2^k) time; O(2^k+k) space | AC | 0.156 s | 2724 KB | 11328321 |
| [1904_math_sorting.py](1904_math_sorting.py) | Python 3.12 x64 | math, sorting | O(L+k 2^k) time; O(L+2^k+k) space | AC | 0.093 s | 540 KB | 11291263 |
| [1904_math_sorting.rs](1904_math_sorting.rs) | Rust 1.75 x64 | math, sorting | O(L+k 2^k) time; O(L+2^k+k) space | AC | 0.015 s | 260 KB | 11291269 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1904_math.cpp](1904_math.cpp) | G++ 13.2 x64 | math | O(L+2^k) time; O(2^k+k) space | AC | 0.015 s | 76 KB | 11315316 |
| [1904_math.rs](1904_math.rs) \* | Rust 1.75 x64 | math | O(L+2^k) time; O(2^k+k) space | AC | 0.031 s | 52 KB | 11315317 |
| [1904_math_sorting_optimized.go](1904_math_sorting_optimized.go) | Go 1.14 x64 | math, sorting | O(L+k 2^k) time; O(L+2^k+k) space | AC | 0.031 s | 1020 KB | 11328607 |

\* Accepted. No hay rival Rust comparable: rango numérico desconocido. El auditor privado registra por separado aprobación individual cualitativa de Rust legible; se conserva el marcador compacto sin afirmar fallo medido.

# 1229. Una segunda capa de ladrillos que nunca repite la primera

[Timus 1229](https://acm.timus.ru/problem.aspx?space=1&num=1229) · dificultad 386 · constructive

Problema original del cuarto de final de la región central de Rusia del ACM ICPC 2002–2003, Rybinsk, octubre de 2002.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un campo de `N × M`, con ambos lados pares y como mucho 100, está
cubierto por una capa de ladrillos de 1 × 2, cada uno marcado con su
número en sus dos casillas. Hay que poner sobre todo el campo una segunda
capa de esos ladrillos de modo que ningún ladrillo de la segunda capa
quede exactamente sobre uno de la primera, o imprimir `-1` si es
imposible.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

Enteros pares `2 ≤ N,M ≤ 100`, seguidos de N filas de M enteros que describen una primera capa válida. Cada ladrillo tiene una etiqueta distinta en `1..N*M/2`, escrita en sus dos casillas que comparten un lado. Los números se separan por uno o más espacios.

## Salida

Imprima N filas de M etiquetas enteras en `1..N*M/2`, cada una en exactamente dos casillas que comparten lado. Ningún par puede coincidir con un ladrillo de la primera capa. Si no existe, imprima `-1`; la construcción demuestra que siempre existe en este dominio.

## Evaluación

Los enteros de salida usan dígitos decimales ASCII con signo opcional. El comprobador rechaza guiones bajos y dígitos no ASCII antes de convertirlos; `python tests/test_checker.py` cubre estos casos y acepta la respuesta válida guardada.

`tests/tests.json` usa `checker`, no comparación con una única disposición guardada. Analiza exactamente N*M tokens enteros y comprueba rango `1..N*M/2`, dos casillas adyacentes por lado por etiqueta y ausencia de pares de la primera capa. Ignora el diseño de blancos, por lo que no exige filas localmente; las soluciones sí imprimen N filas. Rechaza `-1` porque siempre existe una capa. El antiguo caso 2×2 con etiquetas 7 y 3 era inválido y ahora usa 2 y 1.

## Ejemplos

### Ejemplo 1

Entrada:

```
4 2
1 2
1 2
3 3
4 4
```

Salida:

```
1 1
2 2
3 4
3 4
```

## Solución

Se corta el campo en bloques de 2 × 2 y se cubre cada uno con dos
ladrillos, o ambos tumbados (uno en la fila de arriba, otro en la de
abajo) o ambos de pie (uno en cada columna). Un ladrillo tumbado solo
puede repetir la primera capa si un ladrillo de la primera ocupa
exactamente esa fila del bloque. Pero entonces ese ladrillo tiene una
casilla de cada columna del bloque, así que ningún ladrillo de la primera
capa puede ocupar una columna del bloque, y los ladrillos de pie son
seguros. Por tanto: se tumban los ladrillos salvo que la primera capa
tenga un ladrillo en la fila de arriba o de abajo del bloque, y en ese
caso se ponen de pie. Así que siempre existe una segunda capa, y nunca
hace falta `-1`. `O(NM)`.

Detalles a tener en cuenta:

- los ladrillos de la primera capa pueden cruzar los bordes de los
  bloques de 2 × 2; solo se pueden repetir los que quedan enteros dentro
  de un bloque, que es lo que mira la comprobación;
- la numeración de la segunda capa es libre; basta con numerar bloque a
  bloque.

El conjunto actual cubre capas horizontales, verticales, escalonadas y con ladrillos que cruzan bloques. La geometría se comprueba independientemente y con el verificador del repositorio; las respuestas guardadas son solo ejemplos de disposiciones válidas.

Todas las versiones sencillas guardan ambas matrices N×M, O(NM) entradas. Python básico conserva referencias a cadenas de entrada en la primera matriz y compara esas etiquetas como texto; la segunda contiene enteros. Las demás bases guardan etiquetas enteras. C++/Go añaden búferes acotados. Python retiene además los tokens de entrada y construye la salida unida; Rust conserva la entrada completa y filas formateadas; Java acumula toda la salida en StringBuilder. Con I bytes de entrada y R caracteres de salida: O(NM+I+R) para Python/Rust y O(NM+R+B) para Java, con búfer B. Las etiquetas no superan 5000 y su anchura está acotada: O(NM) en el dominio dado. Tiempo O(NM), incluida E/S de anchura acotada; solo escribir exige Ω(NM).

## Soluciones optimizadas

Go y Rust consumen dos filas, guardan una bandera por bloque alineado 2×2 y generan directamente dos filas de salida. Si alguna fila contiene un ladrillo horizontal dentro del bloque, ambos nuevos van verticales; en otro caso horizontales. Diseño en flujo O(M+B) con búferes B, aunque realmente se reserva un array fijo de 50 banderas incluso con M menor. Go reserva además entrada/salida de 1024 bytes cada una y cuatro dígitos; Rust usa stdin bloqueado y con búfer y BufWriter. Ninguna versión rápida guarda una matriz completa ni toda la salida.

La auditoría en caché ligada a los fuentes confirma las siete versiones según los [criterios compartidos](../../../docs/RATING_CRITERIA.md). C++ sencillo 296 KB y Java 960 KB solo exigen tiempo y pasan la regla ordinaria de puestos. Python sencillo 1384 KB exige ambas métricas y la tercera referencia entre tres rivales del compilador exacto. Ambos Go usan su único rival del compilador: sencillo 1304 KB exige ambas, rápido 800 KB solo tiempo. Ambos Rust exigen solo tiempo frente al único rival exacto; se conserva 0.001 s bruto y se aplica suelo 0.015 s al comparar. Las bases C++/Java/Python ya cubren el conjunto rápido sin duplicados. Se aplican los [criterios comunes](../../../docs/RATING_CRITERIA.md). La memoria estrictamente inferior a 1024 KB queda exenta; en otro caso se comparan ambas métricas. Las muestras pequeñas del mismo compilador usan la referencia designada y el límite temporal con tick. Una base admisible cubre su familia sin duplicados.

## Notas por lenguaje

Estas notas describen las implementaciones sencillas.

- Todos los lenguajes recorren los bloques de 2 × 2 en el mismo orden y
  numeran los ladrillos igual.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1229_constructive.cpp](1229_constructive.cpp) | G++ 13.2 x64 | constructive | O(NM) | AC | 0.015 s | 296 KB | 11283741 |
| [1229_constructive.go](1229_constructive.go) | Go 1.14 x64 | constructive | O(NM) | AC | 0.031 s | 1304 KB | 11283742 |
| [1229_constructive.java](1229_constructive.java) | Java 1.8 | constructive | O(NM) | AC | 0.093 s | 960 KB | 11283747 |
| [1229_constructive.py](1229_constructive.py) | Python 3.12 x64 | constructive | O(NM) | AC | 0.062 s | 1384 KB | 11283744 |
| [1229_constructive.rs](1229_constructive.rs) | Rust 1.75 x64 | constructive | O(NM) | AC | 0.015 s | 432 KB | 11283748 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1229_constructive_optimized.go](1229_constructive_optimized.go) | Go 1.14 x64 | constructive | O(NM) | AC | 0.031 s | 800 KB | 11328269 |
| [1229_constructive_optimized.rs](1229_constructive_optimized.rs) | Rust 1.75 x64 | constructive | O(NM) | AC | 0.001 s | 188 KB | 11310586 |

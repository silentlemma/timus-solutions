# 2067. Parejas a las que no se suma un tercero

[Timus 2067](https://acm.timus.ru/problem.aspx?space=1&num=2067) · dificultad 326 · geometry

Problema original de Alexey Danilyuk, preparado por Alexey Danilyuk y Alexander Borzunov, del Concurso Regional por Equipos de Programación de los Urales 2015.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Se dan n puntos distintos (sᵢ, rᵢ). Para dos puntos v, u sea p(v, u) la
distancia entre ellos, y para tres puntos sea p(v, u, w) la mitad de la
suma de las tres distancias entre pares. Dos puntos distintos v, u
forman una pareja óptima si p(v, u) ≥ p(v, u, w) para todo punto w.
Hallar todas las parejas óptimas. Los límites son 2 segundos y 64 MB.

## Entrada

El número de puntos n, 2 ≤ n ≤ 2·10⁵, y después n líneas con los
enteros sᵢ y rᵢ, −10⁸ ≤ sᵢ, rᵢ ≤ 10⁸. No hay puntos repetidos.

## Salida

El número de parejas óptimas y después las parejas, una por línea, con
los números de sus puntos en el orden de entrada. Las parejas y los dos
números de cada pareja pueden ir en cualquier orden. El enunciado original garantiza como máximo 10⁵ parejas. La prueba geométrica siguiente da una cota más fuerte: cero o una para puntos distintos.

## Evaluación

Un comprobador compara el número de parejas y el conjunto de parejas,
con los dos números de cada una en cualquier orden.

## Ejemplos

### Ejemplo 1

Entrada:

```
4
1 5
-3 -3
3 9
0 3
```

Salida:

```
1
3 2
```

### Ejemplo 2

Entrada:

```
4
0 0
2 2
5 5
6 7
```

Salida:

```
0
```

## Solución

Multiplicando la condición por 2: p(v, u) ≥ p(v, u, w) significa
p(v, u) ≥ p(v, w) + p(w, u). La desigualdad triangular dice lo
contrario, así que debe darse la igualdad, y eso ocurre exactamente
cuando w está en el segmento vu (para w = v o w = u se cumple sola).
Por tanto v y u son una pareja óptima exactamente cuando todos los
puntos están en el segmento entre ellos.

Si los puntos no están todos en una recta, no hay parejas óptimas. Si lo
están, los únicos candidatos son los dos extremos de la recta, y sirven:
todos los demás puntos quedan entre ellos. Dos puntos siempre están
alineados, así que n = 2 da la única pareja 1 2.

La alineación se comprueba de forma exacta con el producto vectorial
(p₂ − p₁) × (pᵢ − p₁) = 0, cuyos términos llegan a 4·10¹⁶ y caben en
enteros de 64 bits. Los extremos son el menor y el mayor punto en el
orden por s y luego por r. Todo cuesta O(n), salvo la ordenación en Python: O(n log n).

En los ejemplos propios, los cuatro primeros puntos cumplen y=2x+3 y sus extremos son IDs 2 y 3; el orden inverso 3 2 es válido. En la segunda entrada los tres primeros están en y=x, pero(6,7) no: no existe pareja.

## Soluciones optimizadas

`2067_geometry_optimized.py`. Mantiene condición geométrica: solo hay mejor pareja si todos los puntos distintos son colineales. Dos primeros, garantizados distintos, fijan dirección; procesa resto en flujo con productos cruzados enteros. Guarda IDs de extremos lexicográficos sin arrays de coordenadas ni ordenar. En recta son única pareja óptima; termina en primer testigo no colineal. O(n) tiempo y O(B) espacio para bloques de 4096 bytes y tokens acotados, conservando libertad de orden de pareja.

Frente a `2067_geometry.py`: tiempo 0.421 s → 0.203 s; memoria 62 116 KB → 6 124 KB.

C++ y Go fijan la recta con los dos primeros puntos y procesan los demás al leerlos. Un producto cruzado no nulo descarta de inmediato un par óptimo. En caso contrario guardan los índices de x mínimo y máximo, o de y mínimo y máximo si la recta es vertical. El tiempo es O(n) y el espacio adicional es O(1).

Entre las bases listadas solo Java [2067_geometry.java](2067_geometry.java) cubre directamente la versión rápida: tiempo/memoria guardados 3/45 y 3/45. CPython sencillo queda didáctico: siete rivales EXACTOS CPython 3.12 eligen tercero #11152177 (0.359 s/57156 KB), límites 0.41285 s/65729.40 KB; sus 0.421 s fallan tiempo. PyPy transmitido cumple SU grupo de CINCO rivales exactos PyPy 3.10, tercero #10919719 (0.968 s/16652 KB), límites 1.11320 s/19149.80 KB; sus 0.203 s/6124 KB cumplen ambos. Rust simple queda didáctico: DOS rivales exactos Rust 1.75 eligen SEGUNDO #10820624 (0.25 s/5316 KB), límites 0.2875 s/6113.40 KB; simple 0.046 s/10484 KB falla memoria pese a tiempo 1/3. Rust parsing 0.031 s/60 KB cumple solo por tiempo frente a la misma referencia. Se reutilizan bases adecuadas sin copias; son comparaciones guardadas, no nuevas mediciones.

### Nuevas versiones aceptadas

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

`2067_parsing_optimized.rs`. NativeOutput solo convierte índices positivos desde uno mediante formato sin signo. El número de parejas es texto fijo 1 o 0 con escritura nativa; no hay ni se necesita salida numérica firmada. Las coordenadas con signo corresponden a ENTRADA NativeNumbers: acumulación negativa conserva el mínimo firmado, signos opcionales y EOF, recorriendo cada serie dentro de un bloque comprobado de 4096 bytes y confirmando cursor al límite de token/bloque. Decisión geométrica y flujo perezoso de puntos no cambian. El búfer de salida 256 contiene una respuesta de como máximo 16 bytes: IDs<=200000 tienen hasta seis cifras. Distinguir entrada firmada y salida sin signo; conservar fuentes simples y parejas propias.

Accepted #11329221 (Rust 1.75 x64): **0.031 s / 60 KB**. Comparación archivada: `2067_geometry.rs` (Rust 1.75 x64) — 0.046 s / 10484 KB (#11325667).

## Notas por lenguaje

La comparación del 18 de noviembre de 2026 es histórica, sin corte ID/fecha. Se aplican los [criterios comunes](../../RATING_CRITERIA.md): diez primeros O 15% superior en todas las métricas requeridas y familias; bajo 1024 KB solo tiempo. Con 1–10 rivales del compilador exacto se sustituyen puestos por referencia min(3,count), margen 15% y al menos un tick mostrado para tiempo; se toma el mayor límite, no su suma. No hay primer puesto separado ni admisión por mejora 30%. Se conservan algoritmos didácticos y parejas vinculadas al código.

Los envíos AJENOS inferiores a 0.015 s se EXCLUYEN ANTES de contar/elegir compiladores o comparar memoria; no se elevan a 0.015 s. Solo NUESTRO tiempo se limita inferiormente a 0.015 s. Se prefieren compiladores actuales; sin rivales se registra recurso a todas las versiones del mismo lenguaje. Aquí Go tiene CERO actuales y recurre a UN envío Go 1.3: ranking ordinario, no referencia exacta Go 1.14. Base 8768 KB cumple top 10 con tiempo 1/2 y memoria 2/2; optimizado 900 KB cumple solo tiempo 1/2. C++ transmitido 96 KB cumple tiempo 1/52, su base didáctica 0.296 s falla. Rust/Python deben usar las comparaciones exactas anteriores, no el top 10 ordinario de denominador pequeño.

`2067_geometry_optimized.py`: puesto de tiempo 1/13 y de memoria 3/13 en esta muestra comparable.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2067_geometry.cpp](2067_geometry.cpp) | G++ 13.2 x64 | geometry | O(n) | AC | 0.296 s | 2864 KB | 11325661 |
| [2067_geometry.go](2067_geometry.go) | Go 1.14 x64 | geometry | O(n) | AC | 0.281 s | 8768 KB | 11294402 |
| [2067_geometry.java](2067_geometry.java) | Java 1.8 | geometry | O(n) | AC | 0.125 s | 3720 KB | 11325646 |
| [2067_geometry.py](2067_geometry.py) | Python 3.12 x64 | geometry | O(n log n) | AC | 0.421 s | 62116 KB | 11325664 |
| [2067_geometry.rs](2067_geometry.rs) | Rust 1.75 x64 | geometry | O(n) | AC | 0.046 s | 10484 KB | 11325667 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2067_geometry_optimized.cpp](2067_geometry_optimized.cpp) | G++ 13.2 x64 | geometry | O(n) | AC | 0.015 s | 96 KB | 11310454 |
| [2067_geometry_optimized.go](2067_geometry_optimized.go) | Go 1.14 x64 | geometry | O(n) | AC | 0.031 s | 900 KB | 11310455 |
| [2067_geometry_optimized.py](2067_geometry_optimized.py) | PyPy 3.10 x64 | geometry | O(n) time; O(B) space | AC | 0.203 s | 6124 KB | 11325495 |
| [2067_parsing_optimized.rs](2067_parsing_optimized.rs) | Rust 1.75 x64 | parsing | O(n) | AC | 0.031 s | 60 KB | 11329221 |

# 1692. Banderas para las provincias

[Timus 1692](https://acm.timus.ru/problem.aspx?space=1&num=1692) · dificultad 380 · constructive

Problema original de Igor Chevdar, del Ural SU Contest en el campus de invierno de Petrozavodsk, febrero de 2009.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Diseñar tantas banderas como sea posible con n colores de modo que
cada dos banderas compartan un color, pero ningún color aparezca en
tres o más banderas.

Límite de tiempo: 1 segundo. Memoria: 64 MB.

## Entrada

n (3 ≤ n ≤ 1000).

## Salida

El número de banderas k y luego cada bandera como su número de colores
seguido de los colores. Se acepta cualquier diseño válido.

Los colores se numeran de 1 a n. Primera línea: máximo k; cada una de las k siguientes contiene una cantidad positiva y ese número de colores distintos, separados por espacios. Se permiten colores sin usar.

## Evaluación

El manifiesto usa `judging: checker`. Toma k del primer token de la salida esperada; no deriva optimalidad ni ejecuta un Accepted independiente. Después analiza enteros, exige exactamente k banderas no vacías con colores distintos en 1..n, rechaza extras, comprueba uso de cada color en≤2 banderas e intersección de cada par. No exige las banderas de referencia ni distribución en líneas. Un k esperado erróneo puede admitir un diseño válido subóptimo; pruebas locales aparte calculan máximo k independientemente. Ejemplo propio; anterior conservado 09.

## Ejemplos

### Ejemplo 1

Entrada:

```
8
```

Salida:

```
4
3 1 2 3
3 1 4 5
3 2 4 6
3 3 5 6
```

## Solución

Cada uno de los k(k − 1)/2 pares de banderas necesita un color común.
Un color que está en a lo sumo dos banderas es común a un par como
mucho, así que pares distintos usan colores distintos y
k(k − 1)/2 ≤ n.

La cota se alcanza: se numeran los pares de banderas y se da a cada par
un color propio, puesto solo en esas dos banderas. Cada bandera lleva
entonces k − 1 colores, dos banderas cualesquiera comparten el color de
su par y ningún color está en más de dos banderas. Se toma el mayor k
con k(k − 1)/2 ≤ n; los colores sobrantes no se usan. `O(n)` de salida.

Espacio auxiliar: sencillos guardan k(k−1) entradas de color en k listas: O(k²) enteros. C++/Go/Rust usan vectores/slices enteros; Java/Python enteros boxed y referencias. Java/Python/Rust también reúnen B caracteres de salida, O(k²+B); C++/Go imprimen con búferes fijos. Rust conserva entrada String corta. Pares O(k²) aritmético y salida decimal O(B); k≤45, colores≤990 y B≤8058 hacen válido O(k²)=O(n) con ancho acotado.

Go alternativo calcula colores al emitir y usa búfer fijo 1024 bytes, entrada 16 y 16 dígitos temporales: O(1) algorítmico. Rust omite listas pero guarda toda la respuesta codificada en arreglo fijo 12000 bytes, más 64 de entrada y 4 dígitos: no emite streaming. Cota conservadora 3 bytes iniciales más 45 líneas≤179 bytes da 8058<12000. Capacidades fijas reservadas incluso n=3 y justificadas por el máximo. Ambas alternativas O(k²) aritmético más formato de salida.

Trampas:

- no hace falta usar los colores sobrantes (test 04);
- el diseño del ejemplo es uno de muchos, así que un verificador
  valida las banderas en vez de comparar texto.

Pruebas locales independientes calculan k óptimo con raíz cuadrada entera y validan salidas reales para todo n de 3 a 1000. El checker confía en la cantidad esperada recibida.

## Soluciones optimizadas

Go y Rust generan cada bandera directamente con los índices de las demás. Para a < b con índices desde cero entre k banderas, el color es a(2 k−a−1)/2 + b−a. El primer término cuenta los pares anteriores y el segundo sitúa el actual. Así, cada color aparece exactamente en sus dos banderas sin guardar una matriz de colores por pareja. Ambas versiones usan búferes fijos de bytes para entrada y salida, sin Scanner ni conversiones de cadenas.

## Notas por lenguaje

Cobertura según [criterios comunes](../../RATING_CRITERIA.md). C++ sencillo cumple solo tiempo 1/32; Java ambas métricas y top diez ordinario (tiempo 9/18, memoria 7/18). CPython tiene nueve rivales exactos: tercero #10590607 (0.078 s /824 KB), límite temporal efectivo 0.093 s; nuestros 0.078 s /464 KB cumplen solo tiempo, sin alternativa de puesto ordinario. Basta el sencillo sin copias idénticas optimizadas. Se retiran asteriscos Java/Python porque versiones exactas cumplen.

Rust no tiene rival actual elegible, pero dos antiguos del mismo lenguaje: base 0.046 s /264 KB y alternativa 0.031 s /180 KB cumplen puesto temporal ordinario 3/3. Go no tiene rival ni tras ampliar versiones: numérico desconocido. Aprobación cualitativa privada de Go optimizado exacto frente a C++ Accepted, revalidada con la descripción actual. Conserva asterisco con explicación de desconocido; no inventa puesto ni fallo medido. Go sencillo queda por claridad/corrección. Accepted y pares tiempo/memoria intactos.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1692_constructive.cpp](1692_constructive.cpp) | G++ 13.2 x64 | constructive | O(n) | AC | 0.015 s | 208 KB | 11328290 |
| [1692_constructive.go](1692_constructive.go) | Go 1.14 x64 | constructive | O(n) | AC | 0.046 s | 1152 KB | 11288949 |
| [1692_constructive.java](1692_constructive.java) | Java 1.8 | constructive | O(n) | AC | 0.125 s | 1796 KB | 11288952 |
| [1692_constructive.py](1692_constructive.py) | Python 3.12 x64 | constructive | O(n) | AC | 0.078 s | 464 KB | 11288950 |
| [1692_constructive.rs](1692_constructive.rs) | Rust 1.75 x64 | constructive | O(n) | AC | 0.046 s | 264 KB | 11288953 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1692_constructive_optimized.go](1692_constructive_optimized.go) \* | Go 1.14 x64 | constructive | O(n) | AC | 0.031 s | 780 KB | 11311145 |
| [1692_constructive_optimized.rs](1692_constructive_optimized.rs) | Rust 1.75 x64 | constructive | O(n) | AC | 0.031 s | 180 KB | 11311155 |

\* Accepted. Go no tiene rival elegible: clasificación numérica desconocida. Aprobación cualitativa privada ligada al código; conservar marca no afirma fallo medido.

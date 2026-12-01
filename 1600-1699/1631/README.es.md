# 1631. Rey borracho 2

[Timus 1631](https://acm.timus.ru/problem.aspx?space=1&num=1631) · dificultad 493 · math

Problema original de Igor Chevdar, del XIII Campeonato Abierto de Programación por Equipos de la Universidad Estatal de los Urales.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Halla el recorrido cerrado de rey más corto en un tablero impar m×n. Sale de una esquina y vuelve a la misma, visita las otras casillas exactamente una vez, no cruza el camino y no hace dos movimientos consecutivos en la misma dirección. La distancia entre centros es 1 en un paso ortogonal y √2 en diagonal. Los límites de entrada garantizan que existe un recorrido.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

Una línea contiene dos enteros m,n, con 7≤m,n≤499 y ambos impares.

## Salida

La longitud del recorrido más corto con precisión 10⁻⁹.

## Comprobación

El repositorio usa `judging: float:1e-9`: separa por blancos, exige un token numérico finito y |actual−reference|≤10⁻⁹·max(1,|reference|). La tolerancia local escala con la magnitud, no es una prueba absoluta fija de 10⁻⁹. Admite notaciones decimal/científica equivalentes y otros blancos; rechaza tokens extra o ausentes, NaN, infinito y exceso de error, sin exigir un número fijo de decimales. Una validación numérica separada compara el cálculo/formato intacto de las 61009 parejas válidas con una referencia de 70 cifras y error absoluto estrictamente inferior a 10⁻⁹; valida evaluación, no la prueba de existencia del recorrido.

## Ejemplos

### Ejemplo 1

Entrada:

```
9 11
```

Salida:

```
107.698484809835
```

## Solución

El recorrido tiene mn movimientos. Si D son diagonales, su longitud
es mn + D·(√2−1), así que queremos minimizar D. Los programas aceptados
evalúan la fórmula con D=m+n+1 en tiempo y espacio constantes.

Separa las casillas por paridad de fila y columna: A=par/par, B=par/impar,
C=impar/par, D₀=impar/impar. Con dimensiones impares, |A|−|D₀|=(m+n)/2.
El color A∪D₀ tiene una casilla más que B∪C.

Sean x las diagonales B–C e y las A–D₀. Los pasos ortogonales unen
colores distintos y se cancelan al restar las sumas de grados. Cada
diagonal aporta dos extremos a su color, de donde y−x=1. Al restar
la suma de grados de D₀ de la de A también se cancelan las diagonales
A–D₀. Queda una diferencia de m+n entre incidencias ortogonales.

Cuéntala en los otros extremos, en B∪C. Sin diagonal, una casilla tiene
una arista horizontal y otra vertical: dos del mismo eje implicarían
seguir recto o repetir casilla. Un vecino pertenece a A y el otro a D₀,
de modo que el aporte es cero. Con una diagonal aporta como máximo
uno, y con dos vuelve a aportar cero. Hay como máximo 2 x casillas
con una diagonal. Luego m+n≤2 x y x+y=2 x+1≥m+n+1.

El recorrido de 7×7 conservado alcanza la cota con 15 diagonales. Corta el recorrido
entre las filas 3 y 4, contando desde cero. Solo cruzan aristas verticales
en las columnas 1, 2, 4 y 6. Inserta dos filas y reemplaza esas aristas
por `↓←↓→↓`, `↓→↓←↓`, `↓→↙↓` y `↓↙→↓`, respectivamente.
Cubren las 14 casillas nuevas, usan diagonales en dos cuadrados distintos
y conservan la dirección vertical en los extremos. El corte superior
conserva los mismos cruces y permite repetir la inserción para cualquier
altura impar con ancho siete. La transposición intercambia los lados.
Para ensanchar el ejemplo, refléjalo de izquierda a derecha. Inserta
cuatro columnas después de la columna 4. Las dos aristas que cruzan
el corte parten de (2,4) y (5,4) por la izquierda. Reemplázalas por
`↗↑→↘↑→↓→` y `↘→↑←↑→↑←↑→↑↘→↓←↓→↙↓→↑↘`, respectivamente,
desplazando cuatro columnas sus extremos derechos. Las rutas cubren
el bloque y añaden cuatro diagonales. Sus giros permiten repetir la
inserción en el mismo corte. En el corte por filas, las primeras tres
columnas conservan las dos aristas verticales exteriores, y cada par
restante tiene una. Se puede aplicar la inserción de dos filas a cada
bloque, reflejando la ruta de dos columnas cuando haga falta. Así se
alcanza la cota cuando alguna dimensión es congruente con 3 módulo 4.
[Dibujo oficial](https://sp.urfu.ru/usu/okt_08/USU_champ_08.pdf#page=4)

Binary 64
basta para 10⁻⁹ incluso en el tamaño máximo; usa punto decimal con
cualquier configuración regional.

### Ambos lados son congruentes con 1 módulo 4

Parte de este recorrido de 9×9. Visita las casillas en orden y vuelve de 81 a 1. Tiene 19 diagonales.

```text
 1 81 79 78 75 74 72 70 69
 3  2 80 77 76 51 73 71 68
 4  5 45 46 49 50 52 67 66
 6 43 44 47 48 54 53 64 65
 7 42 41 39 38 55 56 63 62
 9  8 40 37 35 34 57 61 60
10 11 19 20 36 33 32 58 59
12 15 18 21 23 24 27 31 30
13 14 16 17 22 25 26 28 29
```

Las rutas de cada inserción de cuatro filas se dan en orden de entrada. Para las entradas 0 y 1 usa `↓↘←↓→↙↓` / `↓→↓→↑→↓↙→↓←↖↓←↓`. Para 0 y 3 usa `↓→↙↓↘←↓` / `↓→↓←↖↓←↓→↓↗→↓←↓`. Cada inserción cubre cuatro filas de cinco casillas, añade cuatro diagonales y conserva los pasos verticales en los extremos. En un bloque de dos columnas con una entrada, repite dos veces la inserción de dos filas en U.

Primero ensancha tras la columna 4. Las aristas horizontales que cruzan el corte están en las filas 0, 2, 5 y 7. Transpone la inserción de entradas 0 y 3 sobre las filas 2–6 y las rutas de dos columnas sobre las filas 0–1 y 7–8. El corte se conserva. Cada inserción añade un cruce vertical por par nuevo de columnas en el corte tras la fila 3. Luego aumenta la altura en ese corte. Usa la inserción de entradas 0 y 1 en las primeras cinco columnas y las rutas de dos columnas en los pares restantes. Cada cuatro filas o columnas nuevas añaden cuatro diagonales. Los dos tableros iniciales cubren todas las dimensiones permitidas.

## Soluciones optimizadas

Go y Java evalúan la misma fórmula mn + (m+n+1)(√2−1). Solo cambia E/S: Go analiza dos enteros con búferes fijos de 64 bytes y emite directamente las partes entera y fraccionaria de doce cifras, sin fmt, strconv ni guardar la entrada completa; Java lee directamente y emite double sin Scanner, Locale ni String.format. Go imprime doce decimales; Double.toString conserva suficientes cifras significativas. Las comprobaciones independientes con 60 cifras incluyen todos los cuadrados válidos y tableros 7×n; verifican la evaluación, no una nueva prueba del recorrido. Tiempo y espacio O(1). Se conservan las versiones ordinarias; C++, Python y Rust reutilizan las bases admitidas.

Se reutilizan los fuentes didácticos Accepted [1631_math.cpp](1631_math.cpp), [1631_math.py](1631_math.py), [1631_math.rs](1631_math.rs) sin copias optimizadas idénticas. Las notas detallan la política común actual y la cobertura de otras familias.

### Nuevas versiones aceptadas

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

`1631_geometry_parsing_optimized.java`. Se conserva la fórmula geométrica y se escribe el resultado redondeado en punto fijo con nueve decimales, evitando el formato decimal general. Las 61009 parejas legales se comprobaron con alta precisión; el error absoluto queda por debajo de 1 e-9. El búfer acotado y los métodos de entrada se colocan en Main, eliminando la carga y asignación de una clase auxiliar. No cambian la fórmula completa, la escala ni el formato de punto fijo. Tras escribir la respuesta completa, el programa vacía ambos flujos antes de Runtime.halt(0).

Accepted #11329242 (Java 1.8): **0.093 s / 472 KB**. Comparación archivada: `1631_math.java` (Java 1.8) — 0.109 s / 1800 KB (#11288424).

## Notas de lenguaje

Todas las versiones calculan mn+(m+n+1)(√2−1) con O(1) aritmética acotada. O(1) en la tabla describe trabajo/estado numérico; analizar texto de longitud I tarda O(I), y la línea Python, el String completo Rust y la tokenización de biblioteca pueden sumar O(I) espacio. Java didáctico usa Scanner y String.format de 12 decimales con configuración regional fija; Go usa fmt y C++/Python/Rust también imprimen 12 decimales. Java optimizado inicial lee caracteres y usa Double.toString; Go usa arrays de 64 bytes de entrada/salida y 20 bytes de cifras, redondeando explícitamente 12 decimales con acarreo. Java geometry/parsing usa 128 bytes de entrada y 40 de salida, Math.round de length·10⁹,9 decimales y vacía ambos flujos antes de Runtime.halt. Ese cierre solo corresponde al proceso independiente y conserva la respuesta ya escrita.

Hay 247 valores válidos por lado y 61009 parejas. La longitud máxima es menor que 250000; escalar a 9 decimales queda bajo 2.5·10¹⁴ y cabe en long, y la salida de 12 decimales cabe en 64 bytes de Go. Se verifican todas las parejas en los bloques numéricos/de formato reales y una muestra de programas completos intactos para E/S; el testigo 9×9 de la construcción se comprueba por adyacencia,81 casillas distintas, giros, ausencia de cruces y 19 diagonales.

Según la caché cumplen las bases C++, Go, Python y Rust y las tres alternativas optimizadas, que aportan cobertura Java. Java didáctico se conserva sin exigirle la meta temporal. Rigen los [criterios compartidos](../../RATING_CRITERIA.md), excluyendo memoria estrictamente bajo 1024 KB y aplicando muestra pequeña/tick. No hay metas de primer puesto por lenguaje. Se conservan los ocho fuentes, comentarios sustanciales y pares Accepted/compilador/tiempo/memoria.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1631_math.cpp](1631_math.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 140 KB | 11288421 |
| [1631_math.go](1631_math.go) | Go 1.14 x64 | math | O(1) | AC | 0.031 s | 1084 KB | 11288422 |
| [1631_math.java](1631_math.java) | Java 1.8 | math | O(1) | AC | 0.109 s | 1800 KB | 11288424 |
| [1631_math.py](1631_math.py) | Python 3.12 x64 | math | O(1) | AC | 0.093 s | 412 KB | 11288423 |
| [1631_math.rs](1631_math.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.015 s | 252 KB | 11328279 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1631_math_optimized.java](1631_math_optimized.java) | Java 1.8 | math | O(1) | AC | 0.109 s | 460 KB | 11315360 |
| [1631_math_optimized.go](1631_math_optimized.go) | Go 1.14 x64 | math | O(1) | AC | 0.015 s | 292 KB | 11315798 |
| [1631_geometry_parsing_optimized.java](1631_geometry_parsing_optimized.java) | Java 1.8 | geometry, parsing | O(1) | AC | 0.093 s | 472 KB | 11329242 |

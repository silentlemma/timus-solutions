# 1401. Jugadores

[Timus 1401](https://acm.timus.ru/problem.aspx?space=1&num=1401) · dificultad 159 · constructive

Problema original de Alex Samsonov, del Duodécimo Campeonato por Equipos de Programación para Escolares de la Región de Sverdlovsk, 15 de octubre de 2005.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Hay que cubrir un tablero de 2ⁿ × 2ⁿ, 1 ≤ n ≤ 9, al que le falta una
casilla, con piezas en forma de L de tres casillas. Se imprime el
tablero con 0 en la casilla quitada y el número de la pieza en cada una
de las demás, con las piezas numeradas de 1 a (4ⁿ − 1) / 3, o -1 si no
hay forma de cubrirlo.

Límite de tiempo: 2 segundos. Límite de memoria: 64 MB.

## Entrada

n y luego las coordenadas x (fila) e y (columna) de la casilla
quitada, con 1 ≤ x, y ≤ 2ⁿ; la casilla superior izquierda es (1, 1).

## Salida

2ⁿ líneas de 2ⁿ números. Se acepta cualquier recubrimiento.

## Comprobación

El verificador semántico lee exactamente 4ⁿ tokens enteros por orden de filas, ignorando espacio. Sólo el hueco lleva0; cada etiqueta1..(4ⁿ−1)/3 aparece tres veces formando una L en un cuadrado2×2. Acepta permutar etiquetas y otros recubrimientos válidos. Siempre hay solución, por lo que rechaza−1.

## Ejemplos

### Ejemplo 1

Entrada:

```
2
2 3
```

Salida:

```
2 2 3 3
2 1 0 3
4 1 1 5
4 4 5 5
```

## Solución

Siempre se puede, partiendo por la mitad. Se divide el tablero en cuatro
cuartos; la casilla quitada está en uno de ellos. Se coloca una pieza en
las tres casillas junto al centro del tablero que pertenecen a los otros
tres cuartos. Ahora cada cuarto es un tablero de 2ⁿ⁻¹ × 2ⁿ⁻¹ con
exactamente una casilla ocupada, que es la misma tarea, y un tablero de
1 × 1 no necesita nada. Las soluciones guardan los cuadrados pendientes
en una pila en lugar de usar recursión, cada uno con su casilla ocupada,
y numeran las piezas en el orden en que se colocan. `O(4ⁿ)`.

Detalles a tener en cuenta:

- la respuesta nunca es -1;
- un tablero de 512 × 512 imprime 262 144 números, así que la salida se
  almacena en búfer (pruebas generadas).

Las pruebas se juzgan con un verificador que exige 0 solo en la casilla
quitada y cada número de 1 a (4ⁿ − 1) / 3 en tres casillas que formen
una L dentro de un cuadrado de 2 × 2.

## Soluciones optimizadas

`1401_constructive_optimized.py`. Conserva el recubrimiento recursivo con trominós y filas array("I"): celdas de 4 bytes permiten etiquetas hasta 87381 para n<=9. El caso side==2 escribe tres celdas directamente respetando el hueco real o heredado. Recorre los cuadrantes en orden inverso para mantener las etiquetas de la pila didáctica. Trabajo y tablero O(4^n), profundidad O(n) y como máximo una fila decimal de salida retenida. Vacía antes de os._exit(0) dentro de main. Este registro es más rápido que el optimizado anterior pero usa más memoria; cada ejecución conserva su propio par tiempo/memoria.

Accepted exacto Python 3.12 x64 #11327426: 0.218 s / 2004 KB. Comparación guardada del grupo de compiladores del 2026-11-20: tiempo 19/157, memoria 2/157. Con 1024 KB o más la admisión estricta exige tiempo y memoria: diez primeros o 15% superior, con empates compartidos y corte porcentual redondeado hacia arriba. Ambas métricas actuales cumplen el corte del15% de24; la fila sin asterisco es correcta, sin objetivo separado de primer puesto. El registro optimizado documentado antes #11307190 (Python 3.12 x64) era 0.312 s / 1744 KB; es un par histórico distinto, no la medición actual de este fuente. Las bases didácticas permanecen intactas.

- `1401_constructive_optimized.py`: 0.218 s / 2004 KB; base didáctica conservada `1401_constructive.py`: 0.375 s / 10628 KB.

La revisión C++ mantiene el recubrimiento recursivo y el orden inverso de cuadrantes, conservando las etiquetas. Divide cada etiqueta en una celda baja de 16 bits y otra alta de 8, en vez de un int de 32 bits. El máximo 87381 cabe en 24 bits; el tablero de 512 × 512 ocupa 768 KiB. Un búfer numérico de 16 KB emite bloques acotados en vez de construir toda la cadena decimal y hacer una sola llamada fputs como la base. Tiempo y almacenamiento siguen siendo O(4^n), con profundidad O(n).

Accepted del fuente exacto (G++ 13.2 x64, #11326640: 0.031 s / 888 KB); base didáctica `1401_constructive.cpp`: 0.031 s / 3760 KB. La medición optimizada anterior era 0.093 s / 1128 KB. En la comparación guardada del 20 de noviembre de 2026, el puesto de tiempo es 53/427 y de memoria 2/427; por debajo de 1 MiB la regla evalúa solo el puesto de tiempo.

La solución optimizada en Go guarda el tablero en casillas `int32` en
lugar de `int` de 64 bits, ya que los números de las piezas no pasan de
(4⁹ − 1) / 3 = 87 381, lo que reduce el tablero a la mitad, y formatea
cada número con `strconv.AppendInt` en un mismo slice de bytes
reutilizado en lugar de crear una cadena por casilla:
{1401_constructive_optimized.go}.

La solución optimizada en Java usa recursión en lugar de apilar un
objeto `Square` por cada cuadrado: cada llamada coloca la pieza de un
cuadrado y baja a sus cuartos, con a lo sumo n ≤ 9 llamadas anidadas, y
los cuartos se recorren en orden inverso, así que las piezas reciben los
mismos números que con la pila. Lee la entrada con `StreamTokenizer` en
lugar de `Scanner` y escribe el tablero fila a fila mediante un
`BufferedWriter`, reutilizando el mismo `StringBuilder` para cada fila,
en lugar de construir antes toda la salida:
{1401_constructive_optimized.java}.

La solución optimizada en Rust construye el tablero igual, pero escribe
los números directamente en un `BufWriter` en lugar de formatear antes
todo el tablero en un `String` de hasta 1.5 MB aproximadamente:
{1401_constructive_optimized.rs}.

### Mejora medida

Las medidas emparejadas siguientes describen cambios históricos observados, sin regla de admisión por mejora. Las bases siguen siendo útiles. Reducción negativa significa mayor coste; la admisión actual sigue los criterios comunes en las notas por lenguaje.

- `1401_constructive_optimized.cpp`: reducción de tiempo +0.00%; reducción de memoria +76.38%; base: `1401_constructive.cpp`.

- `1401_constructive_optimized.go`: reducción de tiempo +0.00%;
  reducción de memoria +54.86%; base: `1401_constructive.go`.

- `1401_constructive_optimized.java`: reducción de tiempo +38.42%;
  reducción de memoria +57.07%; base: `1401_constructive.java`.

- `1401_constructive_optimized.rs`: reducción de tiempo -48.39%;
  reducción de memoria +72.59%; base: `1401_constructive.rs`.

## Notas por lenguaje

Las bases conservan4ⁿ celdas y una pila DFS explícita viva O(n). Con n≤9 y etiquetas≤87381, su anchura es acotada: la salida decimal completa retenida por C++/Java/Python/Rust también ocupa O(4ⁿ) caracteres. Go sencillo transmite mediante bufio.Writer acotado. Espacio auxiliar de tablero/salida O(4ⁿ), más bytes de entrada en lectores completos. C++ sencillo construye una cadena y llama fputs una vez; rápido emite bloques con16KiB. Java/Python rápidos guardan una fila decimal y Rust escribe por BufWriter; C++/Java/Python recursivos usan O(n) niveles.

Los [criterios comunes](../../RATING_CRITERIA.md) excluyen memoria sólo estrictamente bajo1024KB; exactamente1024KB exige ambas. Se excluyen rivales bajo0.015s y sólo nuestro tiempo usa suelo. Python rápido#11327426,0.218s/2004KB, cumple ambas19/157 y2/157 bajo corte24; el par#11307190 es histórico. C++ rápido888KB cumple tiempo53/427 bajo corte65. Go tiene siete rivales exactos, tercera referencia0.12535s/6509KB cumplida por ambas versiones. Java rápido cumple ambas6/583 y1/583. Rust rápido0.046s/1172KB cumple límites0.062s/1527.20KB de un rival exacto; la base incumple memoria. Se conservan bases útiles y todas las medidas emparejadas.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1401_constructive.cpp](1401_constructive.cpp) | G++ 13.2 x64 | constructive | O(4^n) | AC | 0.031 s | 3760 KB | 11286021 |
| [1401_constructive.go](1401_constructive.go) | Go 1.14 x64 | constructive | O(4^n) | AC | 0.031 s | 4732 KB | 11286022 |
| [1401_constructive.java](1401_constructive.java) | Java 1.8 | constructive | O(4^n) | AC | 0.203 s | 13044 KB | 11286024 |
| [1401_constructive.py](1401_constructive.py) | Python 3.12 x64 | constructive | O(4^n) | AC | 0.375 s | 10628 KB | 11286023 |
| [1401_constructive.rs](1401_constructive.rs) | Rust 1.75 x64 | constructive | O(4^n) | AC | 0.031 s | 4276 KB | 11286025 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1401_constructive_optimized.cpp](1401_constructive_optimized.cpp) | G++ 13.2 x64 | constructive | O(4^n) | AC | 0.031 s | 888 KB | 11326640 |
| [1401_constructive_optimized.go](1401_constructive_optimized.go) | Go 1.14 x64 | constructive | O(4^n) | AC | 0.031 s | 2136 KB | 11305934 |
| [1401_constructive_optimized.java](1401_constructive_optimized.java) | Java 1.8 | constructive | O(4^n) | AC | 0.125 s | 5600 KB | 11305935 |
| [1401_constructive_optimized.py](1401_constructive_optimized.py) | Python 3.12 x64 | constructive | O(4^n) board work/storage; O(n) recursion | AC | 0.218 s | 2004 KB | 11327426 |
| [1401_constructive_optimized.rs](1401_constructive_optimized.rs) | Rust 1.75 x64 | constructive | O(4^n) | AC | 0.046 s | 1172 KB | 11307191 |

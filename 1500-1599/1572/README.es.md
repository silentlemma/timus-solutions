# 1572. Paso de tapas planas por una abertura

[Timus 1572](https://acm.timus.ru/problem.aspx?space=1&num=1572) · dificultad 146 · geometry

Problema original de Alexander Ipatov y Alex Samsonov, del USU Junior Contest (XIV Campeonato Abierto por Equipos de Programación para Escolares de la Región de Sverdlovsk), octubre de 2007.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

La boca de un pozo y hasta 100 tapas de alcantarilla son cada una un
círculo (tipo 1, tamaño = radio), un cuadrado (tipo 2) o un triángulo
equilátero (tipo 3, tamaño = lado), con tamaños enteros 1 … 100. Una
tapa plana se puede girar y mover en el espacio de cualquier manera. Hay
que contar las tapas que se pueden echar al pozo.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

La línea 1 contiene el tipo y tamaño del pozo separados por un espacio; la 2 contiene N (1 ≤ N ≤ 100). Cada una de las N siguientes contiene tipo y tamaño de una tapa separados por un espacio. Círculo=1, cuadrado=2, triángulo equilátero=3. Tamaño es radio para el círculo y longitud del lado para cuadrado y triángulo. Son enteros de 1 a 100.

## Salida

El número de tapas que caben.

## Evaluación

Las pruebas del repositorio comparan todo el texto de salida, ignorando solo el espacio en blanco final. Conserva los espacios significativos, los saltos de línea, las mayúsculas y la puntuación.

## Ejemplos

### Ejemplo 1

Entrada:

```
2 12
4
3 28
1 8
2 17
3 18
```

Salida:

```
2
```

### Ejemplo 2

Entrada:

```
1 7
3
2 14
1 8
3 16
```

Salida:

```
2
```

## Solución

Una tapa puesta de canto y empujada hacia abajo corta el plano de la
boca a lo largo de cuerdas paralelas de sí misma, así que pasa cuando,
en alguna dirección, su cuerda más larga cabe en la boca. La mejor
dirección da para un círculo el diámetro 2 r, para un cuadrado el lado a
y para un triángulo la altura a·√3/2 (las cuerdas paralelas a una
altura). La boca admite segmentos hasta el más largo suyo: el diámetro
del círculo 2 R, la diagonal del cuadrado A·√2 y el lado del triángulo A.

Elevadas al cuadrado y multiplicadas por 4, todas estas longitudes son
enteras: 16 r², 4 a² y 3 a² para las tapas, 16 R², 8 A² y 4 A² para el pozo,
así que la comparación es exacta y una tapa que justo toca los bordes
pasa. `O(N)`. Las respuestas coinciden con un programa independiente
para cada par de pozo y tapa de cualquier forma y tamaño.

Detalles a tener en cuenta:

- el tamaño de un círculo es su radio, no su diámetro;
- un triángulo pasa por su altura, no por su lado, así que un triángulo
  de lado 16 aún entra en un pozo cuadrado de lado 10 (prueba 06);
- los tamaños iguales pasan: un cuadrado de lado 14 pasa por un círculo
  de radio 7 (el segundo ejemplo), así que las comparaciones en coma
  flotante requieren cuidado.

El umbral es necesario incluso con movimiento continuo arbitrario desde arriba hasta abajo del plano. Cuando cruza el centro del círculo, la intersección contiene un diámetro 2r; una cuerda central del cuadrado mide al menos su lado a. Para el triángulo consideramos cuando la mediana de las alturas de los tres vértices cruza cero: una de las otras alturas es no positiva y la otra no negativa, admitiendo igualdad. La intersección une el vértice de altura mediana con el lado opuesto, posiblemente en un extremo, así que mide al menos la altura a√3/2. Si dos vértices están en el plano, está presente toda su arista de longitud a, también suficiente. Si los planos coinciden, contienen la tapa completa y la misma cota vale. El segmento debe estar dentro de la abertura y no superar su segmento máximo. Basta mantener la tapa vertical con extensión horizontal igual al umbral, alinearla dentro de un segmento máximo y bajarla; todas las cuerdas quedan contenidas.

## Soluciones optimizadas

Java usa un búfer entero de 4096 bytes en vez de Scanner; la geometría exacta de cuadrados escalados no cambia. Python analiza bloques de 4096 bytes, compara y descarta cada tapa sin lista, y vacía la salida antes de salir directamente. Ambos mantienen O(N) trabajo geométrico y O(1) estado numérico, más búferes. Las parejas muestran menor tiempo y memoria en Java, menor tiempo con más memoria en Python. Rust duplicado y más lento se preserva en privado; permanece su base legible admisible.

## Notas por lenguaje

Sea I el número de bytes de entrada. Las bases C++, Go y Java leen y comparan una tapa cada vez: O(1) estado numérico y búferes acotados para los pequeños campos enteros del enunciado. Python básico conserva toda la entrada separada y N tuplas de tapas; Rust básico conserva el String y un vector de 2N+3 enteros. Ambos usan O(I+N) espacio auxiliar, O(N) con campos de anchura acotada y formato ordinario. Python optimizado descarta cada tapa y retiene un bloque fijo de 4096 bytes más una cola de token acotada; Java optimizado también emplea un búfer fijo. Todos realizan O(N) comparaciones geométricas.

La admisión sigue los [criterios compartidos](../../RATING_CRITERIA.md), con parejas de medidas de cada fuente y entorno. Para un candidato estrictamente por debajo de 1024 KB se compara solo tiempo. Las bases se conservan por corrección y legibilidad; una base admisible cubre su familia sin duplicado. Distintos entornos y un solo tic no demuestran una aceleración algorítmica causal.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1572_geometry.cpp](1572_geometry.cpp) | G++ 13.2 x64 | geometry | O(N) | AC | 0.015 s | 128 KB | 11287799 |
| [1572_geometry.go](1572_geometry.go) | Go 1.14 x64 | geometry | O(N) | AC | 0.031 s | 1072 KB | 11287801 |
| [1572_geometry.java](1572_geometry.java) | Java 1.8 | geometry | O(N) | AC | 0.140 s | 1776 KB | 11287805 |
| [1572_geometry.py](1572_geometry.py) | Python 3.12 x64 | geometry | O(N) | AC | 0.093 s | 384 KB | 11287803 |
| [1572_geometry.rs](1572_geometry.rs) | Rust 1.75 x64 | geometry | O(N) | AC | 0.031 s | 228 KB | 11287810 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1572_geometry_optimized.java](1572_geometry_optimized.java) | Java 1.8 | geometry | O(N) | AC | 0.078 s | 340 KB | 11304529 |
| [1572_geometry_optimized.py](1572_geometry_optimized.py) | Python 3.12 x64 | geometry | O(n) time; O(1) state plus bounded token buffers | AC | 0.078 s | 720 KB | 11325457 |

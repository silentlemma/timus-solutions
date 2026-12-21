# 1779. Un grafo sin tres grados iguales

[Timus 1779](https://acm.timus.ru/problem.aspx?space=1&num=1779) · dificultad 344 · constructive

Problema original de Ivan Burmistrov, del XV Campeonato Abierto por Equipos de Programación de la Universidad Estatal de los Urales.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Construir un grafo de amistades entre n estudiantes en el que no haya
tres estudiantes con el mismo número de amigos, o informar de que no
existe.

Límite de tiempo: 0.5 segundos. Memoria: 64 MB.

## Entrada

n (3 ≤ n ≤ 200).

## Salida

Imprime el número k de amistades en la primera línea. En cada una de las k líneas siguientes escribe los números de los dos estudiantes de una pareja. Los estudiantes se numeran del 1 al n. Grafo no dirigido, sin bucles ni pares no ordenados repetidos; cada grado, incluido cero, aparece como mucho dos veces. Se admite cualquier grafo válido. Para imposibilidad se prescribe solo -1; nuestra construcción demuestra existencia para todo n legal.

## Evaluación

El verificador exige la cantidad k en una línea y exactamente k líneas de dos extremos. Admite dígitos decimales sin signo, ceros iniciales y espacios adicionales dentro de cada línea. Comprueba los límites, rechaza bucles y pares no ordenados repetidos y cuenta las frecuencias de los grados de los n vértices, incluidos los aislados. El orden y la orientación de las aristas pueden variar. Solo una referencia que contiene únicamente −1 exige una sola línea con -1. En ese caso se confía en la referencia sin demostrar la imposibilidad. Hay construcción para todo n válido.

## Ejemplos

### Ejemplo 1

Entrada:

```
8
```

Salida:

```
12
1 2
1 3
1 4
1 5
1 6
1 7
2 3
2 4
2 5
2 6
3 4
3 5
```

## Solución

Conecta i < j si i + j > n. Los i candidatos a vecinos de i van de n−i+1 a n. Se excluye el propio i si y solo si 2i > n, así que el grado es dᵢ = i − [2i > n]. Cada grado de 1 a n−1 aparece una vez salvo ⌊n/2⌋, que aparece dos veces. Existe un grafo para todo n válido. La mitad de la suma de grados da k = ⌊n/2⌋·⌈n/2⌉ = ⌊n²/4⌋, como máximo 10000 aristas. Si n = 2h hay h² aristas y si n = 2h+1 hay h(h+1).

Las versiones básicas examinan como máximo n(n−1)/2 ≤ 19900 pares y usan O(n²) tiempo y espacio. C++ y Go guardan arreglos de pares, Java usa StringBuilder, Python conserva los pares, las líneas y el texto concatenado, y Rust guarda un vector de pares y la salida formateada. Cada extremo ocupa hasta tres cifras y la cantidad de aristas hasta cinco. Al conservar la línea de entrada se añade O(I) espacio para sus I bytes.

El ejemplo para n = 8 usa el grafo complementario con i + j ≤ 8. Sus 12 aristas dan grados 6, 5, 4, 3, 3, 2, 1, 0. Se admite un estudiante aislado. Los programas producen 16 aristas. El verificador acepta ambos grafos.

## Soluciones optimizadas

Rust calcula el número de aristas como ⌊n/2⌋·⌈n/2⌉ y para cada i imprime los j desde max(i+1, n−i+1) hasta n. Así enumera exactamente los pares con i < j e i + j > n sin guardarlos.

Estas diferencias se observan al comparar los registros de las tablas con las versiones básicas. Un solo intervalo del reloj no demuestra una aceleración reproducible.

- **Rust** — mismo tiempo, menos memoria.

## Notas por lenguaje

La versión optimizada escribe las aristas con un búfer y solo necesita espacio constante para enumerarlas. La línea de entrada ocupa O(I) bytes.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1779_constructive.cpp](1779_constructive.cpp) | G++ 13.2 x64 | constructive | O(n^2) | AC | 0.015 s | 268 KB | 11328303 |
| [1779_constructive.go](1779_constructive.go) | Go 1.14 x64 | constructive | O(n^2) | AC | 0.015 s | 2140 KB | 11289749 |
| [1779_constructive.java](1779_constructive.java) | Java 1.8 | constructive | O(n^2) | AC | 0.109 s | 2568 KB | 11289754 |
| [1779_constructive.py](1779_constructive.py) | Python 3.12 x64 | constructive | O(n^2) | AC | 0.093 s | 1952 KB | 11289751 |
| [1779_constructive.rs](1779_constructive.rs) | Rust 1.75 x64 | constructive | O(n^2) | AC | 0.015 s | 644 KB | 11289755 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1779_constructive_optimized.rs](1779_constructive_optimized.rs) | Rust 1.75 x64 | constructive | O(n²) | AC | 0.015 s | 216 KB | 11310555 |

# 1671. Componentes tras eliminar aristas

[Timus 1671](https://acm.timus.ru/problem.aspx?space=1&num=1671) · dificultad 105 · dsu

Problema original de Dmitry Poletaev (preparado por Alex Samsonov), del Ural SU Contest en el campus de verano de Petrozavodsk, agosto de 2008.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un grafo no dirigido tiene N vértices y M aristas. Elimina Q aristas distintas en el orden indicado e informa del número de componentes conexas después de cada eliminación.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

La primera línea contiene N y M (2 ≤ N ≤ 100000, 1 ≤ M ≤ 100000). Cada una de las M líneas siguientes contiene dos extremos distintos numerados de 1 a N. Las aristas se numeran de 1 a M en orden de entrada. La siguiente línea contiene Q (1 ≤ Q ≤ M); la última contiene los Q índices distintos de las aristas que se eliminan, en ese orden.

## Salida

Los Q números de trozos, separados por espacios.

## Evaluación

La suite compara exactamente los tokens. Los casos guardados tienen respuestas almacenadas; los generados usan la referencia C++ legible con DSU inversa. Recontar componentes mediante búsqueda tras cada borrado es una validación independiente, pero este manifiesto no la ejecuta.

## Ejemplos

### Ejemplo 1

Entrada:

```
5 5
1 2
1 2
2 3
3 1
4 5
4
1 3 4 5
```

Salida:

```
2 2 3 4
```

### Ejemplo 2

Entrada:

```
4 1
2 4
1
1
```

Salida:

```
4
```

## Solución

Seguir los cortes es difícil, pero unir es fácil con una estructura de
conjuntos disjuntos, así que el proceso se recorre al revés. Se empieza
por la telaraña tras todos los cortes: se unen todos los hilos que nunca
se rompen. Luego se recorren los cortes del último al primero: el número
actual de trozos es la respuesta tras ese corte, y después el hilo vuelve
a su sitio. Cada unión de dos conjuntos distintos baja la cuenta en uno.
Con compresión de caminos es `O((N + M) log N)`.

Memoria: DSU guarda N+1 padres, los extremos 2 M etiquetas, las marcas M flags y los cortes/respuestas O(Q) elementos. Las estructuras auxiliares de grafo/DSU usan O(N+M+Q)=O(N+M), pues Q≤M; no es O(N) para todo el algoritmo. Las versiones didácticas guardan respuestas aparte. Reutilizar cortes procesados ahorra ese contenedor de Q elementos sin cambiar el orden espacial. Todos los find son iterativos, sin pila recursiva O(N). Los búferes de entrada y salida formateada se detallan abajo.

Detalles a tener en cuenta:

- los mismos dos nudos pueden estar unidos por varios hilos, y romper
  uno de ellos no cambia nada (prueba 03);
- la respuesta tras un corte es la cuenta antes de devolver ese hilo.

## Soluciones optimizadas

La solución optimizada en C++ analiza los números a mano en bloques de
8 KB leídos con `fread` en lugar de llamar a `scanf` para cada uno, une
por tamaño, con la raíz guardando el tamaño de su conjunto con signo
menos, para que los árboles sigan siendo bajos, escribe cada respuesta
sobre el corte al que pertenece una vez procesado ese corte en lugar de
usar un segundo arreglo, e imprime las respuestas con `printf` en lugar
de reunirlas en una cadena: versión optimizada en C++.

La solución optimizada en Go analiza los números byte a byte desde un
lector con búfer de 64 KB y los imprime con `strconv` a través de un
escritor de 64 KB, en lugar de usar `fmt.Fscan` y `fmt.Fprint`; la unión
de conjuntos es la misma: versión optimizada en Go.

La solución optimizada en Java analiza los números a mano en bloques de
8 KB en lugar de usar `StreamTokenizer`, une por tamaño, con la raíz
guardando el tamaño de su conjunto con signo menos, para que los árboles
sigan siendo bajos, escribe cada respuesta sobre el corte al que
pertenece una vez procesado ese corte en lugar de usar un segundo
arreglo, e imprime los dígitos a través de un búfer de bytes de 8 KB en
lugar de reunir la salida en un `StringBuilder`:
versión optimizada en Java.

La solución alternativa en Python lee la entrada línea a línea y guarda
los extremos de los hilos y los cortes en arreglos de enteros sin signo
de 32 bits, que bastan porque no pasan de 100000, en lugar de conservar
cada token de la entrada como cadena de bytes; une por tamaño, con la
raíz guardando el tamaño de su conjunto con signo menos, para que los
árboles sigan siendo bajos, y escribe cada respuesta sobre el corte al
que pertenece una vez procesado ese corte en lugar de construir una
segunda lista: versión alternativa en Python.

La solución optimizada en Rust analiza los números directamente desde
los bytes de la entrada en lugar de reunirlos antes en un vector, guarda
los hilos como pares de `u32` y los padres como `i32`, que bastan porque
N y M no pasan de 100000, en lugar de `usize`, une por tamaño, con la
raíz guardando el tamaño de su conjunto con signo menos, para que los
árboles sigan siendo bajos, escribe cada respuesta sobre el corte al que
pertenece una vez procesado ese corte e imprime con un `BufWriter` en
lugar de unir un vector de cadenas: versión optimizada en Rust.

### Mejora medida

Cada implementación conservada tiene su propio Accepted; los roles optimizados siguen la política compartida de implementaciones. Se conservan los fuentes básicos. Una reducción negativa indica mayor coste. El asterisco solo se refiere al objetivo de clasificación.

- versión optimizada en C++: reducción de tiempo +83.42%; reducción de
  memoria +50.73%; base: versión básica en C++.

- versión optimizada en Go: reducción de tiempo +81.87%; reducción de
  memoria +21.86%; base: versión básica en Go.

- versión optimizada en Java: reducción de tiempo +10.71%; reducción de
  memoria +67.75%; base: versión básica en Java.

- versión alternativa en Python: reducción de tiempo -4.57%; reducción de
  memoria +70.52%; base: versión básica en Python.

- versión optimizada en Rust: reducción de tiempo +32.61%; reducción de
  memoria +65.71%; base: versión básica en Rust.

## Notas por lenguaje

Todas las versiones didácticas comprimen caminos sin unión por tamaño: O((N+M) log N) es una cota amortizada conservadora con inicialización y Q≤M cortes. Go alternativo conserva esa DSU sin balanceo y un slice de respuestas aparte; mejora E/S decimal con búfer. C++/Java/Python/Rust alternativos combinan compresión y unión por tamaño, con O((N+M) α(N)) amortizado de DSU; α es Ackermann inversa y esas cuatro celdas usan la cota más ajustada.

C++/Java alternativos leen bloques fijos de 8192 bytes; Go usa lector/escritor rellenables de 65536 bytes, no límite de entrada total. Python didáctico retiene todos los tokens de bytes; el alternativo usa `array("I")` para 2 M extremos y Q índices/respuestas (cuatro bytes por elemento en el juez), padres Python-int y M bytes de marcas. Solo tokeniza una línea a la vez, pero la última puede contener Q cortes y join materializa cadenas finales. Si I es entrada bruta, L línea más larga y B salida, Python/Rust read-all retienen O(I), las salidas reunidas O(B), y Python por líneas puede usar O(L+B) temporal. Rust alternativo aún conserva TODOS los bytes mediante read_to_end: evita el segundo vector entero, no los bytes. Extremos/cortes `u32`, padres `i32`, magnitudes≤100000.

Se usan los [criterios compartidos](../../RATING_CRITERIA.md) y las mediciones completas vinculadas al código en las tablas. Se conservan versiones didácticas. La cobertura se evalúa por lenguaje; una implementación opcional distinta puede conservar su marcador, pero cualquier estrella conservada impide el estado verde. Cada fuente etiquetada como optimizada necesita su propia calificación.

Las tablas siguen la [política de implementaciones](../../IMPLEMENTATION_POLICY.md). La básica conserva soluciones legibles y algoritmos diferentes útiles; una base que cumple ya cubre su lenguaje. Las filas optimizadas se eligen primero por tiempo registrado y luego por menor memoria a igual tiempo. Los nombres históricos no determinan el papel en la tabla.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1671_dsu.cpp](1671_dsu.cpp) | G++ 13.2 x64 | dsu | O((N + M) log N) | AC | 0.187 s | 2736 KB | 11304020 |
| [1671_dsu.go](1671_dsu.go) | Go 1.14 x64 | dsu | O((N + M) log N) | AC | 0.171 s | 7576 KB | 11304036 |
| [1671_dsu.java](1671_dsu.java) | Java 1.8 | dsu | O((N + M) log N) | AC | 0.140 s | 6400 KB | 11304022 |
| [1671_dsu.py](1671_dsu.py) | Python 3.12 x64 | dsu | O((N + M) log N) | AC | 0.328 s | 35904 KB | 11304037 |
| [1671_dsu.rs](1671_dsu.rs) | Rust 1.75 x64 | dsu | O((N + M) log N) | AC | 0.046 s | 11480 KB | 11304038 |
| [1671_dsu_parsing.py](1671_dsu_parsing.py) | Python 3.12 x64 | dsu | O((N + M) α(N)) | AC | 0.343 s | 10584 KB | 11304034 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1671_dsu_optimized.cpp](1671_dsu_optimized.cpp) | G++ 13.2 x64 | dsu | O((N + M) α(N)) | AC | 0.031 s | 1348 KB | 11304032 |
| [1671_dsu_optimized.go](1671_dsu_optimized.go) | Go 1.14 x64 | dsu | O((N + M) log N) | AC | 0.031 s | 5920 KB | 11304261 |
| [1671_dsu_optimized.java](1671_dsu_optimized.java) | Java 1.8 | dsu | O((N + M) α(N)) | AC | 0.125 s | 2064 KB | 11304033 |
| [1671_dsu_optimized.rs](1671_dsu_optimized.rs) | Rust 1.75 x64 | dsu | O((N + M) α(N)) | AC | 0.031 s | 3936 KB | 11304035 |

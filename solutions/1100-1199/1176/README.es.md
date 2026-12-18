# 1176. Tender todos los canales de un solo sentido que faltan en un viaje de ida y vuelta

[Timus 1176](https://acm.timus.ru/problem.aspx?space=1&num=1176) · dificultad 335 · graphs

Problema original de Pavel Atnashev, del Tercer Concurso Individual de Programación de la Universidad Estatal de los Urales, Ekaterimburgo, 16 de febrero de 2002.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

`N ≤ 1000` planetas tienen algunos canales de un solo sentido, dados como
matriz de adyacencia. Cada par ordenado de planetas distintos necesita un
canal. Un constructor empieza en el planeta `A`, solo puede moverse
tendiendo un canal nuevo, debe tender exactamente los que faltan y volver
a `A`. Faltan como mucho 32 000 canales y se garantiza una solución. Hay
que imprimir los canales en el orden en que se tienden.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

Primera línea: enteros N, A, 1<=A<=N<=1000. Siguen N filas de
N enteros binarios. Entrada (i,j)=1 indica canal existente i→j,
0 indica ausente. Se construyen solo ceros fuera de diagonal,
ignorando esta. Etiquetas 1..N, hasta 32000 canales dirigidos
ausentes y ruta cerrada desde A garantizada.

## Salida

Los canales tendidos, un par `desde hasta` por línea.

## Evaluación

Se acepta cualquier orden que sea un recorrido de `A` de vuelta a `A` que
use cada canal que falta exactamente una vez y nada más.

## Ejemplos

### Ejemplo 1

Entrada:

```
5 3
0 0 1 1 1
1 0 0 1 1
0 1 0 0 1
1 1 1 0 0
1 1 0 1 0
```

Salida:

```
3 1
1 2
2 3
3 4
4 5
5 3
```

## Solución

La ruta del constructor es un recorrido cerrado por todos los canales que
faltan, cada uno una vez: un circuito de Euler del grafo de canales que
faltan. Se promete una solución, así que cada planeta tiene tantos
canales que faltan de salida como de entrada, y los que tienen alguno son
alcanzables desde `A`.

El algoritmo de Hierholzer construye el circuito con una pila explícita.
Desde el planeta en la cima de la pila se sigue por canales sin usar.
Cuando a un planeta no le queda ninguno, se saca y pasa a la respuesta.
Los planetas salen en orden inverso del circuito, con cada lazo lateral
insertado donde se encontró. `O(N² + M)`, donde domina leer la matriz.

Sean M canales ausentes, I bytes de entrada. Adyacencias usan
O(N+M) palabras, índices O(N), pila Hierholzer hasta M+1 vértices.
Las bases guardan además O(M) vértices del circuito; la pila no
queda limitada a O(N). Python retiene entrada completa, O(N²)
referencias a tokens más I bytes; Rust simple conserva su String.
Otros lectores nativos no guardan la matriz completa. Cadenas/listas
de salida pueden retener O(M) registros u O(M log(N+1)) caracteres;
N<=1000 limita etiquetas a cuatro cifras. Optimizados nativos en
grafo inverso emiten con búfer acotado sin arreglo final de circuito,
pero siguen usando O(N+M) para grafo/pila. Coste por bytes
O(I+N+M); el habitual O(N²+M) cuenta entradas binarias de matriz.

Detalles a tener en cuenta:

- un millón de entradas requiere E/S con búfer; guardar toda
  la entrada en memoria es opcional;
- la diagonal no es un canal que falte;
- si no falta nada, la respuesta está vacía;
- un recorrido recursivo podría bajar 32 000 niveles, de ahí la pila
  explícita.

Cada ruta impresa se comprobó contra los canales que faltan en 100
imperios pequeños aleatorios y en otros generados con mil planetas y
32 000 canales que faltan.

## Soluciones optimizadas

Las versiones en C++, Go y Rust guardan listas de canales entrantes que faltan y ejecutan el algoritmo de Hierholzer sobre el grafo invertido. Al extraer elementos de la pila se invierte el circuito de ese grafo, así que cada pareja consecutiva de planetas ya da un canal en el sentido pedido y se puede imprimir de inmediato. Los números de planeta caben en 16 bits. Leer la matriz y construir la ruta sigue costando O(N² + M).

Rigen los [criterios compartidos](../../RATING_CRITERIA.md). La caché
ligada a fuentes confirma bases Java/Python, ambos Go/Rust y
C++ optimizado. C++ simple sigue didáctico aunque falle tiempo.
Python con 18940 KB cumple ambas métricas bajo comparación pequeña
de versión exacta, no puesto ordinario. Java y bases Go/Rust
necesitan ambas métricas; bajo 1024 KB solo tiempo. Las filas
didácticas no tienen estrellas y no se duplican bases aptas.

## Notas por lenguaje

Estas notas describen las implementaciones sencillas.

- C++ y Rust leen la matriz con sus medios habituales, Go con un escáner
  de palabras, Java con un lector de bytes escrito a mano y Python
  partiendo toda la entrada de una vez.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1176_graphs.cpp](1176_graphs.cpp) | G++ 13.2 x64 | graphs | O(N² + M) | AC | 0.531 s | 368 KB | 11283205 |
| [1176_graphs.go](1176_graphs.go) | Go 1.14 x64 | graphs | O(N² + M) | AC | 0.062 s | 5968 KB | 11283209 |
| [1176_graphs.java](1176_graphs.java) | Java 1.8 | graphs | O(N² + M) | AC | 0.156 s | 2608 KB | 11283233 |
| [1176_graphs.py](1176_graphs.py) | Python 3.12 x64 | graphs | O(N² + M) | AC | 0.203 s | 18940 KB | 11283224 |
| [1176_graphs.rs](1176_graphs.rs) | Rust 1.75 x64 | graphs | O(N² + M) | AC | 0.031 s | 3560 KB | 11283239 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1176_graphs_optimized.cpp](1176_graphs_optimized.cpp) | G++ 13.2 x64 | graphs | O(N² + M) | AC | 0.062 s | 340 KB | 11310387 |
| [1176_graphs_optimized.go](1176_graphs_optimized.go) | Go 1.14 x64 | graphs | O(N² + M) | AC | 0.031 s | 1180 KB | 11310389 |
| [1176_graphs_optimized.rs](1176_graphs_optimized.rs) | Rust 1.75 x64 | graphs | O(N² + M) | AC | 0.031 s | 364 KB | 11310388 |

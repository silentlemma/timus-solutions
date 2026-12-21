# 1320. Descomposición de un grafo

[Timus 1320](https://acm.timus.ru/problem.aspx?space=1&num=1320) · dificultad 283 · dsu

Problema original con idea de Alexander Petrov, preparado por Alexander Petrov y Leonid Volkov, del Octavo Campeonato Estudiantil por Equipos de Programación de los Urales, Ekaterimburgo, 11–16 de marzo de 2004.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un grafo simple tiene un número par de aristas, de 2 a 1050, con
vértices numerados de 1 a 1000. Hay que decidir si sus aristas se
pueden repartir en pares de aristas adyacentes, es decir, con un
vértice común.

Límite de tiempo: 0,5 segundos. Límite de memoria: 64 MB.

## Entrada

Las aristas, cada una como un par de números de vértice, hasta el final
de la entrada. No hay lazos ni aristas repetidas.

## Salida

1 si ese reparto existe, si no 0.

## Evaluación

Se compara la respuesta entera como un único token. Se ignoran los espacios en blanco alrededor.

## Ejemplos

### Ejemplo 1

Entrada:

```
10 12
12 14
14 16
16 18
18 20
20 10
```

Salida:

```
1
```

### Ejemplo 2

Entrada:

```
10 12
12 14
14 10
16 18
18 20
20 16
```

Salida:

```
0
```

## Solución

Dos aristas adyacentes siempre están en la misma componente conexa, así
que cada componente necesita un número par de aristas. Eso también
basta: un grafo conexo con un número par de aristas siempre se puede
repartir. Se toma un árbol de búsqueda en profundidad y se tratan los
vértices desde los más profundos hacia arriba. En un vértice v, las
aristas libres en v, salvo la que va al padre, se emparejan entre sí;
si sobra una, se empareja con la arista al padre, y si no, la arista al
padre queda libre para el padre. Ningún vértice salvo la raíz deja
aristas libres por debajo, y en la raíz las aristas libres se emparejan
entre sí, lo que es posible porque el total es par.

Así que la respuesta solo necesita el número de aristas de cada
componente. Una unión de conjuntos disjuntos sobre los vértices lo
guarda en cada raíz: al unir dos componentes se suman sus cuentas, y
cada arista suma uno. Al final se comprueba que cada raíz tenga una
cuenta par. Aquí V es el rango de vértices y M el número de aristas.
Las raíces se unen sin equilibrar por rango o tamaño, por lo que la
división de caminos a la mitad da una cota total segura de
`O(V + M log V)`, incluidas la inicialización y la comprobación final
de las raíces.

Detalles a tener en cuenta:

- El total de aristas es par, pero dos triángulos separados dan 0 (pruebas 02 y 06), igual que un triángulo y una arista aparte (prueba 10);
- no se da el número de aristas, la entrada simplemente termina;
- dos triángulos con un vértice común forman una sola componente de
  seis aristas y se pueden repartir (prueba 07).

Una construcción independiente con un bosque generador empareja aristas adyacentes en cada componente con un número par de aristas o identifica un componente con un número impar de aristas. Coincidió con la búsqueda exhaustiva de parejas en los 31 subgrafos no vacíos de K4 con un número par de aristas y en 456 grafos simples pequeños generados con semilla fija. Se comprobaron la función main de Python básico y la función decomposable de la versión optimizada en los 487 grafos. El programa optimizado completo, incluidas la entrada y salida directas y la terminación inmediata, también pasó las pruebas del repositorio en Python 3.12.

## Soluciones optimizadas

En cada raíz basta guardar la paridad del número de aristas. Una arista interna invierte un bit. Al unir componentes se aplica XOR a los dos bits y se invierte el resultado. Se acepta si no queda ninguna componente impar.

Estas diferencias se observan al comparar los registros de las tablas con las versiones básicas. Un solo intervalo del reloj no demuestra una aceleración reproducible.

- **Java** — menos tiempo, menos memoria.
- **Python** — menos tiempo, más memoria.
- **Go** — mismo tiempo, menos memoria.
- **Rust** — mismo tiempo, menos memoria.

## Notas por lenguaje

Go y Rust usan índices de padre compactos. Java codifica la paridad en la raíz. Python combina tamaño y paridad en una raíz negativa, aplica división de caminos (redirige cada vértice a su abuelo y avanza al padre anterior), une por tamaño y cuenta las componentes impares. Para V vértices, M aristas e I bytes de entrada, Python usa O(V+I) espacio y O(I+(V+M)α(V)) tiempo amortizado incluido el análisis de la entrada.

La versión optimizada de Python escribe los dos bytes de la respuesta directamente en el descriptor 1, sin pasar por el búfer de texto. Después, `_exit(0)` omite la limpieza normal del intérprete y los manejadores de salida. El tiempo medido incluye los cambios en los conjuntos disjuntos y en la entrada y salida.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1320_dsu.cpp](1320_dsu.cpp) | G++ 13.2 x64 | dsu | O(V + M log V) | AC | 0.015 s | 184 KB | 11284943 |
| [1320_dsu.go](1320_dsu.go) | Go 1.14 x64 | dsu | O(V + M log V) | AC | 0.015 s | 1112 KB | 11284944 |
| [1320_dsu.java](1320_dsu.java) | Java 1.8 | dsu | O(V + M log V) | AC | 0.109 s | 420 KB | 11284946 |
| [1320_dsu.py](1320_dsu.py) | Python 3.12 x64 | dsu | O(V + M log V) | AC | 0.093 s | 656 KB | 11284945 |
| [1320_dsu.rs](1320_dsu.rs) | Rust 1.75 x64 | dsu | O(V + M log V) | AC | 0.015 s | 264 KB | 11284947 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1320_dsu_optimized.java](1320_dsu_optimized.java) | Java 1.8 | dsu | O((V+M) log V) amortized; O(V) storage | AC | 0.093 s | 408 KB | 11310097 |
| [1320_dsu_optimized.py](1320_dsu_optimized.py) | Python 3.12 x64 | dsu | O((V+E) alpha(V)) amortized; O(V+I) storage | AC | 0.078 s | 816 KB | 11344052 |
| [1320_dsu_optimized.go](1320_dsu_optimized.go) | Go 1.14 x64 | dsu | O(EV+V) time; O(V) space | AC | 0.015 s | 336 KB | 11325655 |
| [1320_dsu_optimized.rs](1320_dsu_optimized.rs) | Rust 1.75 x64 | dsu | O(EV+V) time; O(V) space | AC | 0.015 s | 68 KB | 11325501 |

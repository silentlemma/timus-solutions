# 1207. Una recta por dos puntos que parte en dos el resto

[Timus 1207](https://acm.timus.ru/problem.aspx?space=1&num=1207) · dificultad 117 · geometry

Problema original de Pavel Atnashev, del Concurso por Equipos de la Universidad Estatal de los Urales, marzo de 2002.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Hay un número par `4 ≤ N ≤ 10000` de puntos con coordenadas enteras de
valor absoluto hasta `10⁶`, sin tres en una misma recta. Hay que elegir
dos de modo que la recta que pasa por ellos divida los demás puntos en
dos mitades del mismo tamaño.

Límite de tiempo: 0.5 segundos. Límite de memoria: 64 MB.

## Entrada

`N` en la primera línea y luego `N` líneas, cada una con las
coordenadas `x y` de un punto.

## Salida

Imprima dos índices de puntos distintos, numerados desde 1 en orden de entrada: el primer par es el punto 1 y el último el N. Su recta debe dejar (N−2)/2 puntos restantes a cada lado.

## Evaluación

Sirven muchos pares, así que se aceptan dos puntos distintos cualesquiera
si su recta deja `(N − 2)/2` puntos a cada lado.

## Ejemplos

### Ejemplo 1

Entrada:

```
6
3 9
-2 4
1 1
-3 9
2 4
-1 1
```

Salida:

```
1 6
```

## Solución

Se toma el punto más bajo, y el de más a la izquierda si dos comparten
la menor altura. Todos los demás están por encima o a su derecha a la
misma altura, dentro de media vuelta, así que se pueden ordenar por el
ángulo a su alrededor usando solo el signo del producto vectorial, sin
coma flotante. En ese orden, todos los puntos antes del `k`-ésimo quedan
a un lado de la recta del punto más bajo al `k`-ésimo, y todos los de
después al otro. Con `N − 1` puntos restantes, el que ocupa el índice
`(N − 2)/2` contando desde cero tiene `(N − 2)/2` antes y después.
`O(N log N)`.

Todas las versiones guardan O(N) coordenadas e índices/claves.

Espacio de las implementaciones conservadas, incluyendo entrada y salida: Python/Rust (básicas): `O(I+N)`; Java (alternativa separada conservada): `O(N)`; Python (alternativa separada conservada): `O(N+L)`. I indica bytes de entrada; N/n es el número de elementos, D el número de dígitos o nombres distintos definido arriba, L la longitud de texto/línea correspondiente y B un búfer fijo o del token más largo. Los campos canónicos acotados pueden hacer constante la parte de entrada. El algoritmo matemático y las cotas temporales de las tablas no cambian.

Detalles a tener en cuenta:

- con un pivote arbitrario, los rayos pueden abarcar más de media
  vuelta y romper el orden;
- los productos vectoriales llegan a `4·10¹²`, más de 32 bits;
- un comparador debe devolver «igual» al comparar un elemento consigo
  mismo, o algunas rutinas de ordenación lo rechazan.

Cada respuesta se comprobó contando los puntos de cada lado, y una
solución escrita aparte pasa el mismo verificador en todas las pruebas.

## Soluciones optimizadas

La solución optimizada en Java guarda las coordenadas en arreglos `int`,
ya que no pasan de `10⁶` en valor absoluto, ordena un arreglo de índices
primitivos con un heapsort propio en lugar de ordenar índices `Integer`
empaquetados con una lambda, calcula los productos cruzados en `long` y
analiza la entrada a mano en bloques de 4 KB en lugar de usar
`BufferedReader` y `StringTokenizer`: {versión optimizada en Java}.

La solución optimizada en Python calcula una sola vez una clave entera
para cada punto y ordena por las claves en lugar de llamar `O(N log N)`
veces a un comparador escrito en Python. La clave es `−dx/dy`
multiplicado por `2⁴²` y redondeado hacia abajo, con `dx`, `dy` los
desplazamientos respecto al pivote; `−dx/dy` crece con el ángulo visto
desde el pivote. Los desplazamientos no pasan de `2·10⁶` en valor
absoluto, así que dos fracciones distintas difieren al menos en
`1/(2·10⁶)²`, y `2⁴²` supera `(2·10⁶)²`, de modo que las claves
redondeadas siguen siendo distintas y en el mismo orden; los puntos a la
altura del pivote reciben una clave menor que todas las demás. Las
coordenadas se leen línea a línea en arreglos de enteros de 32 bits:
{versión optimizada en Python}.

## Notas por lenguaje

- Python ordena con `functools.cmp_to_key`; Java ordena índices
  envueltos con una lambda que usa `Long.compare`.

Las implementaciones básicas legibles ya proporcionan cobertura que cumple los criterios con fuentes verificadas para Rust; esas familias no necesitan otro archivo rápido. Las tablas conservan el Accepted propio y las mediciones emparejadas de cada implementación restante.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1207_geometry.cpp](1207_geometry.cpp) | G++ 13.2 x64 | geometry | O(N log N) | AC | 0.015 s | 296 KB | 11283603 |
| [1207_geometry.go](1207_geometry.go) | Go 1.14 x64 | geometry | O(N log N) | AC | 0.046 s | 1512 KB | 11283604 |
| [1207_geometry.java](1207_geometry.java) | Java 1.8 | geometry | O(N log N) | AC | 0.171 s | 5544 KB | 11283609 |
| [1207_geometry.py](1207_geometry.py) | Python 3.12 x64 | geometry | O(N log N) | AC | 0.140 s | 3516 KB | 11283608 |
| [1207_geometry.rs](1207_geometry.rs) | Rust 1.75 x64 | geometry | O(N log N) | AC | 0.031 s | 908 KB | 11283610 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1207_geometry_optimized.java](1207_geometry_optimized.java) | Java 1.8 | geometry | O(N log N) | AC | 0.109 s | 636 KB | 11304352 |
| [1207_geometry_optimized.py](1207_geometry_optimized.py) | Python 3.12 x64 | geometry | O(N log N) | AC | 0.093 s | 1780 KB | 11304354 |

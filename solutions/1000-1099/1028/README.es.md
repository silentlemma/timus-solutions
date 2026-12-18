# 1028. Contar los puntos por debajo y a la izquierda de cada punto

[Timus 1028](https://acm.timus.ru/problem.aspx?space=1&num=1028) · dificultad 265 · fenwick, segment_tree

Problema original del III Campeonato Universitario por Equipos de Programación de los Urales, 1999.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Se dan `N` puntos distintos, `1 ≤ N ≤ 15000`, con coordenadas enteras `0 ≤ x, y ≤ 32000`, ordenados por `y` creciente y por `x` creciente al empatar `y`. El nivel de un punto es el número de otros puntos con `x' ≤ x` e `y' ≤ y`. Cuenta los puntos de cada nivel desde 0 hasta `N − 1`. Tiempo: 0,25 segundos. Memoria: 64 MB.

## Entrada

`N`, seguido de `N` líneas `x y` en el orden indicado, sin puntos coincidentes.

## Salida

`N` líneas con los recuentos de los niveles 0, 1, …, `N − 1`.

## Evaluación

La salida se compara token a token; los espacios en blanco extra no importan.

## Ejemplos

### Ejemplo 1

Entrada:

```
6
2 0
6 0
0 2
4 2
4 4
1 6
```

Salida:

```
2
2
1
1
0
0
```

### Ejemplo 2

Entrada:

```
1
32000 32000
```

Salida:

```
1
```

## Solución

Al llegar un punto, todos los anteriores ya cumplen `y′ ≤ y`. Uno
posterior tiene mayor `y`, o la misma `y` con mayor `x`, así que no puede
contribuir. El nivel es el número de puntos anteriores con `x′ ≤ x`.

Mantén frecuencias en un Fenwick sobre `x = 0..32000`. Desplaza `x` en
uno para indexar desde 1: consulta el prefijo hasta `x + 1`, incrementa
la casilla del nivel e inserta después el punto. Cada celda Fenwick
guarda un sufijo de su prefijo de índices; borrar sucesivamente el bit
activo más bajo divide la consulta en intervalos disjuntos. La inserción
actualiza exactamente los intervalos que contienen ese índice. La
consulta cuenta así los puntos requeridos; consultar antes de insertar
excluye el propio punto. Los de igual `y` también se insertan de inmediato,
sin esperar al final del grupo: los anteriores de esa fila deben contar.

Tiempo `O(C + N log C)`, `C = 32001`, y `O(C + N)` celdas para árbol e
histograma. Se conserva el árbol de segmentos C++ original: consulta
`[0, x + 1)` e inserta `x` con el mismo argumento de orden. Tiene la misma
cota asintótica, pero un árbol mayor. Las seis fuentes Accepted originales
se conservan sin cambiar sus bytes.

El término `C` cuenta inicializar el árbol a cero antes de procesar puntos.
`C` es fijo aquí; la cota ampliada expone esa preparación cuando el dominio
de coordenadas se trata como parámetro.

## Soluciones optimizadas

C++ y Rust usan enteros sin signo de 16 bits para el árbol de Fenwick y el histograma. Cada contador está acotado por N ≤ 15000. La suma de prefijo usa un acumulador más ancho. Con el tamaño máximo los dos arreglos ocupan 2 × (32002 + 15000) = 94004 bytes, sin contar la E/S ni el coste del asignador. El tiempo es O(C + N log C) y hay O(C + N) contadores.

## Notas por lenguaje

La versión compacta de C++ lee con un búfer pequeño. Ambas versiones de Rust conservan el texto de entrada. La básica reúne los números en un vector y construye la cadena completa de salida. La compacta analiza los números bajo demanda y usa un búfer de salida. Python conserva los tokens, referencias a las abscisas y la cadena final. Hay que sumar estos búferes al espacio de los contadores.

En las ejecuciones registradas, los árboles de Fenwick compactos de C++ y Rust redujeron tanto el tiempo como la memoria frente a sus versiones básicas.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1028_fenwick.cpp](1028_fenwick.cpp) | G++ 13.2 x64 | fenwick | O(C + N log C), C = 32001 | AC | 0.031 s | 348 KB | 11278320 |
| [1028_fenwick.go](1028_fenwick.go) | Go 1.14 x64 | fenwick | O(C + N log C), C = 32001 | AC | 0.046 s | 1512 KB | 11278322 |
| [1028_fenwick.java](1028_fenwick.java) | Java 1.8 | fenwick | O(C + N log C), C = 32001 | AC | 0.093 s | 888 KB | 11278326 |
| [1028_fenwick.py](1028_fenwick.py) | Python 3.12 x64 | fenwick | O(C + N log C), C = 32001 | AC | 0.109 s | 3644 KB | 11278325 |
| [1028_fenwick.rs](1028_fenwick.rs) | Rust 1.75 x64 | fenwick | O(C + N log C), C = 32001 | AC | 0.031 s | 1076 KB | 11278327 |
| [1028_segment_tree.cpp](1028_segment_tree.cpp) | G++ 13.2 x64 | segment_tree | O(C + N log C), C = 32001 | AC | 0.031 s | 472 KB | 11278321 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1028_fenwick_optimized.cpp](1028_fenwick_optimized.cpp) | G++ 13.2 x64 | fenwick | O(C + N log C), C = 32001 | AC | 0.015 s | 228 KB | 11342436 |
| [1028_fenwick_optimized.rs](1028_fenwick_optimized.rs) | Rust 1.75 x64 | fenwick | O(C + N log C), C = 32001 | AC | 0.015 s | 584 KB | 11342440 |

# 1964. Intersección mínima a partir de cotas inferiores

[Timus 1964](https://acm.timus.ru/problem.aspx?space=1&num=1964) · dificultad 172 · math

Original problem from Open Ural FU Personal Contest 2013 | by Alexander Ipatov.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un universo contiene n elementos distintos y hay k subconjuntos. Solo
se conoce una cota inferior a_i para el tamaño del subconjunto i:
contiene al menos a_i elementos. Hallar el menor número posible de
elementos presentes en todos los k subconjuntos. Los solapamientos son
arbitrarios. Límites: 1 segundo, 64 MB.

## Entrada

Primera línea n,k, con 1≤n≤10⁹ y 2≤k≤20. La segunda da k enteros a_i,
cada uno entre 1 y n, ambos inclusive.

## Salida

Un entero: tamaño mínimo de la intersección de los k conjuntos.

## Evaluación

Las salidas se comparan token a token.

## Ejemplos

```
12 3
10 9 11
```

```
6
```

```
9 3
7 6 5
```

```
0
```

## Solución

En el primer ejemplo pueden faltar hasta 2, 3 y 1 elementos respectivamente. Con omisiones disjuntas quedan seis elementos comunes. En el segundo, las omisiones de tamaños 2, 3 y 4 pueden cubrir los nueve elementos.

Usar los complementos. Sea b_i=n−a_i: como máximo b_i elementos pueden
faltar del conjunto i. Un elemento está fuera de la intersección si falta
en algún conjunto. La unión de los complementos tiene tamaño a lo sumo
min(n,Σb_i), por lo que la intersección tiene tamaño al menos

max(0,n−Σb_i) = max(0,Σa_i−(k−1)n).

La cota se alcanza. Numerar cíclicamente los elementos 0,…,n−1 y dar
a cada complemento los siguientes b_i números consecutivos, volviendo
a cero al pasar n−1. Como b_i<n, cada complemento tiene exactamente
b_i elementos distintos y el conjunto original exactamente a_i. Estos
tamaños exactos satisfacen también las cotas inferiores.

Si Σb_i<n, los complementos son disjuntos y su unión tiene Σb_i
elementos. Si Σb_i≥n, el recorrido consecutivo visita los n elementos
y la unión es el universo. Se alcanza min(n,Σb_i) en ambos casos,
y por tanto la intersección alcanza la cota inferior.

No hace falta construir conjuntos en el programa: empezar con n,
restar cada n−a_i y reemplazar el resultado negativo por cero.

Las versiones básicas tardan O(k) y guardan k cotas inferiores. El acumulador ocupa O(1).

Las cotas son inferiores, no probabilidades ni sucesos independientes.
No basta el conjunto más pequeño ni sumar intersecciones por pares.
Limitar a cero el resultado negativo. La respuesta es como máximo n,
pero las sumas intermedias pueden acercarse a 20·10⁹ y las restas caer
por debajo de −2³¹: usar enteros de 64 bits con signo. Si todos los
a_i=n, la respuesta es n.

## Soluciones optimizadas

C++ usa entrada con formato de C y resta cada déficit al leerlo, con espacio de trabajo constante. Java sustituye Scanner por un lector con búfer y conserva el arreglo O(k). Ambos tardan O(k) y mejoran las dos medidas.

## Notas por lenguaje

Go y Rust usan enteros de 64 bits con signo y Python emplea enteros de precisión arbitraria. Python y Rust también guardan la entrada completa. Las tres versiones básicas ya cumplen los objetivos.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1964_math.cpp](1964_math.cpp) | G++ 13.2 x64 | math | O(k) | AC | 0.031 s | 408 KB | 11292204 |
| [1964_math.go](1964_math.go) | Go 1.14 x64 | math | O(k) | AC | 0.031 s | 1120 KB | 11292206 |
| [1964_math.java](1964_math.java) | Java 1.8 | math | O(k) | AC | 0.125 s | 1648 KB | 11304242 |
| [1964_math.py](1964_math.py) | Python 3.12 x64 | math | O(k) | AC | 0.078 s | 476 KB | 11304244 |
| [1964_math.rs](1964_math.rs) | Rust 1.75 x64 | math | O(k) | AC | 0.031 s | 236 KB | 11292211 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1964_math_optimized.cpp](1964_math_optimized.cpp) | G++ 13.2 x64 | math | O(k) | AC | 0.015 s | 108 KB | 11307259 |
| [1964_math_optimized.java](1964_math_optimized.java) | Java 1.8 | math | O(k) | AC | 0.093 s | 524 KB | 11307263 |

# 1200. Cuántos cuernos y pezuñas fabricar

[Timus 1200](https://acm.timus.ru/problem.aspx?space=1&num=1200) · dificultad 257 · math

Problema original de Magaz Asanov, del Concurso por Equipos de la Universidad Estatal de los Urales, marzo de 2002.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Cada cuerno da `A` rublos y cada pezuña `B` rublos, con
`-10000 ≤ A, B ≤ 10000` dados con dos decimales. Se pueden vender como
mucho `K ≤ 10000` artículos en total, y los extorsionadores cobran el
cuadrado del número de artículos de cada tipo. Hay que elegir `x` cuernos
e `y` pezuñas con `x + y ≤ K` que maximicen `A·x + B·y − x² − y²`; entre
los mejores planes, el de menos cuernos y luego el de menos pezuñas.

Límite de tiempo: 0.25 segundos. Límite de memoria: 64 MB.

## Entrada

La primera línea contiene los precios A y B con dos decimales y −10000 ≤ A, B ≤ 10000. La siguiente contiene la capacidad entera K, 1 ≤ K ≤ 10000.

## Salida

El mayor beneficio con dos decimales y luego `x` e `y`.

## Evaluación

El modo del repositorio es `lines`: importan el orden de líneas y la escritura exacta de sus tokens; se normalizan los espacios dentro de cada línea. La primera línea contiene el beneficio con dos decimales; la segunda, x e y. Se comparan tokens de texto esperados, no beneficios numéricos con tolerancia.

## Ejemplos

### Ejemplo 1

Entrada:

```
7.40 9.60
6
```

Salida:

```
33.20
2 4
```

## Solución

Convierte precios a kopeks enteros `a,b`. Maximiza
`P(x,y)=a·x+b·y−100(x²+y²)`, con enteros `x,y≥0`, `x+y≤K`.
No producir es válido, por lo que el óptimo es no negativo.

La base enumera cuernos `x=0..K`. Para cada `x`, la ganancia de pezuñas
es una parábola cóncava con vértice `b/200`, restringida a `0≤y≤K−x`.
Prueba los dos enteros vecinos del vértice, recortados al intervalo; si
es negativo, conviene cero. Todo `x` y su mejor `y` están incluidos, lo
que prueba el óptimo global. Recorre `x` y candidatos `y` crecientes y
actualiza solo por ganancia mayor: los empates conservan menos cuernos,
luego menos pezuñas. Las cinco soluciones aceptadas que recorren las cantidades de cuernos respetan este orden. Tiempo `O(K)`,
estado de trabajo constante más entrada/salida acotada.

Los beneficios se comparan en kopeks exactos. La proyección y las búsquedas de tamaño constante leen los dígitos decimales directamente. Las cinco versiones lineales redondean el precio
de dos decimales multiplicado por 100; para `|A|,|B|≤10000`, el error binario
es mucho menor que medio kopek y la conversión inicial es segura. Después
solo hay enteros. Para `K≤10000`, expresiones intermedias de valor absoluto
hasta `2·10¹⁰` y beneficio máximo `5·10⁹` kopeks requieren enteros nativos
con signo de 64 bits, no puntuaciones de 32 bits.

## Soluciones optimizadas

Java comprueba candidatos enteros próximos a los máximos independientes y sobre los ejes. En la diagonal limita el cociente entero y su sucesor a [0,K], sin tener que evaluar siempre los dos extremos. Rust incluye ambos extremos para x y busca el mejor valor factible de y para cada candidato x. Los beneficios se calculan en kopeks exactos y los empates se resuelven minimizando primero los cuernos y después las pezuñas.

Se redondea cada máximo independiente no negativo al entero más cercano, hacia abajo en caso de empate. Si la suma supera K, todo plan con capacidad libre puede aumentar una coordenada inferior a su máximo redondeado y mejorar estrictamente el beneficio. En x+y=K el máximo en x está en (a−b+200K)/400. Se limita a [0,K] y se elige el menor entero en caso de empate. PyPy aplica esta proyección directamente. Java y Rust evalúan un número acotado de candidatos, incluidos los vecinos del máximo de la frontera. Tiempo y espacio O(1) con estos límites.

## Notas por lenguaje

Java mejoró ambas medidas. Rust consumió menos memoria con el mismo tiempo. La tabla básica incluye el recorrido en CPython y la proyección en PyPy. La proyección ocupó menos memoria y tardó más en estas ejecuciones. Los distintos intérpretes también influyen en la comparación.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1200_math.cpp](1200_math.cpp) | G++ 13.2 x64 | math | O(K) | AC | 0.015 s | 156 KB | 11283537 |
| [1200_math.go](1200_math.go) | Go 1.14 x64 | math | O(K) | AC | 0.031 s | 1096 KB | 11283538 |
| [1200_math.java](1200_math.java) | Java 1.8 | math | O(K) | AC | 0.140 s | 2096 KB | 11283540 |
| [1200_math.py](1200_math.py) | Python 3.12 x64 | math | O(K) | AC | 0.093 s | 488 KB | 11283539 |
| [1200_math.rs](1200_math.rs) | Rust 1.75 x64 | math | O(K) | AC | 0.046 s | 260 KB | 11283542 |
| [1200_math_geometry.py](1200_math_geometry.py) | PyPy 3.10 x64 | math, geometry | O(1) | AC | 0.125 s | 284 KB | 11309374 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1200_math_geometry_optimized.java](1200_math_geometry_optimized.java) | Java 1.8 | math, geometry | O(1) | AC | 0.109 s | 868 KB | 11308035 |
| [1200_math_optimized.rs](1200_math_optimized.rs) | Rust 1.75 x64 | math | O(1) time and space | AC | 0.046 s | 232 KB | 11342480 |

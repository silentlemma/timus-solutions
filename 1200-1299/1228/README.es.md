# 1228. Los límites de un arreglo a partir de sus multiplicadores de índice

[Timus 1228](https://acm.timus.ru/problem.aspx?space=1&num=1228) · dificultad 109 · math

Problema original del cuarto de final de la región central de Rusia del ACM ICPC 2002–2003, Rybinsk, octubre de 2002.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un arreglo de `n` dimensiones `array[0..k1, 0..k2, …, 0..kn]`, `n ≤ 20`,
se dispone con el último índice cambiando más rápido, así que el elemento
`X[i1, …, in]` tiene número `1 + D1·i1 + … + Dn·in` para ciertos
multiplicadores `Di`. Dados los multiplicadores y el número total de
elementos `s`, hay que hallar los límites superiores `k1, …, kn`.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

La primera línea contiene n (1 ≤ n ≤ 20) y s (1 ≤ s < 2³¹ − 1). Cada una de las n líneas siguientes contiene un multiplicador D1, …, Dn, en ese orden.

## Salida

`k1, …, kn` (`0 < ki ≤ 1000`) separados por espacios o saltos de
línea.

## Evaluación

Las pruebas del repositorio comparan exactamente los tokens de salida; los espacios entre tokens no son significativos.

## Ejemplos

### Ejemplo 1

Entrada:

```
4 180
90
18
6
1
```

Salida:

```
1 4 2 5
```

## Solución

Aumentar en uno el índice `i` salta un bloque entero de las dimensiones
siguientes, así que `D(i−1) = Di · (ki + 1)`, y el arreglo entero es un
bloque de la primera dimensión: `s = D1 · (k1 + 1)`. Leyendo los
multiplicadores con `s` delante, cada límite es uno menos que el
cociente de dos vecinos: `k1 = s/D1 − 1` y `ki = D(i−1)/Di − 1`. `O(n)`.

Con enteros acotados, la aritmética tarda O(n). Las bases C++/Go/Java guardan n+1 valores, O(n) celdas. Python básico analiza temporalmente toda la entrada y después conserva arreglos enteros y texto de salida; Rust básico también mantiene su String de entrada. El pico es O(I+n) para I bytes. C++/Rust optimizados procesan cada cociente con O(1) estado aritmético y búferes. Java optimizado acumula O(n) salida. Python optimizado conserva un bloque de tokens acotado y O(n) respuesta: O(n+B+T) para bloque B y token máximo T. Go optimizado conserva el arreglo y los bytes de entrada, O(I+n).

Detalles a tener en cuenta:

- El último multiplicador es 1. En la primera división usa s como predecesor de D1: k1=s/D1−1; después usa el multiplicador anterior como numerador.
- Todos los productos son menores que 2³¹−1; bastan enteros de 32 bits con signo.

Los límites se comprobaron multiplicando `ki + 1` hasta `s` en 59
arreglos generados, y se compararon con una solución escrita aparte en
todas las pruebas.

Las revisiones de los fuentes descritas arriba ya obtuvieron sus propios Accepted. Las tablas de soluciones indican los envíos finales que corresponden a cada fuente y sus mediciones conjuntas de tiempo y memoria; las observaciones anteriores describen revisiones previas. Se conservan todas las implementaciones sencillas con valor didáctico.

## Soluciones optimizadas

La solución optimizada en C++ lee los multiplicadores de uno en uno y
guarda solo el anterior, imprimiendo cada cota en cuanto llega su
divisor, en lugar de guardar `s` y todos los multiplicadores en un
`std::vector`: {versión optimizada en C++}.

La solución optimizada en Java analiza los números cifra a cifra
directamente desde `System.in` en lugar de crear un `Scanner`, y guarda
solo el multiplicador anterior en lugar de un arreglo con todos:
{versión optimizada en Java}.

versión optimizada en Python. Conserva la reconstrucción por cocientes consecutivos: empieza con el tamaño total s y emite previous/current-1 por cada multiplicador. El último se procesa igual; la entrada válida proporciona cocientes enteros positivos. Hace O(n) divisiones de enteros acotados. El lector por bloques de 65536 bytes arrastra solo el token incompleto, sin entrada decodificada completa ni todos los enteros. Aún construye y une la lista de respuestas: O(n) espacio de salida más almacenamiento del analizador acotado por el tamaño de tokens. El programa independiente para el juez vacía stdout antes de os._exit(0), omitiendo la finalización normal del intérprete. Los recursos observados dependen de la implementación completa y del entorno; no aíslan una ganancia de memoria debida a la salida. El cambio de salida por sí solo no mejora la complejidad asintótica y su beneficio de ejecución no se garantiza en otras plataformas. La versión sencilla no cambia.

versión optimizada en Rust. Conserva la reconstrucción por cocientes consecutivos: empieza con el tamaño total s y emite previous/current-1 por cada multiplicador. El último se procesa igual; la entrada válida proporciona cocientes enteros positivos. Hace O(n) divisiones de enteros acotados. Lee y emite cada cociente inmediatamente, conservando solo el anterior y actual. Sin vector de entrada, cadenas por respuesta ni salida unida: estado auxiliar O(1). La versión Rust lee y escribe mediante el entorno de C, sin conservar un String de entrada decodificada ni construir un String de salida con formato. Se conserva la fuente sencilla con Accepted.

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

versión optimizada en Go. Se conservan el algoritmo y sus casos límite. Se sustituye fmt por conversión de números y palabras y un búfer de salida reutilizable. La entrada completa se guarda en bytes: se intercambia ese espacio por un menor coste de la E/S general.

## Notas por lenguaje

La auditoría del código exacto admite ambas C++, Go/Java optimizados, CPython básico y ambas Rust. Go/Java legibles quedan como alternativas docentes. Go básico compara tiempo y memoria y falla su referencia de memoria; Go optimizado queda bajo la exención y cumple en tiempo. El estado de la alternativa PyPy corresponde a su marca actual en la tabla; CPython básico ya cubre Python. Rust cumple numéricamente mediante el recurso a otros compiladores del mismo lenguaje. Rigen los [criterios compartidos](../../RATING_CRITERIA.md), con una implementación admisible por lenguaje.

El comentario de Rust legible da la relación completa: el multiplicador por el tamaño de su dimensión da el multiplicador anterior, o el tamaño total para la primera dimensión. Se conservan aritmética y base didáctica.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1228_math.cpp](1228_math.cpp) | G++ 13.2 x64 | math | O(n) | AC | 0.015 s | 200 KB | 11283732 |
| [1228_math.go](1228_math.go) | Go 1.14 x64 | math | O(n) | AC | 0.001 s | 1136 KB | 11283735 |
| [1228_math.java](1228_math.java) | Java 1.8 | math | O(n) | AC | 0.125 s | 1616 KB | 11283739 |
| [1228_math.py](1228_math.py) | Python 3.12 x64 | math | O(n) | AC | 0.078 s | 424 KB | 11283737 |
| [1228_math.rs](1228_math.rs) | Rust 1.75 x64 | math | O(n) | AC | 0.015 s | 208 KB | 11331096 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1228_math_optimized.cpp](1228_math_optimized.cpp) | G++ 13.2 x64 | math | O(n) | AC | 0.001 s | 128 KB | 11304270 |
| [1228_math_optimized.java](1228_math_optimized.java) | Java 1.8 | math | O(n) | AC | 0.062 s | 352 KB | 11304271 |
| [1228_math_optimized.py](1228_math_optimized.py) \* | PyPy 3.10 x64 | math | O(n) | AC | 0.109 s | 196 KB | 11338286 |
| [1228_math_optimized.rs](1228_math_optimized.rs) | Rust 1.75 x64 | math | O(n) | AC | 0.015 s | 52 KB | 11324870 |
| [1228_math_optimized.go](1228_math_optimized.go) | Go 1.14 x64 | math | O(n) | AC | 0.031 s | 988 KB | 11330997 |

\* Accepted; aún no se alcanza el objetivo de [RATING_CRITERIA.md](../../RATING_CRITERIA.md). Esta versión puede optimizarse más.

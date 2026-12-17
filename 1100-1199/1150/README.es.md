# 1150. Cuántas veces aparece cada cifra en los números de página de 1 a N

[Timus 1150](https://acm.timus.ru/problem.aspx?space=1&num=1150) · dificultad 249 · math

Problema original de Evgeny Bryzgalov, del campeonato de programación por equipos de los Urales, Perm, abril de 2001, ronda en inglés.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Las páginas se numeran de 1 a `N`, `1 ≤ N < 10⁹`. Cuenta cuántas veces se
escribe cada cifra de 0 a 9.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

Un entero N con 1<=N<10^9.

## Salida

Diez líneas: la cantidad de ceros, unos, …, nueves.

## Evaluación

Se comparan diez enteros separados por espacio en blanco en orden de los dígitos del 0 al 9.

## Ejemplos

### Ejemplo 1

Entrada:

```
27
```

Salida:

```
2
13
11
3
3
3
3
3
2
2
```

## Solución

Se cuenta cada posición decimal por separado. Para la posición de peso
`p` (1, 10, 100, …) se parte `N` en la parte de encima, `high = N / (10p)`,
la cifra `cur` en ella y la parte de debajo, `low = N mod p`. Se miran los
números de 1 a `N` según su parte por encima de esta posición:

- cada parte superior de `0` a `high − 1` va seguida de los `10p` finales
  inferiores, así que para cada una cada cifra aparece `p` veces en esta
  posición;
- con la parte superior igual a `high`, una cifra `d < cur` aparece `p`
  veces más, `d = cur` aparece `low + 1` veces más (para los finales de `0`
  a `low`), y las cifras mayores no aparecen.

Los ceros son distintos: un cero en esta posición solo se escribe si hay
alguna cifra no nula encima, así que la parte superior `0` no cuenta. Eso
da `(high − 1)·p` para las partes superiores completas desde 1, y luego
`p` o `low + 1` como antes, todo solo cuando `high > 0`. Hay como mucho
nueve posiciones. `O(log N)`.

Detalles a tener en cuenta:

- los ceros a la izquierda no se escriben, por eso los ceros necesitan la
  regla aparte;
- las cantidades llegan a `9·10⁸` para `N = 999999999`, aún dentro de 32
  bits;
- `N` también se incluye.

## Soluciones optimizadas

Go y Java cuentan los mismos ciclos leyendo bytes. Go usa 256 bytes para la entrada y 64 para la salida, y completa las escrituras parciales. Si la siguiente posición supera N, termina antes de multiplicar por diez. Java acumula el número en un long. Ambos tardan O(log N) y usan O(1) espacio adicional.

## Notas por lenguaje

Go y Java redujeron el tiempo y la memoria en estas ejecuciones. Al faltar rivales comparables en Go, la evaluación se basa en el algoritmo y la implementación verificada, sin asignar un puesto numérico.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1150_math.cpp](1150_math.cpp) | G++ 13.2 x64 | math | O(log N) | AC | 0.015 s | 128 KB | 11280268 |
| [1150_math.go](1150_math.go) | Go 1.14 x64 | math | O(log N) | AC | 0.031 s | 1084 KB | 11280291 |
| [1150_math.java](1150_math.java) | Java 1.8 | math | O(log N) | AC | 0.109 s | 1568 KB | 11280333 |
| [1150_math.py](1150_math.py) | Python 3.12 x64 | math | O(log N) | AC | 0.062 s | 460 KB | 11280317 |
| [1150_math.rs](1150_math.rs) | Rust 1.75 x64 | math | O(log N) | AC | 0.015 s | 236 KB | 11280335 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1150_math_optimized.java](1150_math_optimized.java) | Java 1.8 | math | O(log N) | AC | 0.078 s | 320 KB | 11308801 |
| [1150_math_optimized.go](1150_math_optimized.go) | Go 1.14 x64 | math | O(log N) time; O(1) space | AC | 0.015 s | 292 KB | 11325653 |

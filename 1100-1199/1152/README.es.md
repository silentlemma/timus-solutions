# 1152. El menor daño de los monstruos en los balcones de una sala

[Timus 1152](https://acm.timus.ru/problem.aspx?space=1&num=1152) · dificultad 155 · bitmask

Problema original de Evgeny Bryzgalov, del campeonato de programación por equipos de los Urales, Perm, abril de 2001, ronda en inglés.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

`N` balcones, `3 ≤ N ≤ 20`, forman un círculo, cada uno con 1 a 100
monstruos. Un disparo destruye tres balcones vecinos (el balcón `N` es
vecino del 1). Tras cada disparo, cada monstruo que sigue vivo causa una
unidad de daño. Los disparos siguen hasta que no queda ningún monstruo.
Halla el menor daño total.

Límite de tiempo: 2 segundos. Límite de memoria: 64 MB.

## Entrada

`N` y luego el número de monstruos de cada balcón.

## Salida

El menor daño total.

## Evaluación

Se compara exactamente un entero de daño total con `judging: tokens`
en `tests/tests.json`; espacios irrelevantes. Se imprime el mínimo,
no una secuencia de tiros: no hay checker de estrategia arbitraria.

## Ejemplos

### Ejemplo 1

Entrada:

```
7
3 4 2 2 1 4 1
```

Salida:

```
9
```

## Solución

El estado es el conjunto de balcones aún ocupados, una máscara de `N`
bits. Desde un estado, un disparo al balcón `i` limpia `i − 1`, `i` e
`i + 1` y deja el conjunto `rest`; cuesta el número de monstruos de `rest`,
y después sigue el mejor juego desde `rest`. Así, con `damage(∅) = 0`,

`damage(mask) = mínimo, sobre los disparos que aciertan algo, de alive(rest) + damage(rest)`.

Solo importan los estados alcanzables desde el círculo completo: sus
partes limpiadas son uniones de tramos de tres vecinos, y para `N = 20`
hay solo 15126. La recursión con memoria visita solo esos, con `N`
disparos cada uno. Hay como mucho `N − 2` transiciones recursivas
(`N − 1` llamadas activas): el primer disparo limpia tres balcones y cada
disparo útil posterior limpia al menos uno. Los disparos que no tocan
ningún balcón ocupado se saltan; nunca ayudan. Para `S` estados
alcanzables, calcular `alive(rest)` en `O(N)` da `O(S·N²)` de tiempo
para la recursión.

Detalles a tener en cuenta:

- el círculo se cierra, así que el disparo al balcón 1 también limpia el
  balcón `N`;
- el daño tras el último disparo es cero, porque no queda nadie;
- el orden de los disparos importa, porque conviene eliminar pronto los
  grupos grandes;
- los disparos solapados pueden limpiar solo un balcón nuevo. En la
  prueba 07, disparar con centros en 1, 2 y 3 forma una rama de tres
  transiciones, aunque la respuesta óptima sea 2; `⌈N / 3⌉` no limita la
  profundidad de la recursión.

Las respuestas se compararon con una tabla de abajo arriba sobre los
`2^N` subconjuntos en 120 entradas aleatorias de hasta 13 balcones y en
todas las pruebas con 20.

## Soluciones optimizadas

Las cuatro cotas optimizadas O(S·N) suponen búsqueda/inserción hash
O(1) esperada amortizada, incluidas ampliaciones, no garantía de peor
caso. Cada uno de S estados prueba N tiros y suma vivos una vez.
C++ unordered_map, Go map y Python dict usan hash; Java mezcla de
forma determinista, sondea linealmente y duplica a media ocupación.
El crecimiento geométrico limita tamaños y asignación amortizada,
pero no demuestra sondeos constantes para todas las claves. Una cota
conservadora con colisiones es O(S²N). Memo y recorrido optimizados
ocupan O(S+N) palabras con recursión. C++/Java ahora usan tablas
esparsas que crecen con S, sin inicializar 2^N celdas. Python simple
también presupone búsqueda hash constante; las bases nativas densas
conservan el coste explícito de inicialización.

La solución optimizada en C++ guarda para cada estado el daño que falta
más los monstruos vivos en él, así que la suma de vivos se calcula una
vez por estado en lugar de una vez por transición, `O(S·N)` en total; la
respuesta es el valor del círculo completo menos todos los monstruos. La
caché es un `unordered_map` con solo los estados alcanzables en lugar de
un arreglo de las `2^N` máscaras: [1152_bitmask_optimized.cpp](1152_bitmask_optimized.cpp).

La solución optimizada en Go guarda para cada estado el daño que falta
más los monstruos vivos en él, así que la suma de vivos se calcula una
vez por estado en lugar de una vez por transición, `O(S·N)` en total; la
respuesta es el valor del círculo completo menos todos los monstruos. La
caché es un `map` con solo los estados alcanzables en lugar de un slice
de las `2^N` máscaras: [1152_bitmask_optimized.go](1152_bitmask_optimized.go).

La solución optimizada en Java guarda para cada estado el daño que falta
más los monstruos vivos en él, así que la suma de vivos se calcula una
vez por estado en lugar de una vez por transición, `O(S·N)` en total; la
respuesta es el valor del círculo completo menos todos los monstruos. En
lugar de un arreglo de las `2^N` máscaras, la caché es una tabla hash de
direccionamiento abierto sobre dos arreglos de `int` que se duplica al
llenarse, de modo que solo guarda los estados alcanzables y no envuelve
las claves en objetos; la entrada se lee con `StreamTokenizer` en lugar
de `Scanner`: [1152_bitmask_optimized.java](1152_bitmask_optimized.java).

La solución optimizada en Python mantiene los estados alcanzables en un
diccionario simple en lugar de `lru_cache` y guarda para cada estado el
daño que falta más los monstruos vivos en él, así que la suma de vivos
se calcula una vez por estado en lugar de una vez por transición,
`O(S·N)` en total; la respuesta es el valor del círculo completo menos
todos los monstruos: [1152_bitmask_optimized.py](1152_bitmask_optimized.py).

### Mejora medida

Cada versión optimizada tiene Accepted y reduce el tiempo o la memoria
al menos un 30% frente a la versión básica del mismo lenguaje. Se
conservan los fuentes básicos. Una reducción negativa indica mayor
coste. El asterisco solo se refiere al objetivo de clasificación.

- `1152_bitmask_optimized.cpp`: reducción de tiempo +0.00%; reducción de
  memoria +87.18%; base: `1152_bitmask.cpp`.

- `1152_bitmask_optimized.go`: reducción de tiempo +51.61%; reducción de
  memoria +75.09%; base: `1152_bitmask.go`.

- `1152_bitmask_optimized.java`: reducción de tiempo +25.60%; reducción
  de memoria +81.78%; base: `1152_bitmask.java`.

- `1152_bitmask_optimized.py`: reducción de tiempo +67.52%; reducción de
  memoria +6.28%; base: `1152_bitmask.py`.

## Notas por lenguaje

- Todos los lenguajes memorizan la misma recursión; Python guarda los
  valores en una caché por máscara y los demás en un array de `2^N`
  elementos.
- Python usa `O(S + N)` de espacio. Los demás lenguajes inicializan los
  `2^N` elementos, por lo que el tiempo total es `O(2^N + S·N²)` y el
  espacio es `O(2^N + N)`.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1152_bitmask.cpp](1152_bitmask.cpp) | G++ 13.2 x64 | bitmask | O(2^N + S·N²) | AC | 0.015 s | 3868 KB | 11280481 |
| [1152_bitmask.go](1152_bitmask.go) | Go 1.14 x64 | bitmask | O(2^N + S·N²) | AC | 0.031 s | 10052 KB | 11280557 |
| [1152_bitmask.java](1152_bitmask.java) | Java 1.8 | bitmask | O(2^N + S·N²) | AC | 0.125 s | 5356 KB | 11280628 |
| [1152_bitmask.py](1152_bitmask.py) | Python 3.12 x64 | bitmask | O(S·N²) expected | AC | 0.625 s | 2420 KB | 11280596 |
| [1152_bitmask.rs](1152_bitmask.rs) | Rust 1.75 x64 | bitmask | O(2^N + S·N²) | AC | 0.001 s | 1592 KB | 11280672 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1152_bitmask_optimized.cpp](1152_bitmask_optimized.cpp) | G++ 13.2 x64 | bitmask | O(S·N) expected; O(S+N) space | AC | 0.015 s | 496 KB | 11305857 |
| [1152_bitmask_optimized.go](1152_bitmask_optimized.go) | Go 1.14 x64 | bitmask | O(S·N) expected; O(S+N) space | AC | 0.015 s | 2504 KB | 11305860 |
| [1152_bitmask_optimized.java](1152_bitmask_optimized.java) | Java 1.8 | bitmask | O(S·N) expected; O(S+N) space | AC | 0.093 s | 976 KB | 11305862 |
| [1152_bitmask_optimized.py](1152_bitmask_optimized.py) | Python 3.12 x64 | bitmask | O(S·N) expected; O(S+N) space | AC | 0.203 s | 2268 KB | 11305865 |

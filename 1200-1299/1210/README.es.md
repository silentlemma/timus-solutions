# 1210. El ascenso más barato por niveles de planetas

[Timus 1210](https://acm.timus.ru/problem.aspx?space=1&num=1210) · dificultad 169 · dp

Problema original de Leonid Volkov, del USU Open Collegiate Programming Contest, octubre de 2002, Junior Session.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Los planetas están en niveles de 0 a `N`, `0 < N < 30`, como mucho 30
por nivel, y el nivel 0 tiene un único planeta, la casa del viajero. Los
pasos solo llevan de un planeta de un nivel a planetas del siguiente, y
cada uno cuesta un entero de `−32768` a `32767`; un coste negativo
significa que el espíritu que lo guarda paga al viajero. Hay que hallar
la ruta más barata de casa a cualquier planeta del nivel `N`; puede ser
negativa. Se sabe que existe una ruta.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

`N` y luego `N` bloques separados por líneas con `*`. El bloque `i`
empieza con el número `K_i` de planetas del nivel `i`, numerados de 1 a
`K_i`; después, para cada uno en ese orden, una línea de pares «planeta
del nivel `i − 1`, coste» terminada en `0`.

## Salida

El menor coste total.

## Ejemplos

### Ejemplo 1

Entrada:

```
3
3
1 8 0
1 3 0
0
*
2
1 -4 2 7 0
3 -100 0
*
2
1 2 2 -30000 0
1 -9 0
```

Salida:

```
-5
```

## Solución

El mapa está por capas y cada paso sube un nivel, así que no hay ciclos
y los costes negativos no estorban: el camino más barato a un planeta es
el más barato a uno de los planetas que llevan a él más ese paso. Se
guarda el menor coste de cada planeta del nivel actual, empezando con 0
para la casa, y se construyen los costes del nivel siguiente a partir de
los pasos de entrada listados en su bloque. La respuesta es el menor
coste del nivel `N`.

Sean `P` el total de planetas en niveles 1..N, `L` el número de enlaces y `W ≤ 30` la anchura máxima. Inicializar y visitar un planeta sin enlaces entrantes también cuesta: tiempo `O(N + P + L)` con tokens enteros acotados. Leer I bytes añade `O(I)` procesamiento de bytes. Solo se guardan costes de dos niveles, `O(W)` espacio auxiliar DP; no se almacena el grafo. Python sencillo retiene los tokens de toda la entrada y Rust sencillo su String, añadiendo `O(I)` espacio. Java sencillo también retiene la línea actual: su lector añade `O(H + B)` para longitud máxima de línea H y búfer de biblioteca B. C++/Go sencillos usan búferes acotados y tokens actuales. C++/Java/Rust optimizados añaden un búfer de entrada de 4096 bytes; Python optimizado guarda bloques, tokens separados y uno incompleto, `O(B + T)` para bloque B y token máximo T, acotados para números válidos.

Detalles a tener en cuenta:

- un planeta puede no tener ningún paso de entrada, o solo pasos desde
  planetas inalcanzables; ese planeta debe seguir siendo inalcanzable en
  vez de transmitir un paso generoso que salga de él;
- las líneas `*` son solo separadores y se pueden saltar al leer números;
- el total queda por debajo de `30 · 32768` en valor absoluto, así que
  bastan enteros de 32 bits.

Las respuestas se compararon con una solución escrita aparte en 300
mapas aleatorios, la mitad con planetas inalcanzables.

## Soluciones optimizadas

La solución optimizada en C++ analiza a mano los números con signo desde
un búfer de 4 KB que se rellena con `fread`, saltándose los separadores
`*` junto con los demás caracteres que no forman parte de un número, en
lugar de leer cada token en un `std::string` y convertirlo con
`std::stoi`; imprime con `printf`, así que no usa `iostream` en
absoluto. Su marca de planeta inalcanzable es 1 000 000, mayor que el
coste de cualquier ruta, ya que una ruta tiene menos de 30 enlaces de
como mucho 32 768 en valor absoluto: {1210_dp_optimized.cpp}.

La solución optimizada en Java lee la entrada en bloques de 4 KB y
analiza a mano los números con signo, saltándose los separadores `*`, en
lugar de partir las líneas en cadenas con `StringTokenizer`, y halla el
mínimo con un bucle simple en lugar de `Arrays.stream`. Su marca de
planeta inalcanzable es 1 000 000, mayor que el coste de cualquier ruta,
ya que una ruta tiene menos de 30 enlaces de como mucho 32 768 en valor
absoluto: {1210_dp_optimized.java}.

La solución optimizada en Python lee la entrada en trozos de 4 KB y
parte cada trozo en tokens, pasando al trozo siguiente solo un token
inacabado, en lugar de leer y partir toda la entrada de golpe, así que
la entrada nunca está entera en memoria; los tokens `*` se descartan
sobre la marcha: {1210_dp_optimized.py}.

La solución optimizada en Rust analiza a mano los números con signo
desde un búfer de 4 KB que se rellena desde la entrada estándar,
saltándose los separadores `*`, en lugar de leer toda la entrada en un
`String`, así que aparte de los costes de dos niveles solo ocupa memoria
ese búfer. Su marca de planeta inalcanzable es 1 000 000, mayor que el
coste de cualquier ruta, ya que una ruta tiene menos de 30 enlaces de
como mucho 32 768 en valor absoluto: {1210_dp_optimized.rs}.

### Mejora medida

Son diferencias históricas entre mediciones Accepted emparejadas de las tablas, no una regla separada de admisión ni garantía entre ejecuciones. Se conservan las fuentes sencillas. Reducción negativa indica mayor coste. El porcentaje C++ usa el par original de 0.031 s a 0.001 s; el mínimo temporal de comparación no reescribe las mediciones registradas.

- `1210_dp_optimized.cpp`: reducción de tiempo +96.77%; reducción de
  memoria +65.62%; base: `1210_dp.cpp`.

- `1210_dp_optimized.java`: reducción de tiempo +22.14%; reducción de
  memoria +92.73%; base: `1210_dp.java`.

- `1210_dp_optimized.py`: reducción de tiempo +25.60%; reducción de
  memoria +83.15%; base: `1210_dp.py`.

- `1210_dp_optimized.rs`: reducción de tiempo +0.00%; reducción de
  memoria +74.86%; base: `1210_dp.rs`.

## Notas por lenguaje

La caché de fuentes exactos y los [criterios compartidos](../../RATING_CRITERIA.md) confirman C++/Java/Python optimizados, Go sencillo y ambos Rust. C++/Java/Python sencillos quedan didácticos sin estrella. Go con 1220 KB exige tiempo y memoria frente a la referencia de compilador exacto. Las versiones optimizadas que cumplen y ambos Rust están bajo 1024 KB y solo exigen tiempo; Rust recurre al grupo del mismo lenguaje porque no tiene rivales de compilador exacto. No hay admisión separada por primer puesto o mejora del 30%.

C++/Go/Java sencillos y ambos Python descartan explícitamente tokens literales `*`. Rust sencillo los filtra antes del análisis entero perezoso de su String retenido. C++/Java/Rust optimizados leen números con signo desde bytes y saltan separadores no numéricos, incluido `*`; Rust optimizado no filtra un flujo de tokens.

## Evaluación

`tests/tests.json` usa `tokens`: compara el único entero ignorando espacios y saltos de línea; fallan tokens extra o ausentes. El ejemplo propio incluye una rama inalcanzable con enlaces negativos tentadores. Los demás casos cubren extremos de costes, empates de cero, callejones sin salida, enlaces desordenados y máximo de niveles.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1210_dp.cpp](1210_dp.cpp) | G++ 13.2 x64 | dp | O(N + P + L) time; see storage analysis | AC | 0.031 s | 384 KB | 11283629 |
| [1210_dp.go](1210_dp.go) | Go 1.14 x64 | dp | O(N + P + L) time; see storage analysis | AC | 0.031 s | 1220 KB | 11283633 |
| [1210_dp.java](1210_dp.java) | Java 1.8 | dp | O(N + P + L) time; see storage analysis | AC | 0.140 s | 5668 KB | 11283635 |
| [1210_dp.py](1210_dp.py) | Python 3.12 x64 | dp | O(N + P + L) time; see storage analysis | AC | 0.125 s | 3276 KB | 11283634 |
| [1210_dp.rs](1210_dp.rs) | Rust 1.75 x64 | dp | O(N + P + L) time; see storage analysis | AC | 0.046 s | 732 KB | 11283636 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1210_dp_optimized.cpp](1210_dp_optimized.cpp) | G++ 13.2 x64 | dp | O(N + P + L) time; see storage analysis | AC | 0.001 s | 132 KB | 11307238 |
| [1210_dp_optimized.java](1210_dp_optimized.java) | Java 1.8 | dp | O(N + P + L) time; see storage analysis | AC | 0.109 s | 412 KB | 11307239 |
| [1210_dp_optimized.py](1210_dp_optimized.py) | Python 3.12 x64 | dp | O(N + P + L) time; see storage analysis | AC | 0.093 s | 552 KB | 11307241 |
| [1210_dp_optimized.rs](1210_dp_optimized.rs) | Rust 1.75 x64 | dp | O(N + P + L) time; see storage analysis | AC | 0.046 s | 184 KB | 11307240 |

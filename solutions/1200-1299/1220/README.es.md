# 1220. Mil pilas en tres cuartos de megabyte

[Timus 1220](https://acm.timus.ru/problem.aspx?space=1&num=1220) · dificultad 281 · implementation

Problema original de Pavel Atnashev, del séptimo concurso universitario de programación de la Universidad Estatal de los Urales.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Hay que ejecutar hasta `10⁵` operaciones sobre 1000 pilas: `PUSH A B`
pone el número `B ≤ 10⁹` en la pila `A`, y `POP A` quita la cima de la
pila `A` y la imprime. Cada `POP` encuentra su pila no vacía. El límite
de memoria es de solo 0,75 MB.

Límite de tiempo: 0.5 segundos. Límite de memoria: 0.75 MB.

## Entrada

La primera línea contiene entero `1 ≤ N ≤ 100000`. Cada una de las N siguientes es `PUSH A B` o `POP A`, con índice `1 ≤ A ≤ 1000` y valor entero `0 ≤ B ≤ 10⁹`. Todas las pilas empiezan vacías y cada POP es válido. Se imprime cada valor POP en orden de entrada.

## Salida

El valor de cada `POP`, uno por línea, en orden.

## Evaluación

Se comparan los valores extraídos como una secuencia de tokens. Deben coincidir el orden y la cantidad.

## Ejemplos

### Ejemplo 1

Entrada:

```
10
PUSH 1000 0
PUSH 1 7
PUSH 1 1000000000
POP 1
PUSH 1000 9
POP 1000
POP 1
POP 1000
PUSH 1 12
POP 1
```

Salida:

```
1000000000
9
7
0
12
```

## Solución

Guardar cada valor con un enlace de 32 bits al que tiene debajo ocuparía
unos 800 KB para `10⁵` valores, ya por encima del límite de memoria,
y un arreglo aparte por pila desperdiciaría espacio en las vacías.

Así que cada pila es una cadena de bloques de 10 valores, el bloque más
nuevo primero, y cada bloque recuerda el siguiente bloque más antiguo de
la misma pila. El tamaño de la pila dice cuán lleno está su bloque más
nuevo, así que no hace falta un contador por bloque: apilar en un bloque
lleno (o en una pila vacía) toma un bloque de una lista libre, y
desapilar hasta vaciar el bloque más nuevo lo devuelve. Solo el bloque
más nuevo de cada pila puede estar a medias, así que nunca hay más de
`10⁵/10 + 1000` bloques en uso, unos 460 KB en total. Unos búferes fijos
pequeños para leer y escribir hacen rápidas la entrada y la salida sin
gastar mucha memoria. `O(N)`.

Detalles a tener en cuenta:

- la biblioteca de flujos de C++ ya cuesta bastante memoria por sí sola,
  así que el programa lee y escribe con `fread` y `fwrite`;
- un bloque debe devolverse en cuanto se vacía, o una pila que crece y
  mengua una y otra vez agotaría la reserva;
- bastan números de bloque de 16 bits, porque hay menos de 32.768
  bloques.

La salida se comparó con una simulación sencilla con listas en todas las
pruebas, incluidas 100.000 operaciones de varios tipos.

## Soluciones optimizadas

Cada valor cabe en 30 bits. La versión compacta de Rust guarda ocho valores en 30 bytes y un enlace de 16 bits aparte. Cada escritura enmascarada toca hasta cinco bytes y conserva los campos vecinos. Como máximo hay 1000 bloques superiores parciales. El depósito tiene 100000/8 + 1000 + 1 posiciones, incluida una de reserva. El valor 65535 indica un enlace vacío y nunca se usa como índice.

Estas diferencias se observan al comparar los registros de las tablas con las versiones básicas. Un solo intervalo del reloj no demuestra una aceleración reproducible.

- **Rust** — mismo tiempo, menos memoria.

## Notas por lenguaje

C++ y Rust básico comparten entre las pilas bloques de diez valores. Rust básico usa vectores contiguos y la versión compacta usa almacenamiento fijo y E/S de C. Para capacidad P, S pilas y búfer de tamaño B, la inicialización y el procesamiento requieren O(P+S+N) tiempo y O(P+S+B) espacio. Cada operación cuesta O(1).

El enunciado de Timus enumera C, C++ y Pascal como lenguajes permitidos. El juez también aceptó las dos implementaciones de Rust que figuran abajo. Para este problema el archivo comprueba la cobertura en C++ y Rust. Los veredictos registrados no determinan qué compiladores se pueden usar en nuevos envíos.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1220_implementation.cpp](1220_implementation.cpp) | G++ 13.2 x64 | implementation | O(P + S + N) time; O(P + S + B) fixed-capacity space | AC | 0.015 s | 540 KB | 11283689 |
| [1220_implementation.rs](1220_implementation.rs) | Rust 1.75 x64 | implementation | O(P + S + N) time; O(P + S + B) fixed-capacity space | AC | 0.031 s | 672 KB | 11329299 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1220_implementation_optimized.rs](1220_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(P + S + N) time; O(P + S + B) fixed-capacity space | AC | 0.031 s | 448 KB | 11343982 |

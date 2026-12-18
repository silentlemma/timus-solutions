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

Se comparan los tokens exactos; los espacios no afectan.

- `1220_implementation_optimized.rs` (Rust 1.75 x64): 13 pruebas del repositorio; 8 comparaciones adicionales de fuente exacta.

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

La evidencia guardada de lenguajes solo admite C++ y Rust; se conservan ambas bases. C++ y Rust sencillos ya usan un único pool compartido con bloques de diez valores de 32 bits sin empaquetar, enlaces de 16 bits y lista libre. Rust sencillo asigna vectores contiguos para pool, cimas y tamaños, no un vector de valores creciente por pila. Rust compacto cambia la representación: ocho valores de 30 bits ocupan 30 bytes, con enlace u16 separado. Son no negativos y como máximo 10⁹ < 2³⁰. Hasta 1000 bloques superiores son parciales, por lo que 100000/8 + 1000 + 1 posiciones fijas caben en índices u16. Cada operación toca ventana acotada de cuatro/cinco bytes conservando vecinos. Usa almacenamiento global e I/O C-ABI acotados en vez de vectores de heap y Rust I/O ordinario. Tras inicializar, cada operación O(1). Con capacidad fija P=100000, S=1000 pilas y búfer B, tiempo total acotado por `O(P + S + N)` y espacio asignado `O(P + S + B)`; no se reduce con entrada corta. Las bases usan 11001 bloques de diez valores; Rust compacto 13501 de ocho. Se conservan las versiones legibles significativas.

- `1220_implementation_optimized.rs`: 0.031 s / 436 KB; base `1220_implementation.rs`: 0.031 s / 672 KB; cambio respecto a la base: tiempo -0.0%, memoria -35.1%.

## Notas por lenguaje

Rigen los [criterios compartidos](../../RATING_CRITERIA.md) y comprobantes exactos guardados. Cumplen C++ #11283689 de 0.015 s / 540 KB y ambos Rust (#11329299 de 0.031 s / 672 KB, #11309741 de 0.031 s / 436 KB). Todas las filas están bajo 1024 KB, así que solo cuenta tiempo; la compacta tiene menor memoria pero el mismo tiempo que Rust sencillo actual. Rust usa referencia de dos rivales de compilador exacto. No hay admisión separada por primer puesto, mejora del 30%, ID fijo ni muestra vacía. Se conservan pares y ambas bases; los puestos del 1–2 de noviembre son históricos, no rankings actuales nuevos.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1220_implementation.cpp](1220_implementation.cpp) | G++ 13.2 x64 | implementation | O(P + S + N) time; O(P + S + B) fixed-capacity space | AC | 0.015 s | 540 KB | 11283689 |
| [1220_implementation.rs](1220_implementation.rs) | Rust 1.75 x64 | implementation | O(P + S + N) time; O(P + S + B) fixed-capacity space | AC | 0.031 s | 672 KB | 11329299 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1220_implementation_optimized.rs](1220_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(P + S + N) time; O(P + S + B) fixed-capacity space | AC | 0.031 s | 436 KB | 11309741 |

**Mediciones actuales.** Las tablas registran las últimas ejecuciones Accepted del código exacto conservado. Las comparaciones anteriores describen ejecuciones históricas; la admisión actual sigue los [criterios compartidos](../../RATING_CRITERIA.md).

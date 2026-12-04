# 1910. La terna consecutiva de mayor suma

[Timus 1910](https://acm.timus.ru/problem.aspx?space=1&num=1910) · dificultad 34 · implementation

Problema original de Denis Dublennykh, NEERC 2012, Eastern subregional contest.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Accepted actuales con fuentes cotejadas.** `1910_implementation_optimized.java` — #11335180, 0.093 s / 324 KB. Cada recibo coincide con los bytes actuales. Las tablas usan tiempo y memoria de una misma entrega. Las comparaciones históricas inferiores describen sus fuentes anteriores; se conservan las bases legibles.

**Comprobación actual de ranking con tablas guardadas.** Las cinco familias disponibles tienen cobertura admitida con fuentes verificadas: C++, Go, Java, Python y Rust. Bajo 1024 KB se omite memoria; desde 1024 KB se comparan tiempo y memoria. Las bases significativas se conservan aunque otra implementación cubra el rendimiento. Las comparaciones históricas describen sus fuentes y métricas pareadas.

## Tarea

Dada una secuencia de valores positivos, encuentra los tres consecutivos
con mayor suma. Imprime esa suma y la posición del elemento central,
numerada desde uno. Se garantiza que la terna óptima es única.
Límites: 1 segundo y 64 MB.

## Entrada

La primera línea contiene n (3 ≤ n ≤ 1000). La segunda contiene n
enteros aᵢ (1 ≤ aᵢ ≤ 10⁶), separados por espacios.

## Salida

La suma máxima y la posición central numerada desde uno.

## Evaluación

Exactamente dos tokens enteros textuales, suma y posición; los blancos pueden variar. El comparador no normaliza ceros iniciales, signo más ni decimales.

## Ejemplos

```
7
3 8 2 9 10 7 1
```

```
26 5
```

## Solución

Se prueba cada sección, de la segunda a la penúltima, como la del medio
de las tres: se suma con sus dos vecinas y se guarda la mayor suma con
su número. El enunciado promete que el mejor trío es único, así que
basta una comparación estricta. `O(n)`; una suma es a lo sumo 3·10⁶ y
cabe en un entero de 32 bits.

Detalles a tener en cuenta:

- la respuesta es el número de la sección del medio, contando desde 1;
- con n = 3 solo hay un trío.

## Soluciones optimizadas

`1910_implementation_optimized.java`. Java conserva el máximo de una terna deslizante. Retiene solo los dos valores anteriores, añade el nuevo y actualiza la mejor suma y la posición central desde uno si mejora estrictamente. La unicidad prometida del máximo basta para esa comparación. Cada suma es como máximo 3000000 y cabe en int. Entrada de bytes fija y salida numérica directa evitan Scanner, concatenaciones y formato general de enteros; nunca guarda la secuencia. Tiempo O(N), espacio auxiliar O(1).

**Mediciones históricas.** Accepted exacto Java 1.8 #11327450: 0.078 s / 356 KB. Comparación guardada del grupo de compiladores del 2026-11-20: tiempo 1/532, memoria 2/532. Bajo 1024 KB la admisión estricta solo usa tiempo: diez primeros o 15% superior, con empates compartidos y corte porcentual redondeado hacia arriba. Este Java no tiene asterisco porque pasa el criterio común de solo tiempo; no hay una meta separada de primer puesto. El registro optimizado documentado antes #11303787 era 0.125 s / 380 KB; es un par histórico distinto, no la medición de entonces de este fuente. La base didáctica Java permanece intacta.

- `1910_implementation_optimized.java` (#11335180): 0.093 s / 324 KB; base didáctica conservada `1910_implementation.java`: 0.156 s / 2372 KB.

La solución optimizada en C++ no guarda las secciones: las lee una a una
con `scanf` y recuerda solo las dos anteriores a la actual, que es todo
lo que necesita un trío: 128 KB en lugar de 192 KB, con el mismo tiempo.

### Nuevas versiones aceptadas

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

`1910_implementation_optimized.rs`. La entrada de C llama directamente al solucionador y vacía la salida de Rust antes de volver; se conserva la implementación de entrada habitual.

**Mediciones históricas.** Accepted #11328940 (Rust 1.75 x64): **0.015 s / 136 KB**. Comparación archivada: `1910_implementation.rs` (Rust 1.75 x64) — 0.031 s / 236 KB (#11303334).

La versión Java optimizada conserva la ventana de tres valores en una pasada. El bucle de dígitos usa un cursor local en un búfer recargable de 4 KB, en lugar de una llamada auxiliar y cambios de campos por byte. Formatea la suma positiva y el índice en un array de 16 bytes y escribe una vez. Bastan siete cifras para la suma, tres para el índice y dos separadores. Tiempo O(I+n), espacio O(B); Accepted con fuente cotejada #11335180 mide 0.093 s / 324 KB.

## Notas por lenguaje

Las cinco bases guardan todo el array. C++ ocupa O(n); Go/Java O(n+B), B longitud máxima de token/búfer de lectura. Python guarda tokens e íntegros, Rust String y vector: total O(L+n), L bytes de entrada. Tiempo incluyendo lectura O(L+n), recorrer ternas O(n). Solo mejora estricta actualiza máximo; unicidad evita ambigüedad. Con n=3 la posición es2 y suma máxima3000000 cabe en todos los tipos.

C++/Java optimizados conservan dos valores previos y usan O(1) de espacio
con búferes fijos. Java recarga un array de entrada de 4096 bytes; un token
puede cruzar recargas. Escribe las cifras de cada respuesta al revés en un
array de salida de 16 bytes e invierte ese tramo en el propio array, sin otro
array temporal de cifras. Rust optimizado también conserva dos valores, pero
read_to_end retiene los L bytes: espacio total O(L). La entrada C llama al
solucionador y vacía la salida Rust antes de retornar; los 64 bytes de salida
contienen suma e índice. En Python, map convierte perezosamente, pero
read().split() materializa todos los tokens: espacio O(L+n). Lee descriptor 0
sin salida inmediata. Todas estas versiones tardan O(L+n).

El Go sencillo lee texto y usa strconv.Atoi decimal, sin inferir la base con fmt.Fscan. Conserva el arreglo, el recorrido de ternas y su comentario. Accepted exacto #11333015: 0.031 s / 1084 KB; la antigua nota de fuente pendiente queda resuelta.

El ejemplo tiene sumas 13,19,21,26,18: respuesta 26 y posición central 5. Los casos fijos usan respuestas `.out` guardadas. Los generados obtienen la pareja esperada de `1910_implementation.cpp`, que recorre todas las ternas adyacentes. El generador garantiza un máximo único. El comprobador de tokens compara la pareja completa suma/posición. El manifiesto no ejecuta un oráculo aparte de sumas prefijas; el ejecutor prueba los programas nativos y PyPy real.

**Mediciones históricas.** Los [criterios comunes](../../RATING_CRITERIA.md) usan top diez/top15%, salvo1–10rivales exactos: referencia seleccionada y paso del juez. Excluir tiempos ajenos bajo.015s; memoria propia estrictamente bajo1024KB solo tiempo. Sin exención30% ni primer puesto aparte. C++391rivales actuales tras excluir606tiempos bajos, ambas tiempo1/392 pasan. Java531: rápida1/532 y356KB pasa; sencilla tiempo345/532/memoria261/532 falla, pero se conserva didáctica. Python149actuales(118CPython3.12,31PyPy3.10): base1/150 pasa, PyPy145/150 falla top10 y top15% cuyo corte23. Memoria240KB/rango1 no compensa tiempo; se conserva estrella. .140s/240KB frente a base.062s/452KB es intercambio memoria/tiempo, no aceleración.

Las referencias guardadas del mismo compilador dan límites Go de 0.031 s / 1380 KB; la base actual de 0.031 s / 1084 KB cumple ambos. Rust tiene un límite de 0.031 s según la segunda referencia y no compara memoria por debajo de 1024 KB. La base Rust de 0.031 s / 236 KB pasa; el Rust optimizado #11334938 de 0.046 s / 152 KB falla tiempo y conserva asterisco. Java #11335180 de 0.093 s / 324 KB ahora cumple por tiempo y cubre la posición Java restante.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1910_implementation.cpp](1910_implementation.cpp) | G++ 13.2 x64 | implementation | O(L+n) time; O(n) space | AC | 0.015 s | 192 KB | 11303319 |
| [1910_implementation.go](1910_implementation.go) | Go 1.14 x64 | implementation | O(L+n) time; O(n+B) space | AC | 0.031 s | 1084 KB | 11333015 |
| [1910_implementation.java](1910_implementation.java) | Java 1.8 | implementation | O(L+n) time; O(n+B) space | AC | 0.156 s | 2372 KB | 11303327 |
| [1910_implementation.py](1910_implementation.py) | Python 3.12 x64 | implementation | O(L+n) time; O(L+n) space | AC | 0.062 s | 452 KB | 11303331 |
| [1910_implementation.rs](1910_implementation.rs) | Rust 1.75 x64 | implementation | O(L+n) time; O(L+n) space | AC | 0.031 s | 236 KB | 11303334 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1910_implementation_optimized.cpp](1910_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(L+n) time; O(1) space | AC | 0.015 s | 128 KB | 11303648 |
| [1910_implementation_optimized.java](1910_implementation_optimized.java) | Java 1.8 | implementation | O(L+n) time; O(1) space | AC | 0.093 s | 324 KB | 11335180 |
| [1910_implementation_optimized.py](1910_implementation_optimized.py) \* | PyPy 3.10 x64 | implementation | O(L+n) time; O(L+n) space | AC | 0.140 s | 240 KB | 11324269 |
| [1910_implementation_optimized.rs](1910_implementation_optimized.rs) \* | Rust 1.75 x64 | implementation | O(L+n) time; O(L) space | AC | 0.046 s | 152 KB | 11334938 |

\* Accepted; aún no se alcanza el objetivo de [RATING_CRITERIA.md](../../RATING_CRITERIA.md). Esta versión puede optimizarse más.

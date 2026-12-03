# 2023. Pasos entre tres destinos

[Timus 2023](https://acm.timus.ru/problem.aspx?space=1&num=2023) · dificultad 40 · implementation

Problema original de Alex Samsonov, de la subregión oriental del NEERC 2014.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Accepted de la revisión actual de comentarios.** `2023_implementation_optimized.py` — #11335449, 0.062 s / 400 KB. Los algoritmos ejecutables no cambian. Cada par de tiempo y memoria procede de un único envío del código exacto; las comparaciones anteriores son históricas.

## Tarea

Tres destinos ocupan las posiciones consecutivas 0, 1 y 2 de una línea.
Cada etiqueta pertenece a un único destino según esta tabla completa:

| Posición | Etiquetas |
| --- | --- |
| 0 | Alice, Ariel, Aurora, Phil, Peter, Olaf, Phoebus, Ralph, Robin |
| 1 | Bambi, Belle, Bolt, Mulan, Mowgli, Mickey, Silver, Simba, Stitch |
| 2 | Dumbo, Genie, Jiminy, Kuzko, Kida, Kenai, Tarzan, Tiana, Winnie |

Procesa `n` etiquetas en el orden dado, empezando en la posición 0. Ir a
una posición adyacente cuesta un paso; procesar una etiqueta en su
destino no cuesta pasos. Calcula el total. El recorrido termina en el
último destino, sin obligación de volver a la posición 0. Las etiquetas
pueden repetirse. Límites: `1 ≤ n ≤ 1000`, 1 segundo, 64 MB.

## Entrada

La primera línea contiene `n`. Cada una de las siguientes `n` líneas
contiene una etiqueta de la tabla con la grafía y las mayúsculas
indicadas. Su orden es el de procesamiento. Las etiquetas solo tienen
letras y su longitud no supera siete.

## Salida

Un entero: el número total de pasos, entre 0 y `2n`, ambos incluidos.

## Evaluación

Las salidas se comparan token a token.

## Ejemplos

```
6
Dumbo
Bambi
Alice
Winnie
Tiana
Mulan
```

```
7
```

## Solución

Se busca la posición de cada etiqueta en la tabla y se camina hasta
ella: ir de la posición p a la q cuesta |p − q| pasos. Se suman estas
distancias, empezando en la posición 0. `O(n)`.

El recorrido cuesta O(n) tiempo y el acumulador de distancia solo necesita O(1) estado. El diccionario fijo de 27 etiquetas y los nombres de hasta siete letras son datos de tamaño constante. Los dos C++, Go, los dos Java y 2023_implementation_optimized.rs procesan la entrada incrementalmente y usan O(1) espacio auxiliar, incluidos sus búferes acotados. Ambos Python retienen toda la entrada y sus tokens; 2023_implementation.rs retiene un String de entrada y 2023_implementation_parsing_optimized.rs un Vec de bytes. Estos cuatro usan O(n) espacio auxiliar porque las longitudes de las etiquetas están acotadas. Recorrer byte a byte una entrada retenida no vuelve constante su almacenamiento.

En el ejemplo las posiciones son 0 → 2 → 1 → 0 → 2 → 2 → 1, y los pasos
2 + 1 + 1 + 2 + 0 + 1 = 7.

Detalles a tener en cuenta:

- el recorrido empieza en la posición 0, antes de la primera etiqueta;
- después de la última etiqueta no hay que volver.

## Soluciones optimizadas

Las soluciones optimizadas (C++, Java) leen la entrada byte a byte y no
guardan nombres. La única mayúscula de una etiqueta es la primera, y las
primeras letras distinguen las posiciones: A, P, O y R indican la
posición 0, B, M y S la posición 1, todas las demás la posición 2. Las
cifras de `n` no contienen mayúsculas, así que cada mayúscula de la
entrada empieza la etiqueta siguiente. C++: 100 KB en lugar de 400 KB,
con el mismo tiempo; Java: 0.078 s en lugar de 0.140 s y 344 KB en lugar
de 1964 KB.

Rust optimizado con entrada ordinaria #11303793 midió 0.031 s / 232 KB, frente a Rust sencillo #11303360 con 0.046 s / 424 KB. Reconoce mayúsculas en el flujo de bytes en vez de retener nombres y un mapa. Son observaciones Accepted emparejadas: 192 KB menos de memoria medida y un tick mostrado menos de tiempo; ejecuciones individuales no establecen una aceleración algorítmica repetible. Ambos siguen con tiempo O(n). La versión separada con entrada C #11328981 tiene su propia medida 0.015 s / 176 KB y retiene toda la entrada: su búfer O(n) no debe confundirse con el archivo que procesa un flujo.

### Nuevas versiones aceptadas

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

`2023_implementation_parsing_optimized.rs`. La entrada de C llama directamente al solucionador y vacía la salida de Rust antes de volver; se conserva la implementación de entrada habitual.

Accepted #11328981 (Rust 1.75 x64): **0.015 s / 176 KB**. Comparación archivada: `2023_implementation_optimized.rs` (Rust 1.75 x64) — 0.031 s / 232 KB (#11303793).

## Notas por lenguaje

Ningún lenguaje necesita nada especial.

**Mediciones históricas anteriores al reenvío de comentarios.** Identificar el armario por el primer byte del nombre y los tres grupos de iniciales. El envío aceptado 11301966 tardó 0.078 s y usó 352 KB. La versión sencilla tardó 0.078 s y usó 400 KB.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [2023_implementation.cpp](2023_implementation.cpp) | G++ 13.2 x64 | implementation | O(n) | AC | 0.015 s | 400 KB | 11303356 |
| [2023_implementation.go](2023_implementation.go) | Go 1.14 x64 | implementation | O(n) | AC | 0.015 s | 1156 KB | 11303357 |
| [2023_implementation.java](2023_implementation.java) | Java 1.8 | implementation | O(n) | AC | 0.140 s | 1964 KB | 11303358 |
| [2023_implementation.py](2023_implementation.py) | Python 3.12 x64 | implementation | O(n) | AC | 0.078 s | 400 KB | 11303359 |
| [2023_implementation.rs](2023_implementation.rs) | Rust 1.75 x64 | implementation | O(n) | AC | 0.046 s | 424 KB | 11303360 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [2023_implementation_optimized.cpp](2023_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(n) | AC | 0.015 s | 100 KB | 11303660 |
| [2023_implementation_optimized.java](2023_implementation_optimized.java) | Java 1.8 | implementation | O(n) | AC | 0.078 s | 344 KB | 11303663 |
| [2023_implementation_optimized.rs](2023_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(n) | AC | 0.031 s | 232 KB | 11303793 |
| [2023_implementation_optimized.py](2023_implementation_optimized.py) | Python 3.12 x64 | implementation | O(n) | AC | 0.062 s | 400 KB | 11335449 |
| [2023_implementation_parsing_optimized.rs](2023_implementation_parsing_optimized.rs) | Rust 1.75 x64 | implementation, parsing | O(n) | AC | 0.015 s | 176 KB | 11328981 |

# 2023. Pasos entre tres destinos

[Timus 2023](https://acm.timus.ru/problem.aspx?space=1&num=2023) · dificultad 40 · implementation

Problema original de Alex Samsonov, de la subregión oriental del NEERC 2014.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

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

El recorrido cuesta O(n) tiempo y el acumulador de distancia solo necesita O(1) estado. El diccionario fijo de 27 etiquetas y los nombres de hasta siete letras son datos de tamaño constante. Los dos C++, Go, los dos Java y la base Rust incremental con entrada ordinaria procesan la entrada incrementalmente y usan O(1) espacio auxiliar, incluidos sus búferes acotados. Ambos Python retienen toda la entrada y sus tokens; versión básica en Rust retiene un String de entrada y la versión Rust optimizada con entrada C un Vec de bytes. Estos cuatro usan O(n) espacio auxiliar porque las longitudes de las etiquetas están acotadas. Recorrer byte a byte una entrada retenida no vuelve constante su almacenamiento.

En el ejemplo las posiciones son 0 → 2 → 1 → 0 → 2 → 2 → 1, y los pasos
2 + 1 + 1 + 2 + 0 + 1 = 7.

Detalles a tener en cuenta:

- el recorrido empieza en la posición 0, antes de la primera etiqueta;
- después de la última etiqueta no hay que volver.

## Soluciones optimizadas

Las versiones optimizadas C++ y Java leen byte a byte sin guardar nombres. Cada etiqueta tiene una sola mayúscula, la inicial. A, P, O y R indican posición 0; B, M y S posición 1; las demás iniciales posición 2. Las cifras de n no tienen mayúsculas, por lo que cada mayúscula inicia la siguiente etiqueta.

La implementación alternativa de Rust con entrada normal reconoce iniciales mayúsculas en un flujo de bytes, sin conservar nombres ni un mapa de búsqueda. Ambos algoritmos Rust tardan O(n). La versión separada con entrada C conserva toda la entrada en bytes, por lo que su búfer O(n) debe distinguirse de la versión en flujo.

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

versión alternativa en Rust. La entrada de C llama directamente al solucionador y vacía la salida de Rust antes de volver; se conserva la implementación de entrada habitual.

## Notas por lenguaje

Ningún lenguaje necesita nada especial.

La versión optimizada en Python identifica el armario a partir del primer byte de cada nombre, con los mismos tres grupos de iniciales.

Las tablas siguen la [política de implementaciones](../../IMPLEMENTATION_POLICY.md). La básica conserva soluciones legibles y algoritmos diferentes útiles; una base que cumple ya cubre su lenguaje. Las filas optimizadas se eligen primero por tiempo registrado y luego por menor memoria a igual tiempo. Los nombres históricos no determinan el papel en la tabla.

Comparaciones actuales de pares con el mínimo de tiempo compartido: C++: igual tiempo de comparación con menor memoria registrada; Java: menores tiempo y memoria registrados; Python: menor tiempo registrado con igual memoria; Rust (frente a ambas bases): menores tiempo y memoria registrados. Son observaciones del proceso completo, distintas de las cotas asintóticas anteriores; no demuestran aceleraciones causales ni generales reproducibles.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2023_implementation.cpp](2023_implementation.cpp) | G++ 13.2 x64 | implementation | O(n) | AC | 0.015 s | 400 KB | 11303356 |
| [2023_implementation.go](2023_implementation.go) | Go 1.14 x64 | implementation | O(n) | AC | 0.015 s | 1156 KB | 11303357 |
| [2023_implementation.java](2023_implementation.java) | Java 1.8 | implementation | O(n) | AC | 0.140 s | 1964 KB | 11303358 |
| [2023_implementation.py](2023_implementation.py) | Python 3.12 x64 | implementation | O(n) | AC | 0.078 s | 400 KB | 11303359 |
| [2023_implementation.rs](2023_implementation.rs) | Rust 1.75 x64 | implementation | O(n) | AC | 0.046 s | 424 KB | 11303360 |
| [2023_implementation_parsing.rs](2023_implementation_parsing.rs) | Rust 1.75 x64 | implementation | O(n) | AC | 0.031 s | 232 KB | 11303793 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2023_implementation_optimized.cpp](2023_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(n) | AC | 0.015 s | 100 KB | 11303660 |
| [2023_implementation_optimized.java](2023_implementation_optimized.java) | Java 1.8 | implementation | O(n) | AC | 0.078 s | 344 KB | 11303663 |
| [2023_implementation_optimized.py](2023_implementation_optimized.py) | Python 3.12 x64 | implementation | O(n) | AC | 0.062 s | 400 KB | 11335449 |
| [2023_implementation_parsing_optimized.rs](2023_implementation_parsing_optimized.rs) | Rust 1.75 x64 | implementation, parsing | O(n) | AC | 0.015 s | 176 KB | 11328981 |

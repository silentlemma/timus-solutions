# 1654. Eliminar pares iguales adyacentes

[Timus 1654](https://acm.timus.ru/problem.aspx?space=1&num=1654) · dificultad 60 · implementation

Problema original de Vladimir Yakovlev (idea de Alexander Klepinin), del cuarto de final de la subregión oriental del NEERC 2008.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un texto sin dos letras vecinas iguales se cifró insertando, muchas
veces, un par de letras iguales en cualquier lugar. Hay que quitar todos
los pares insertados e imprimir el texto original.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

Una línea de hasta 200000 letras latinas minúsculas.

## Salida

El texto restaurado (posiblemente vacío).

## Ejemplos

### Ejemplo 1

Entrada:

```
abccbadde
```

Salida:

```
e
```

## Solución

Quitar un par de vecinas iguales es como cancelar x · x = 1 en un grupo
donde cada letra es su propia inversa, y esas reducciones siempre acaban
en el mismo texto, en cualquier orden. El texto original no tiene vecinas
iguales, así que es exactamente esa forma reducida.

Una pila la calcula en una pasada: una letra igual a la cima de la pila
la cancela y cualquier otra se apila. `O(n)`.

Detalles a tener en cuenta:

- quitar pares puede juntar nuevas letras iguales (`abba` desaparece por
  completo, prueba 04), así que una sola pasada de izquierda a derecha sin
  pila no basta;
- tres letras iguales dejan una (prueba 06);
- la respuesta puede ser una línea vacía (pruebas 02, 04).

Se verifican independientemente explorando todos los órdenes de borrar parejas en entradas pequeñas y casos máximos construidos. Son comprobaciones locales, no nuevas mediciones del juez.

El invariante prueba unicidad de forma elemental. Tras cada prefijo la pila es irreducible y resulta de eliminaciones válidas. Leer xx deja intacta cualquier pila reducida: si su cima es x, el primero la quita y el segundo la restaura; si no, el primero apila y el segundo desapila. Insertar o borrar xx en cualquier sitio no cambia la pila final; el original irreducible coincide con ese resultado único. Una inserción/extracción por letra: variantes dinámicas O(n+1) trabajo y O(n) espacio auxiliar peor caso, no constante. Si h es el máximo largo de prefijo reducido intermedio, hay como máximo h letras vivas en la pila lógica, aun con respuesta vacía. La capacidad reservada puede ser mayor; se detalla abajo junto a entrada y búferes.

## Evaluación

El repositorio usa `judging: tokens`: palabra restaurada minúscula exacta, o cero tokens si queda vacía. Ignora blancos: localmente vacío puede ser archivo vacío o línea vacía. Rechaza caja/letras erróneas, tokens extra o token no vacío para resultado vacío. No permite borrar letras iguales no adyacentes. El oráculo independiente explora toda eliminación disponible de pareja adyacente igual y reúne resultados irreducibles, sin repetir la pila. El ejemplo propio del archivo está en 01; 09 cruza frontera de lectura de 4096 bytes con una pareja. gen4 usa semilla 4, modo 1: base corta con bloques insertados equilibrados. Esta semilla concreta produce rachas impares de largos 3, 5 y 3 antes de un sufijo alternante: la nota anterior también es correcta, aunque modo 1 no obliga ese patrón para toda semilla.

## Soluciones optimizadas

C++ lee bloques de 4096 bytes hacia pila char estática de 200000: 204096 bytes de elementos, antes de escalares/alineación/stdio, reservados incluso con entrada corta. Fwrite emite prefijo vivo y después salto aparte. Java tiene pila de 200000 bytes y entrada de 1024: 201024 bytes de elementos antes de cabeceras/runtime; crear arreglo fijo inicializa MAX_LENGTH elementos. Escribe prefijo, salto y flush. Quitan cadena completa separada, pero reservan O(MAX_LENGTH), no O(1); Java incluye O(MAX_LENGTH+n) inicialización/proceso.

Rust reserva vector de bytes MAX_LENGTH+2, lee toda entrada y compacta dentro: escritura nunca supera lectura. Trunca, añade salto y write_all. Sin pila separada, solo O(1) escalares adicionales al búfer reservado O(MAX_LENGTH), pero no lee en flujo. Python lee bloques de 4096 a bytearray dinámico y emite pila y salto directamente, sin retener entrada completa ni decodificar salida. Aún necesita O(h+4096), peor O(n+4096). Filtrar no minúsculas omite fin de línea; entrada válida sigue siendo una línea minúscula.

Pares Accepted, didáctico→optimizado: C++ #11288568 (0,031 s / 988 KB)→#11303631 (0,015 s / 284 KB); Java #11288573 (0,093 s / 3828 KB)→#11303632 (0,078 s / 660 KB); Python #11288572 (0,109 s / 1424 KB)→#11303769 (0,093 s / 820 KB); Rust #11288574 (0,015 s / 936 KB)→#11303633 (0,015 s / 396 KB). Los tres primeros muestran menos tiempo, Rust igual. Son pares del juez, no prueba controlada de aceleración intrínseca; no se mezclan mejores valores de distintas ejecuciones.

## Notas por lenguaje

C++ didáctico retiene dos cadenas dinámicas; Go entrada, slice byte reservado al largo de entrada y conversión final a string para fmt.Println. Java retiene String de entrada, copia toCharArray y pila StringBuilder de caracteres. Python guarda bytes de entrada, bytearray y salida decodificada; Rust String de entrada y Vec<u8> separado, consumido luego por String::from_utf8 sin requerir otra copia de pila de salida. Peor espacio dinámico O(n). Se conservan compactos distintos junto a didácticos.

La caché confirma cobertura por familia bajo [criterios comunes](../../RATING_CRITERIA.md): solo tiempo estrictamente bajo 1024 KB; ambas métricas desde ese límite. Se aplican referencia exacta pequeña/tick, sin exigir primer puesto o mejora relativa. C++ compacto pasa, sencillo se conserva por claridad/corrección; otras bases y cuatro alternativas pasan. No hacen falta copias rápidas idénticas. Nueve fuentes, comentarios y pares Accepted/compilador/tiempo/memoria permanecen intactos.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1654_implementation.cpp](1654_implementation.cpp) | G++ 13.2 x64 | implementation | O(n+1) time; O(n) worst-case auxiliary storage | AC | 0.031 s | 988 KB | 11288568 |
| [1654_implementation.go](1654_implementation.go) | Go 1.14 x64 | implementation | O(n+1) time; O(n) worst-case auxiliary storage | AC | 0.015 s | 3072 KB | 11288569 |
| [1654_implementation.java](1654_implementation.java) | Java 1.8 | implementation | O(n+1) time; O(n) worst-case auxiliary storage | AC | 0.093 s | 3828 KB | 11288573 |
| [1654_implementation.py](1654_implementation.py) | Python 3.12 x64 | implementation | O(n+1) time; O(n) worst-case auxiliary storage | AC | 0.109 s | 1424 KB | 11288572 |
| [1654_implementation.rs](1654_implementation.rs) | Rust 1.75 x64 | implementation | O(n+1) time; O(n) worst-case auxiliary storage | AC | 0.015 s | 936 KB | 11288574 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1654_implementation_optimized.cpp](1654_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(n+1) time; O(MAX_LENGTH+4096) reserved bytes | AC | 0.015 s | 284 KB | 11303631 |
| [1654_implementation_optimized.java](1654_implementation_optimized.java) | Java 1.8 | implementation | O(n+MAX_LENGTH) time; O(MAX_LENGTH+1024) byte arrays | AC | 0.078 s | 660 KB | 11303632 |
| [1654_implementation_optimized.py](1654_implementation_optimized.py) | Python 3.12 x64 | implementation | O(n+1) time; O(h+4096) stack/chunk bytes, h<=n | AC | 0.093 s | 820 KB | 11303769 |
| [1654_implementation_optimized.rs](1654_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(n+1) processing; O(MAX_LENGTH) reserved buffer, O(1) extra state | AC | 0.015 s | 396 KB | 11303633 |

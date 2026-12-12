# 1581. Descripción de tramos iguales

[Timus 1581](https://acm.timus.ru/problem.aspx?space=1&num=1581) · dificultad 41 · implementation

Problema original de Alex Samsonov, del USU Junior Contest (XIV Campeonato Abierto por Equipos de Programación para Escolares de la Región de Sverdlovsk), octubre de 2007.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Una secuencia de 1 ≤ N ≤ 1000 números del 1 al 10 se dicta por tramos: para
cada tramo de números iguales se dice primero cuántos hay y luego qué
número es. Hay que imprimir los números dictados.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

La primera línea contiene N. La segunda contiene los N enteros separados por espacios.

## Salida

Las longitudes y los valores de los tramos, en orden, en una línea.

## Evaluación

Las pruebas comparan la salida completa quitando solo blancos finales. Emita pares longitud/valor en orden, en una línea y con un espacio entre números. Blancos iniciales, espaciado interno, pares ausentes y tokens extra siguen siendo significativos.

## Ejemplos

### Ejemplo 1

Entrada:

```
9
10 10 1 1 1 10 2 2 10
```

Salida:

```
2 10 3 1 1 10 2 2 1 10
```

## Solución

Se recorren los números y se cortan en tramos máximos de valores
iguales; de cada tramo se imprimen su longitud y luego su valor. `O(N)`.

Detalles a tener en cuenta:

- un tramo puede ser la secuencia entera, de hasta 1000 números
  (prueba 05);
- los valores iguales separados por al menos un valor distinto forman rachas separadas (prueba 04);
- 10 es un solo número, así que hay que leer números y no caracteres.

Todas las implementaciones didácticas almacenan O(N) números. C++ imprime directamente; Go/Java/Python/Rust también reúnen O(N) datos de salida, y Python/Rust leen O(I) texto completo. Python materializa un grupo con list(run), como máximo N elementos. Java/Rust de flujo guardan O(1) estado numérico: Java aún acumula O(N) caracteres y usa búfer fijo de 1024 bytes; Rust escribe mediante BufWriter fijo de 1024 bytes. El Go de parsing aún almacena O(N) números y cadenas de salida; su búfer recargable de 8192 bytes no hace constante la memoria total. Todos procesan O(N), más O(I) de lectura.

La alternativa básica Rust en flujo analiza los bytes de la entrada bloqueada y escribe mediante BufWriter sin guardar la secuencia. Su ejecución registrada usa menos memoria y más tiempo que Rust básico, por lo que permanece como alternativa básica.

## Soluciones optimizadas

Java optimizado analiza las rachas con un búfer de entrada de 1024 bytes sin guardar la secuencia y acumula la respuesta formateada en StringBuilder. Go optimizado especializa la lectura de enteros y la salida, conservando las colecciones de números y respuesta. Ambos registran menor tiempo y memoria que sus versiones didácticas; esto no prueba una aceleración portable.

## Notas por lenguaje

Rigen los [criterios comunes](../../RATING_CRITERIA.md): diez primeros o 15% superior para las cinco familias; con menos de 1024 KB solo tiempo. Si hay 1–10 rivales elegibles en el compilador exacto, se sustituyen puestos por la primera/segunda/tercera referencia robusta y 15% de tolerancia, con al menos un tick mostrado en tiempo. Se excluyen rivales menores de 0.015 s antes de seleccionar la muestra; el tiempo propio menor de 0.015 s se eleva a 0.015 s. Los empates comparten puesto.

C++, Go, Python y Rust sencillos ya cubren los requisitos; Java usa su variante separada en flujo. Go alternativo especializa la lectura de enteros y la salida de cadenas, pero conserva las colecciones habituales de números y salida. Ambas versiones Rust cumplen el criterio temporal aplicable; la memoria por sí sola no prueba un cálculo más rápido.

Las tablas siguen la [política de implementaciones](../../IMPLEMENTATION_POLICY.md). La básica conserva soluciones legibles y algoritmos diferentes útiles; una base que cumple ya cubre su lenguaje. Las filas optimizadas se eligen primero por tiempo registrado y luego por menor memoria a igual tiempo. Los nombres históricos no determinan el papel en la tabla.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1581_implementation.cpp](1581_implementation.cpp) | G++ 13.2 x64 | implementation | O(N) | AC | 0.015 s | 196 KB | 11287897 |
| [1581_implementation.go](1581_implementation.go) | Go 1.14 x64 | implementation | O(N) | AC | 0.031 s | 1268 KB | 11287898 |
| [1581_implementation.java](1581_implementation.java) | Java 1.8 | implementation | O(N) | AC | 0.125 s | 2404 KB | 11287900 |
| [1581_implementation.py](1581_implementation.py) | Python 3.12 x64 | implementation | O(N) | AC | 0.062 s | 372 KB | 11303372 |
| [1581_implementation.rs](1581_implementation.rs) | Rust 1.75 x64 | implementation | O(N) | AC | 0.015 s | 308 KB | 11303373 |
| [1581_implementation_parsing.rs](1581_implementation_parsing.rs) | Rust 1.75 x64 | implementation | O(N) | AC | 0.031 s | 208 KB | 11303625 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1581_implementation_optimized.java](1581_implementation_optimized.java) | Java 1.8 | implementation | O(N) | AC | 0.093 s | 436 KB | 11303624 |
| [1581_implementation_parsing_optimized.go](1581_implementation_parsing_optimized.go) | Go 1.14 x64 | implementation, parsing | O(N) | AC | 0.015 s | 1044 KB | 11328906 |

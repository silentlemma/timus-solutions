# 1446. Agrupación estable por casas

[Timus 1446](https://acm.timus.ru/problem.aspx?space=1&num=1446) · dificultad 91 · implementation

Problema original de Stanislav Vasiliev, del Décimo Campeonato Universitario de Programación por Equipos de los Urales, 24–25 de marzo de 2006.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

N estudiantes de primer año (1 ≤ N ≤ 1000) fueron repartidos en casas;
para cada estudiante, en el orden de la ceremonia, una línea tiene el
nombre (letras latinas, espacios y guiones, como mucho 200 caracteres) y
la siguiente la casa. Hay que imprimir las listas de Slytherin,
Hufflepuff, Gryffindor y Ravenclaw en ese orden: el nombre de la casa
con dos puntos y luego sus estudiantes, uno por línea, en el orden de la
ceremonia, con una línea vacía entre listas. Cada casa recibe al menos
un estudiante.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

N y luego 2N líneas: el nombre y la casa de cada estudiante.

## Salida

Las cuatro listas.

## Evaluación

Un comprobador específico normaliza CRLF/CR y permite saltos de línea finales, pero conserva los espacios de cada nombre, incluido el último. Deben coincidir exactamente el orden de casas, los dos puntos, la escritura de los nombres, el orden de ceremonia y las líneas vacías entre casas.

## Ejemplos

### Ejemplo 1

Entrada:

```
6
Mira Stone
Ravenclaw
Leon North
Slytherin
Iris Vale
Ravenclaw
Owen Fox
Gryffindor
Nora Reed
Hufflepuff
Zed Lake
Slytherin
```

Salida:

```
Slytherin:
Leon North
Zed Lake

Hufflepuff:
Nora Reed

Gryffindor:
Owen Fox

Ravenclaw:
Mira Stone
Iris Vale
```

## Solución

La entrada se lee línea a línea, porque los nombres tienen espacios, y
cada nombre se añade a la lista de su casa; luego se imprimen las listas
en el orden pedido. Del nombre solo se quita el salto de línea, así que
los espacios interiores quedan tal cual. `O(N)` líneas.

Espacio auxiliar sencillo O(N+S), donde S es el total de caracteres de nombres: se conservan nombres y entradas de listas hasta imprimir. Lectores de toda la entrada retienen además I bytes. Procesar cuesta O(I+O) operaciones de bytes; O(N) de la tabla considera constante el límite de 200 caracteres.

Detalles a tener en cuenta:

- leer por palabras parte los nombres (pruebas 01, 03, 04);
- un estudiante puede llamarse como una casa (prueba 03);
- el orden de las casas en la salida no es alfabético.

## Soluciones optimizadas

Python guarda un bytearray por casa y conserva el orden de la ceremonia. Cachea readline binario, elimina solo CR/LF de los nombres y agrupa la salida sin dividir toda la entrada. Vacía la respuesta antes de salir directamente del intérprete. Tiempo O(I+O), nombres almacenados O(I), con I y O los tamaños de entrada y salida en bytes.

Rust lee líneas incrementalmente, busca la casa entre cuatro nombres fijos y añade el nombre a su búfer de bytes sin mapa. Java lee bloques de 4 KB, reconoce la casa por su inicial distintiva y copia nombres a flujos por casa sin crear Strings de nombres. C++ guarda nombres en matrices de caracteres fijas y agrupa punteros por casa. Todas conservan la agrupación estable y almacenamiento lineal del texto.

## Notas por lenguaje

La lectura por líneas conserva espacios y guiones; las versiones sencillas priorizan cadenas y contenedores legibles. Las tablas contienen las mediciones emparejadas del código exacto; se usan los [criterios compartidos](../../RATING_CRITERIA.md). La medición C++ inferior a un tick se mantiene en la tabla y la comparación usa el mínimo temporal de los criterios.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1446_implementation.cpp](1446_implementation.cpp) | G++ 13.2 x64 | implementation | O(N) | AC | 0.031 s | 520 KB | 11286303 |
| [1446_implementation.go](1446_implementation.go) | Go 1.14 x64 | implementation | O(N) | AC | 0.015 s | 1672 KB | 11286304 |
| [1446_implementation.java](1446_implementation.java) | Java 1.8 | implementation | O(N) | AC | 0.125 s | 2324 KB | 11286306 |
| [1446_implementation.py](1446_implementation.py) | Python 3.12 x64 | implementation | O(N) | AC | 0.062 s | 1520 KB | 11286305 |
| [1446_implementation.rs](1446_implementation.rs) | Rust 1.75 x64 | implementation | O(N) | AC | 0.015 s | 980 KB | 11286307 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1446_implementation_optimized.java](1446_implementation_optimized.java) | Java 1.8 | implementation | O(N) | AC | 0.062 s | 1180 KB | 11303748 |
| [1446_implementation_optimized.py](1446_implementation_optimized.py) | Python 3.12 x64 | implementation | O(N) | AC | 0.046 s | 792 KB | 11335938 |
| [1446_implementation_optimized.rs](1446_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(N) | AC | 0.015 s | 492 KB | 11303607 |
| [1446_implementation_optimized.cpp](1446_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(N) | AC | 0.001 s | 416 KB | 11303747 |

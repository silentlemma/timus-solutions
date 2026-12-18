# 1423. Buscar una rotación de bytes

[Timus 1423](https://acm.timus.ru/problem.aspx?space=1&num=1423) · dificultad 170 · strings

Problema original de Nikita Rybak, Ilya Grebnov y Dmitry Kovalioff, de Timus Top Coders: First Challenge.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Las cadenas S y T tienen la misma longitud N (1 ≤ N ≤ 250 000) y
constan de caracteres con códigos de 33 a 255. Un desplazamiento cíclico
lleva el último carácter de una cadena al principio. Hay que imprimir un
número X (0 ≤ X < N) tal que X desplazamientos conviertan S en T, o −1
si no existe; vale cualquier X.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

Línea 1: N (1≤N≤250000); línea 2: exactamente N bytes de S; línea 3: exactamente N bytes de T. Sus bytes tienen valores 33..255 y deben preservarse como bytes, sin interpretar caracteres UTF-8 ni separadores Unicode.

## Salida

X o −1.

## Evaluación

El verificador exige un entero decimal. Solo acepta −1 si la referencia indica que no hay solución. En otro caso comprueba 0 ≤ X < N y que la rotación a la derecha produzca T. Las cadenas periódicas pueden admitir varias respuestas.

## Ejemplos

### Ejemplo 1

Entrada:

```
7
cabinet
netcabi
```

Salida:

```
3
```

## Solución

Las N ventanas de longitud N que empiezan entre 0 y N−1 en S+S son todas las rotaciones a la izquierda. Una coincidencia en k da la rotación derecha (N−k) mod N. Si no hay ninguna se devuelve −1. La ventana en N repite la primera.

KMP calcula la función prefijo de T y recorre los primeros 2N−1 bytes de S+S. Al fallar retrocede al borde propio más largo que aún permite continuar. Los aumentos de la longitud coincidente acotan los retrocesos. El tiempo y el espacio son O(N). Python aplica bytes.find a toda la cadena duplicada. El coste incluye la copia lineal y la búsqueda de la biblioteca, con espacio O(N).

## Soluciones optimizadas

Go lee bloques de bytes de longitud fija y Rust encadena dos segmentos. Ambos usan prefijos de 32 bits, suficientes para N ≤ 250000. Igualan el tiempo básico con menos memoria. Java lee en arreglos de bytes y usa un índice circular, mejorando ambas medidas. Python usa entrada y salida binarias directas y termina tras escribir la respuesta. Aquí tarda menos pero usa más memoria.

## Notas por lenguaje

C++ duplica S explícitamente. Java básico asigna un carácter a cada byte mediante ISO-8859-1. Las versiones básicas de Go y Rust y ambas de Python guardan toda la entrada. Los bytes 133 y 160 son datos. El ejecutor convierte el texto de prueba almacenado en UTF-8 a Latin-1 antes de ejecutar.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1423_strings.cpp](1423_strings.cpp) | G++ 13.2 x64 | strings | O(N) | AC | 0.015 s | 1940 KB | 11286160 |
| [1423_strings.go](1423_strings.go) | Go 1.14 x64 | strings | O(N) | AC | 0.031 s | 4268 KB | 11286161 |
| [1423_strings.java](1423_strings.java) | Java 1.8 | strings | O(N) | AC | 0.156 s | 5744 KB | 11307252 |
| [1423_strings.py](1423_strings.py) | Python 3.12 x64 | strings | Linear I/O plus runtime substring search, O(N) bytes | AC | 0.109 s | 1372 KB | 11286163 |
| [1423_strings.rs](1423_strings.rs) | Rust 1.75 x64 | strings | O(N) | AC | 0.031 s | 3052 KB | 11286168 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1423_strings_optimized.go](1423_strings_optimized.go) | Go 1.14 x64 | strings | O(N) | AC | 0.031 s | 2544 KB | 11307255 |
| [1423_strings_optimized.java](1423_strings_optimized.java) | Java 1.8 | strings | O(N) | AC | 0.109 s | 1920 KB | 11326951 |
| [1423_strings_optimized.py](1423_strings_optimized.py) | Python 3.12 x64 | strings | Linear I/O plus runtime substring search; O(N) bytes | AC | 0.078 s | 1640 KB | 11341319 |
| [1423_strings_optimized.rs](1423_strings_optimized.rs) | Rust 1.75 x64 | strings | O(N) time; O(N) space | AC | 0.031 s | 1804 KB | 11325527 |

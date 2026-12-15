# 1213. Reunir cargas en un vértice

[Timus 1213](https://acm.timus.ru/problem.aspx?space=1&num=1213) · dificultad 170 · graphs

Problema original de Evgeny Krokhalev, del USU Open Collegiate Programming Contest, octubre de 2002, Junior Session.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Cada vértice de un grafo no dirigido y conexo de hasta 30 vértices tiene una carga inicial. En un movimiento se traslada todo el contenido de un vértice a uno vecino y allí se combinan las cargas. Se pide el mínimo de movimientos para reunirlo todo en el vértice designado.

Tiempo límite: 1 segundo. Memoria límite: 64 MB.

## Entrada

La primera línea indica el destino. Cada arista ocupa una línea con dos nombres separados por `-`. Una línea que contiene solo `#` termina la entrada. Los nombres constan de hasta 20 letras latinas y dígitos y distinguen mayúsculas de minúsculas.

## Salida

Imprime el número mínimo de movimientos.

## Evaluación

Las pruebas del repositorio comparan exactamente los tokens de salida; los espacios entre tokens no son significativos.

## Ejemplos

### Ejemplo 1

Entrada:

```
Dock
Dock-A1
A1-a1
a1-B2
Dock-B2
#
```

Salida:

```
3
```

## Solución

Se cuentan los nombres distintos, incluido el destino. Cada uno de los otros U−1 vértices debe enviar su carga inicial al menos una vez y cada paso tiene un solo emisor. En un árbol generador con raíz en el destino se procesan los hijos antes que sus padres. Cada vértice salvo la raíz envía todo a su padre una vez. Así bastan U−1 pasos y se evita construir el árbol. Si no hay aristas solo existe el destino y el resultado es cero.

Sean P el número de aristas, A ≤ 20 la longitud máxima de un nombre, I los bytes de entrada, H la longitud máxima de línea y B el tamaño del búfer. El conjunto ordenado de C++ usa tiempo O(I + P A log(U+1)). Las demás versiones básicas usan tablas hash y tiempo esperado O(I + P A). Los nombres ocupan O(U A). Go y Java leen por tokens con búfer, mientras Python y Rust conservan además O(I) datos de entrada.

## Soluciones optimizadas

C++ y Rust recorren hasta 30 nombres por búsqueda, en tiempo total O(I + P U A). C++ usa una tabla fija de 30 × 21 y un búfer de 42 bytes incluido el terminador. Rust lee por líneas. Java conserva el conjunto hash y sustituye Scanner y split por lectura con búfer y búsqueda del guion. Rust y Java usan espacio O(U A + H + B). C++ empata en tiempo y reduce la memoria, mientras Java y Rust mejoran ambas medidas.

## Notas por lenguaje

Las versiones básicas de Go y Python ya cumplen los objetivos. Se conservan los nombres como cadenas para distinguir las mayúsculas y los ceros iniciales.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1213_graphs.cpp](1213_graphs.cpp) | G++ 13.2 x64 | graphs | O(I + P A log(U+1)) time; O(U A) space | AC | 0.015 s | 392 KB | 11283651 |
| [1213_graphs.go](1213_graphs.go) | Go 1.14 x64 | graphs | O(I + P A) expected time; O(U A + B) space | AC | 0.015 s | 1064 KB | 11283652 |
| [1213_graphs.java](1213_graphs.java) | Java 1.8 | graphs | O(I + P A) expected time; O(U A + B) space | AC | 0.109 s | 1876 KB | 11283654 |
| [1213_graphs.py](1213_graphs.py) | Python 3.12 x64 | graphs | O(I + P A) expected time; O(I + U A) space | AC | 0.078 s | 384 KB | 11283653 |
| [1213_graphs.rs](1213_graphs.rs) | Rust 1.75 x64 | graphs | O(I + P A) expected time; O(I + U A) space | AC | 0.062 s | 416 KB | 11283655 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1213_graphs_optimized.cpp](1213_graphs_optimized.cpp) | G++ 13.2 x64 | graphs | O(I + P U A) time; fixed name table | AC | 0.015 s | 100 KB | 11307251 |
| [1213_graphs_optimized.java](1213_graphs_optimized.java) | Java 1.8 | graphs | O(I + P A) expected time; O(U A + H + B) space | AC | 0.078 s | 524 KB | 11307254 |
| [1213_graphs_optimized.rs](1213_graphs_optimized.rs) | Rust 1.75 x64 | graphs | O(I + P U A) time; O(U A + H + B) space | AC | 0.031 s | 204 KB | 11307256 |

# 1322. Reconstrucción de una cadena a partir de rotaciones ordenadas

[Timus 1322](https://acm.timus.ru/problem.aspx?space=1&num=1322) · dificultad 179 · strings

Problema original con idea de Alexander Klepinin, preparado por Alexander Klepinin y Stanislav Vasiliev, del Octavo Campeonato Estudiantil por Equipos de Programación de los Urales, Ekaterimburgo, 11–16 de marzo de 2004.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un cifrador toma un texto de hasta 100 000 caracteres, escribe todas
sus rotaciones cíclicas, las ordena y devuelve la última columna de la
tabla ordenada junto con el número K de la fila que contiene el texto
original. Dados K y la última columna, hay que recuperar el texto. Los
caracteres son letras y el guion bajo, ordenados así: A a Z, luego `_`,
luego a a z.

Límite de tiempo: 0,25 segundos. Límite de memoria: 64 MB.

## Entrada

Un entero K en la primera línea y la última columna de longitud n
en la segunda, 1 ≤ K ≤ n ≤ 100000. Las filas se numeran desde 1 en
orden lexicográfico creciente. La entrada es un resultado válido del
cifrador descrito; filas periódicas iguales identifican el mismo texto.

## Salida

El texto original.

## Comprobación

Comparación por tokens (`judging: tokens` en `tests/tests.json`): exactamente
un mensaje descifrado, respetando mayúsculas y guiones bajos. Se pide
una línea; el espacio alrededor no afecta la comparación.

## Ejemplos

### Ejemplo 1

Entrada:

```
2
_toCocCa
```

Salida:

```
Coco_Cat
```

## Solución

En la tabla de Burrows–Wheeler, mover la última letra c al principio conserva el orden lexicográfico dentro del grupo que termina en c. La aparición j de c en la última columna corresponde así a la aparición j en la primera. Ordenar de forma estable los índices de la última columna construye el mapa inverso. Con índices desde cero, la fila order[r] es la fila r rotada una posición a la izquierda.

Se parte de K−1. Se pasa a order[r] y se emite el último carácter de esa fila, que era el primero antes del giro. Tras n pasos se recupera el mensaje. Las rotaciones iguales son intercambiables, así que incluso si un texto periódico regresa antes al inicio hay que emitir exactamente n caracteres. ASCII sitúa el guion bajo entre mayúsculas y minúsculas.

## Soluciones optimizadas

C++ y Java empaquetan índice y carácter en 32 bits. Un índice menor que 100000 requiere 17 bits y ASCII ocupa siete. Una consulta proporciona ambos campos y la salida se emite en flujo. C++ reserva columna e índices para la longitud máxima, Java una columna fija y n entradas empaquetadas. Rust usa una entrada nativa con lectura por bloques, guarda la última columna, los índices u32 y los bytes decodificados y vacía la salida. C++ ahorra memoria con el mismo tiempo tras aplicar el mínimo de comparación de 0,015 s. Rust mejora ambas medidas. Java ahorra memoria con el mismo tiempo.

## Notas por lenguaje

Python usa ordenación estable por comparación en O(n log(n+1)) en el peor caso. Los demás usan ordenación por conteo en O(n+128). Leer I bytes y emitir la respuesta añade O(I+n). El espacio dinámico es lineal más la entrada retenida, completa en Python y en Rust y Java básicos. Con capacidad C = 100000 los vectores compactos de C++ y Java ocupan O(C+128) y O(C+n+128), respectivamente. Las pruebas reconstruyen la tabla de rotaciones de los casos pequeños y comprueban todas las filas iguales.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1322_strings.cpp](1322_strings.cpp) | G++ 13.2 x64 | strings | O(n) | AC | 0.015 s | 1036 KB | 11284953 |
| [1322_strings.go](1322_strings.go) | Go 1.14 x64 | strings | O(n) | AC | 0.015 s | 2624 KB | 11284954 |
| [1322_strings.java](1322_strings.java) | Java 1.8 | strings | O(n) | AC | 0.093 s | 3152 KB | 11284956 |
| [1322_strings.py](1322_strings.py) | Python 3.12 x64 | strings | O(n log n) | AC | 0.078 s | 6308 KB | 11284955 |
| [1322_strings.rs](1322_strings.rs) | Rust 1.75 x64 | strings | O(n) | AC | 0.031 s | 1108 KB | 11284957 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1322_strings_optimized.cpp](1322_strings_optimized.cpp) | G++ 13.2 x64 | strings | O(n) | AC | 0.001 s | 588 KB | 11307290 |
| [1322_strings_optimized.java](1322_strings_optimized.java) | Java 1.8 | strings | O(n) | AC | 0.093 s | 924 KB | 11307302 |
| [1322_strings_implementation_optimized.rs](1322_strings_implementation_optimized.rs) | Rust 1.75 x64 | strings, implementation | O(n) | AC | 0.015 s | 620 KB | 11331105 |

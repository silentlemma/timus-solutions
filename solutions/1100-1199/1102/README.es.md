# 1102. Partir una línea en las palabras de un diálogo extraño

[Timus 1102](https://acm.timus.ru/problem.aspx?space=1&num=1102) · dificultad 176 · strings

Problema original de Katya Ovechkina, del Tetrahedron Team Contest, mayo de 2001.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un diálogo es cualquier secuencia de las palabras `out`, `output`,
`puton`, `in`, `input` y `one`, escrita sin espacios. Para cada una de
`N` líneas (`N ≤ 1000`, letras minúsculas, `≤ 4 · 10^6` letras en total)
imprime `YES` si es un diálogo y `NO` si no.

Límite de tiempo: 1 segundo. Límite de memoria: 16 MB.

## Entrada

`N` (`1 ≤ N ≤ 1000`) y luego `N` líneas no vacías de letras latinas
minúsculas.

## Salida

`YES` o `NO` para cada línea.

## Evaluación

La salida se compara token a token; los espacios en blanco de más no
importan.

## Ejemplos

### Ejemplo 1

Entrada:

```
7
outoneinput
outputon
inputoneputon
oneput
outoutp
ininputone
putonoutonee
```

Salida:

```
YES
YES
YES
NO
NO
YES
NO
```

## Solución

Leídas hacia delante, las palabras se solapan mal: `out` empieza
`output`, `in` empieza `input`, y `output` + `one` se lee como `out` +
`puton` + `e`. Leídas hacia atrás se convierten en `tuo`, `tuptuo`,
`notup`, `ni`, `tupni` y `eno`, y ninguna es el principio de otra. Así
que en cada punto termina como mucho una palabra, y cortar la línea de
forma voraz desde el final, palabra a palabra, o bien consume toda la
línea o bien demuestra que no hay partición. `O(L)` para `L` letras.

Con longitud máxima de línea B, el recorrido inverso usa estado constante y O(B) para la línea. Java básico reserva cuatro millones de caracteres. Acumular respuestas suma O(N).

Detalles a tener en cuenta:

- un voraz hacia delante que toma siempre la palabra más larga falla:
  `outputon` es `out` + `puton`, pero tomar primero `output` deja `on`;
- las líneas son largas y el límite de memoria es de solo 16 MB, así que
  hay que evitar copias de toda la entrada.

Las respuestas se comprobaron con una programación dinámica hacia
delante sobre los prefijos, en todos los diálogos de hasta tres palabras,
en casi diálogos y en líneas aleatorias estropeadas.

## Soluciones optimizadas

El trie tiene a lo sumo 25 nodos para 24 letras. Una máscara de 32 bits representa los prefijos activos. Al principio solo está activa la raíz. Cada letra hace avanzar todos los nodos activos y cada llegada a un terminal activa además la raíz. Conservar el terminal permite seguir una palabra más larga. Por inducción, la raíz está activa exactamente en los cortes válidos. Se precalculan las transiciones de las máscaras alcanzables y se comprueba la raíz al final de cada línea. El tiempo es O(L) y el autómata y el búfer de entrada ocupan espacio constante, más la salida acumulada.

C++, Go y Java mejoran tiempo y memoria respecto al recorrido inverso. En Rust el autómata figura como segunda solución básica. Ahorra memoria pero el recorrido inverso es más rápido.

## Notas por lenguaje

Python invierte una copia de los bytes y usa la repetición posesiva `*+` de una expresión regular. La propiedad de los prefijos evita el retroceso. El vector de caracteres de Java básico ocupa unos 8 MB y evita copias temporales de líneas largas.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1102_strings.cpp](1102_strings.cpp) | G++ 13.2 x64 | strings | O(L) | AC | 0.156 s | 5768 KB | 11279162 |
| [1102_strings.go](1102_strings.go) | Go 1.14 x64 | strings | O(L) | AC | 0.078 s | 11448 KB | 11279163 |
| [1102_strings.java](1102_strings.java) | Java 1.8 | strings | O(L) | AC | 0.250 s | 8372 KB | 11307280 |
| [1102_strings.py](1102_strings.py) | Python 3.12 x64 | strings | O(L) | AC | 0.140 s | 8328 KB | 11279164 |
| [1102_strings.rs](1102_strings.rs) | Rust 1.75 x64 | strings | O(L) | AC | 0.015 s | 7760 KB | 11279166 |
| [1102_strings_parsing.rs](1102_strings_parsing.rs) | Rust 1.75 x64 | strings, parsing | O(L) | AC | 0.031 s | 448 KB | 11341368 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1102_parsing_optimized.cpp](1102_parsing_optimized.cpp) | G++ 13.2 x64 | parsing | O(L) | AC | 0.031 s | 152 KB | 11341359 |
| [1102_parsing_optimized.go](1102_parsing_optimized.go) | Go 1.14 x64 | parsing | O(L) | AC | 0.046 s | 1084 KB | 11341362 |
| [1102_parsing_optimized.java](1102_parsing_optimized.java) | Java 1.8 | parsing | O(L) | AC | 0.109 s | 792 KB | 11341366 |

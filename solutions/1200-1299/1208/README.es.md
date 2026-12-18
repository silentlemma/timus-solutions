# 1208. El mayor número de equipos legendarios sin miembros en común

[Timus 1208](https://acm.timus.ru/problem.aspx?space=1&num=1208) · dificultad 210 · bitmask, dp

Problema original de Leonid Volkov, del Concurso por Equipos de la Universidad Estatal de los Urales, marzo de 2002.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Elija el mayor subconjunto de `1 ≤ K ≤ 18` equipos sin ningún miembro
compartido entre dos equipos elegidos. Cada equipo contiene tres nombres
distintos, de hasta 20 letras latinas minúsculas; un nombre puede aparecer
en varios equipos. Tiempo: 0,5 segundos. Memoria: 64 MB.

## Entrada

La primera línea contiene el entero K (1 ≤ K ≤ 18). Cada una de las K líneas siguientes enumera tres nombres distintos de un equipo. Cada nombre consta de 1 a 20 letras latinas minúsculas.

## Salida

El mayor número de equipos que pueden participar.

## Evaluación

Se comparan los elementos de la respuesta en orden, sin distinguir diferencias en los espacios en blanco.

## Ejemplos

### Ejemplo 1

Entrada:

```
6
ada bob cyan
bob dana ember
dana finn gray
finn ada haze
elm fir oak
pine ash birch
```

Salida:

```
4
```

## Solución

Dos equipos entran en conflicto si sus conjuntos de miembros se
intersecan. Para cada equipo `i` guardamos la máscara `clash[i]`, incluido
él mismo. En el conjunto restante `S`, tomamos el equipo de bit menor `i`.
Toda elección válida lo excluye, o lo incluye y elimina sus conflictos:

`best(S) = max(best(S sin i), 1 + best(S sin clash[i]))`.

Ambos casos cubren todas las posibilidades; el conjunto vacío vale cero.
Las máscaras nuevas son menores porque borran `i`, por lo que las bases
nativas llenan una tabla en orden creciente. Python evalúa la misma
recurrencia de forma perezosa con `lru_cache`, sin visitar necesariamente
todas las máscaras. Con nombres de longitud acotada, tiempo
`O(2^K + K²)` y hasta `O(2^K)` espacio de tabla o memoria caché.
Se conservan sin cambios las cinco bases Accepted. Un nombre común
en columnas distintas también causa conflicto; dos copias del mismo
equipo no pueden seleccionarse juntas.

La segunda solución Python divide los equipos en dos mitades. Tabula el óptimo de cada subconjunto izquierdo y enumera los subconjuntos independientes derechos, borrando los bits izquierdos incompatibles en cada inclusión. En cada hoja consulta el mejor complemento. Cuesta O(K² + 2^(K/2)) en tiempo y O(K + 2^(K/2)) en espacio. En PyPy gastó menos memoria pero más tiempo que la memoización en CPython.

## Soluciones optimizadas

Solo quedan equipos compatibles con los ya elegidos. Al aceptar un equipo se eliminan también sus conflictos. Al descartarlo solo se quita ese equipo. Ambas ramas reducen la máscara. Si ni siquiera aceptar todos los restantes mejora el récord, se poda la rama. Si no quedan conflictos se aceptan todos. Elegir primero el equipo con más conflictos puede mejorar la poda. Contar vecinos cuesta O(K) por nodo. El tiempo máximo es O(K² + K·2^K) y las máscaras y la recursión ocupan O(K) con nombres acotados.

## Notas por lenguaje

C++, Go y Rust comparan nombres entre parejas de equipos. Java combina las máscaras de equipos por nombre exacto. La búsqueda usó menos memoria en los cuatro lenguajes. C++ empató en tiempo y los otros tres mejoraron. Rust se evalúa mediante revisión del algoritmo por falta de resultados ajenos comparables.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1208_bitmask.cpp](1208_bitmask.cpp) | G++ 13.2 x64 | bitmask | O(2^K + K^2) | AC | 0.015 s | 976 KB | 11283611 |
| [1208_bitmask.go](1208_bitmask.go) | Go 1.14 x64 | bitmask | O(2^K + K^2) | AC | 0.062 s | 3204 KB | 11283615 |
| [1208_bitmask.java](1208_bitmask.java) | Java 1.8 | bitmask | O(2^K + K^2) | AC | 0.109 s | 2688 KB | 11283617 |
| [1208_bitmask.py](1208_bitmask.py) | Python 3.12 x64 | bitmask | O(2^K + K^2) | AC | 0.078 s | 456 KB | 11283616 |
| [1208_bitmask.rs](1208_bitmask.rs) | Rust 1.75 x64 | bitmask | O(2^K + K^2) | AC | 0.046 s | 684 KB | 11283620 |
| [1208_bitmask_dp.py](1208_bitmask_dp.py) | PyPy 3.10 x64 | bitmask, dp | O(K^2 + 2^(K/2)) time, O(2^(K/2)+K) memory | AC | 0.125 s | 296 KB | 11309782 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1208_backtracking_bitmask_optimized.cpp](1208_backtracking_bitmask_optimized.cpp) | G++ 13.2 x64 | backtracking, bitmask | O(K 2^K + K^2) | AC | 0.015 s | 176 KB | 11308198 |
| [1208_backtracking_bitmask_optimized.go](1208_backtracking_bitmask_optimized.go) | Go 1.14 x64 | backtracking, bitmask | O(K 2^K + K^2) | AC | 0.031 s | 1104 KB | 11308199 |
| [1208_backtracking_bitmask_optimized.java](1208_backtracking_bitmask_optimized.java) | Java 1.8 | backtracking, bitmask | O(K 2^K + K^2) | AC | 0.093 s | 456 KB | 11326964 |
| [1208_backtracking_bitmask_optimized.rs](1208_backtracking_bitmask_optimized.rs) | Rust 1.75 x64 | backtracking, bitmask | O(K 2^K + K^2) | AC | 0.015 s | 236 KB | 11341770 |

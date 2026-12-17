# 1917. Eliminación segura de grupos por umbral

[Timus 1917](https://acm.timus.ru/problem.aspx?space=1&num=1917) · dificultad 242 · greedy

Problema original de Denis Dublennykh, de la subregión oriental del NEERC 2012.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Cada moneda tiene un umbral positivo. Un hechizo de fuerza s elimina
todas las monedas restantes con umbral≤s y libera energía s por la
cantidad recién eliminada. Cada hechizo debe liberar como máximo p.
Maximizar monedas eliminadas y, después, minimizar hechizos para ese máximo.
Límites: 1 segundo, 64 MB.

## Entrada

n,p con 1≤n≤1000 y 1≤p≤1 000 000 000, seguidos por n umbrales
1≤aᵢ≤1 000 000 en cualquier orden.
n, p y todos los umbrales son enteros.

## Salida

Máxima cantidad eliminable y mínimo número de hechizos. Si no se puede
eliminar ninguna moneda, escribir `0 0`.

## Evaluación

Se comparan los elementos de la respuesta en orden, sin distinguir diferencias en los espacios en blanco.

## Ejemplos

```
7 12
4 1 9 3 4 9 1
```

```
5 2
```

## Solución

Ordenar y agrupar umbrales iguales. Un grupo de c monedas con umbral t
no puede dividirse: un hechizo débil no elimina ninguna, y el primero
con fuerza≥t elimina todas simultáneamente.

Si ct>p, ese grupo no se puede eliminar ni solo. Mayor fuerza o más
monedas empeoran la energía. También bloquea todos los umbrales superiores,
pues cualquier hechizo que los elimine incluiría este grupo. El máximo
es el prefijo anterior al primer grupo así; cada grupo previo puede
eliminarse individualmente, por lo que se alcanza ese límite.

Dividir el prefijo factible de forma voraz. Mantener active monedas
en el lote actual; añadir el siguiente grupo entero si (active+c)t≤p.
Si no cabe, cerrar el lote previo no vacío y comenzar con el nuevo grupo.
Cerrar el lote final si queda alguno. La fuerza mínima de cada lote
es su umbral máximo. Comprobar ct>p antes de iniciar un lote y no contar vacíos.

### Optimalidad del lote más largo

Al añadir grupos no disminuyen ni cantidad ni umbral máximo. El primer
lote voraz es el mayor prefijo factible. Sustituir el primer lote de
cualquier partición óptima por él, borrar de los lotes posteriores las
monedas adicionales eliminadas y descartar lotes vacíos. Ningún lote
restante aumenta su cantidad ni umbral, así que sigue siendo seguro.
El número de hechizos no crece. Repetir el intercambio sobre los grupos
restantes demuestra el mínimo global.

Con ordenación O(n log n), tiempo O(L+n log n) incluyendo lectura, recorrido lineal y O(n) valores. Detalles de almacenamiento y biblioteca Java 8 abajo.

Ejemplo propio: fuerza 3 elimina dos unos y el 3, energía 3·3=9; fuerza 4 elimina dos cuatros,2·4=8. Los dos nueves costarían 18>12 y bloquean continuación. Cinco monedas necesitan dos hechizos: una sola vez costaría 5·4=20>12.

No dividir umbrales iguales ni saltar un grupo inferior inseguro.
La energía permite igualdad; contar todas las monedas destruidas a la vez.
Reiniciar solo tras contabilizar el lote previo no vacío. Un grupo inseguro
posterior no invalida el lote pendiente. Primero maximizar monedas, luego minimizar hechizos.

## Soluciones optimizadas

No cambia el voraz por grupos: los valores iguales son inseparables y no se puede saltar el primer grupo inseguro. Java ordena el arreglo primitivo in situ con heapsort iterativo, evitando clases auxiliares, copias y memoria temporal. La entrada de bytes y salida ASCII acotadas sustituyen objetos de tokens y formato. Los productos de comprobación usan enteros anchos y la memoria auxiliar de ordenación es constante.

## Notas por lenguaje

Rust optimizado ordena un vector u32 en el mismo espacio. Lee con getchar y escribe con putchar. Los productos usan u64. Tiempo O(L+n log n) y espacio O(n).

L es la longitud total de la entrada en bytes. B es la memoria máxima simultánea de lectura y separación, incluido el token actual en Go o la línea actual en Java básico. Rust y Python básicos conservan la entrada completa y usan O(L+n) espacio. La ordenación de primitivos en Java 8 suele costar O(n log n), con cota conservadora O(n²) en el peor caso. La ordenación por montículo garantiza O(n log n). Java mejora tiempo y memoria, mientras Rust ahorra memoria a igual tiempo.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1917_greedy.cpp](1917_greedy.cpp) | G++ 13.2 x64 | greedy | O(L+n log n) time; O(n) space | AC | 0.015 s | 416 KB | 11291446 |
| [1917_greedy.go](1917_greedy.go) | Go 1.14 x64 | greedy | O(L+n log n) time; O(n+B) space | AC | 0.031 s | 1136 KB | 11333974 |
| [1917_greedy.java](1917_greedy.java) | Java 1.8 | greedy | typical O(L+n log n), conservative O(L+n^2) upper; O(n+B) space | AC | 0.125 s | 648 KB | 11291452 |
| [1917_greedy.py](1917_greedy.py) | Python 3.12 x64 | greedy | O(L+n log n) time; O(L+n) space | AC | 0.078 s | 572 KB | 11291451 |
| [1917_greedy.rs](1917_greedy.rs) | Rust 1.75 x64 | greedy | O(L+n log n) time; O(L+n) space | AC | 0.031 s | 240 KB | 11291453 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1917_greedy_optimized.java](1917_greedy_optimized.java) | Java 1.8 | greedy | O(L+n log n) time; O(n) space | AC | 0.109 s | 380 KB | 11309400 |
| [1917_greedy_optimized.rs](1917_greedy_optimized.rs) | Rust 1.75 x64 | greedy | O(L+n log n) time; O(n) space | AC | 0.031 s | 64 KB | 11325551 |

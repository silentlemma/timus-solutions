# 1922. Equipos que impiden cualquier incorporación individual

[Timus 1922](https://acm.timus.ru/problem.aspx?space=1&num=1922) · dificultad 322 · sorting

Problema original de Grigoriy Nazarov, del concurso regional de programación por equipos de los Urales de 2012.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Hay n participantes. La persona i acepta un equipo solo si su tamaño
total es al menos aᵢ, contando a esa misma persona. Un equipo no vacío
es efectivo si todos sus miembros aceptan el tamaño. Es fiable si
añadir cualquier persona externa, una sola, lo vuelve inefectivo.
Un equipo efectivo con todas las personas también es fiable.
Enumerar todos los equipos fiables distintos. El vacío no se cuenta.
Límites: 1 segundo, 64 MB.

## Entrada

Primero n, 1≤n≤1000. Después n líneas con aᵢ, 1≤aᵢ≤1000.
Un umbral puede superar n. Los índices originales son de 1 a n.
n y todos los umbrales son enteros.

## Salida

Imprimir la cantidad k. En cada una de las siguientes k líneas, escribir
el tamaño y los índices originales del equipo. Tanto los equipos como
sus miembros admiten cualquier orden. Si no hay equipos, imprimir `0`
sin descripción adicional.

## Evaluación

Un comprobador propio verifica equipos no vacíos, índices válidos distintos,
efectividad, fallo de cada incorporación individual, ausencia de equipos
repetidos y completitud. Ignora los órdenes y no exige una salida canónica.

## Ejemplos

```
7
6
1
3
6
3
5
9
```

```
3
6 6 5 4 3 2 1
1 2
3 5 2 3
```

## Solución

Sea S un equipo efectivo de tamaño s. Todos sus miembros tienen aᵢ≤s,
por lo que aumentar a s+1 no perjudica a ninguno. Añadir una persona
externa j funciona exactamente si aⱼ≤s+1. La fiabilidad equivale a que
todas las personas externas tengan umbral mayor que s+1.

Por tanto, cada persona con aᵢ≤s debe pertenecer a S. Nadie puede tener
umbral s+1: dentro rompería la efectividad y fuera podría incorporarse.
Existe como máximo un equipo fiable por tamaño: todas las personas
con umbral a lo sumo s, siempre que sean exactamente s y ninguna tenga s+1.

Ordenamos pares (umbral, índice original). Para cada s=1..n comprobamos:

```text
máximo umbral de los primeros s pares ≤ s;
y s=n, o el siguiente umbral > s+1.
```

Si se cumplen, imprimimos esos primeros s índices. La primera condición
garantiza efectividad y la segunda bloquea a todas las personas externas.
Recíprocamente, el argumento anterior fuerza a cualquier equipo fiable
a ser ese prefijo, así que no hay omisiones ni repeticiones. Umbrales
iguales no pueden separarse en una frontera válida; su orden no añade equipos.

Para s=n aún hay que comprobar efectividad: un umbral mayor que n
impide que el conjunto completo sea efectivo.

La definición habla de una incorporación, no de maximalidad entre todos
los superconjuntos efectivos. Con umbrales 1,3,3, tanto el equipo de una
persona como el de tres son fiables. Las dos personas de umbral 3 no
pueden incorporarse por separado al primero, aunque juntas sí podrían.

Sea R la cantidad total de índices impresos. Tiempo O(n log n+R) y
espacio O(n+R) al almacenar equipos y salida. Esta puede ser cuadrática:
2,2,4,4,…,1000,1000 genera 500 equipos y 250 500 índices.
Enumerarlos exige ese trabajo de salida.

El umbral externo debe ser estrictamente mayor que s+1, no solo s.
Los internos pueden igualar s. Excluir el vacío, permitir cero respuestas
y mantener índices desde uno. Los umbrales repetidos son personas distintas,
pero no crean equipos fiables alternativos del mismo tamaño.
No sustituir la incorporación individual por maximalidad global ni omitir R.

## Soluciones optimizadas

Las versiones en C++, Go y Rust guardan el umbral y el índice original en un solo entero. El índice ocupa los diez bits inferiores, así que al ordenar estos enteros se compara primero el umbral. La condición en cada frontera sigue siendo la misma. Se guardan solo los tamaños de los equipos fiables y luego se imprime directamente cada prefijo ordenado. Para R índices, tiempo O(L+n log n+R); espacio total C++ O(n), Go O(n+B), Rust O(L+n), pues Rust aún retiene String completo de entrada. B representa el espacio para los búferes de entrada y salida y los tokens temporales en Go y Python.

Estas diferencias se observan al comparar los registros de las tablas con las versiones básicas. Un solo intervalo del reloj no demuestra una aceleración reproducible.

- **C++** — mismo tiempo, menos memoria.
- **Go** — menos tiempo, menos memoria.
- **Rust** — mismo tiempo, menos memoria.
- **Java** — menos tiempo, menos memoria.
- **Python** — menos tiempo, menos memoria.

## Notas por lenguaje

Java agrupa los índices desde uno según el umbral y omite los umbrales mayores que n. Para el tamaño s debe haber exactamente s participantes admisibles y el grupo con umbral s+1 debe estar vacío. En un único búfer de bytes añade los nuevos índices al equipo anterior y reserva cuatro dígitos para el tamaño. Con L bytes de entrada y R índices impresos, usa O(L+n+R) tiempo y O(n) espacio. Python conserva los tokens incompletos entre bloques de 4096 bytes y ordena todos los pares. Convierte los índices a texto una vez y genera una fila cada vez. Ambos evitan almacenar la lista cuadrática de equipos.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1922_sorting.cpp](1922_sorting.cpp) | G++ 13.2 x64 | sorting | O(L+n log n+R) time; O(n+R) space | AC | 0.015 s | 1452 KB | 11291505 |
| [1922_sorting.go](1922_sorting.go) | Go 1.14 x64 | sorting | O(L+n log n+R) time; O(n+R+B) space | AC | 0.046 s | 5828 KB | 11333267 |
| [1922_sorting.java](1922_sorting.java) | Java 1.8 | sorting | O(L+n log n+R) time; O(n+R) space | AC | 0.109 s | 9504 KB | 11325561 |
| [1922_sorting.py](1922_sorting.py) | Python 3.12 x64 | sorting | O(L+n log n+R) time; O(L+n+R) space | AC | 0.093 s | 7584 KB | 11325598 |
| [1922_sorting.rs](1922_sorting.rs) | Rust 1.75 x64 | sorting | O(L+n log n+R) time; O(L+n+R) space | AC | 0.015 s | 4040 KB | 11291512 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1922_sorting_optimized.cpp](1922_sorting_optimized.cpp) | G++ 13.2 x64 | sorting | O(L+n log n+R) time; O(n) space | AC | 0.015 s | 156 KB | 11344220 |
| [1922_sorting_optimized.go](1922_sorting_optimized.go) | Go 1.14 x64 | sorting | O(L+n log n+R) time; O(n+B) space | AC | 0.015 s | 932 KB | 11344222 |
| [1922_sorting_optimized.rs](1922_sorting_optimized.rs) | Rust 1.75 x64 | sorting | O(L+n log n+R) time; O(L+n) space | AC | 0.015 s | 224 KB | 11344225 |
| [1922_sorting_optimized.java](1922_sorting_optimized.java) | Java 1.8 | sorting | O(L+n+R) time; O(n) space | AC | 0.093 s | 432 KB | 11344215 |
| [1922_sorting_optimized.py](1922_sorting_optimized.py) | Python 3.12 x64 | sorting | O(L+n log n+R) time; O(n+B) space | AC | 0.078 s | 1788 KB | 11328776 |

# 1515. Reforma financiera

[Timus 1515](https://acm.timus.ru/problem.aspx?space=1&num=1515) · dificultad 215 · greedy

Problema original de Ilya Grebnov, Nikita Rybak y Dmitry Kovalioff, de Timus Top Coders: Third Challenge.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Hay un billete de cada uno de N valores (1 ≤ N ≤ 100), dados en orden
creciente, cada uno de 1 a 10⁶. Hay que hallar el menor valor positivo
que no es la suma de algunos de esos billetes; un solo billete cuenta
como suma.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

N y luego los N valores en orden creciente.

## Salida

El menor valor que ningún conjunto de billetes suma.

## Evaluación

Las pruebas comparan texto exacto, ignorando solo blancos finales. Emita como un entero la menor suma positiva imposible; blancos iniciales y tokens adicionales son significativos. Cada fila mantiene su propio Accepted de fuente exacta y medidas emparejadas.

## Ejemplos

### Ejemplo 1

Entrada:

```
6
1 2 5 6 9 20
```

Salida:

```
4
```

## Solución

Se recorren los valores en orden creciente guardando reach, el mayor
número tal que toda suma de 1 a reach se puede pagar. Si el siguiente
valor d es como mucho reach + 1, también se puede pagar toda suma hasta
reach + d: las sumas hasta reach como antes, y las mayores como d más
una suma hasta reach. Si d > reach + 1, entonces reach + 1 no se puede
pagar: los valores tomados suman solo reach, y cualquier otro valor ya
es mayor que reach + 1 por sí solo. La respuesta es reach + 1. La entrada ya está ordenada, por lo que no hace falta volver a ordenarla.
El tiempo es `O(N)` y el algoritmo mantiene `O(1)` de estado adicional.
C++, Go y Java leen los valores en flujo; Python y Rust también guardan
la entrada, usando `O(N)` de memoria.

Detalles a tener en cuenta:

- el orden creciente dado es esencial para la prueba voraz; no hace falta
  ordenar de nuevo (pruebas 05, 06 con N = 100);
- sin un billete de 1 la respuesta es 1 (pruebas 03, 06);
- la respuesta puede superar todos los valores, hasta la suma de todos
  más uno (pruebas 04, 05, gen2);
- el primer hueco termina el recorrido y ningún valor posterior lo
  llena: con 1 y 3 falta la suma 2 (prueba 07).

## Soluciones optimizadas

Las cinco versiones didácticas recorren en tiempo lineal la entrada ya ordenada. Si se pueden formar todas las sumas hasta `reach`, un billete cuyo valor no supera `reach + 1` amplía el intervalo hasta `reach + note`. Un billete mayor deja el primer hueco sin cubrir y termina el recorrido. La versión compacta de Python conserva el mismo invariante y escribe la respuesta directamente. La ejecución aceptada en PyPy usó 244 KB frente a los 352 KB de la versión didáctica, una reducción del 30,7%. El tiempo subió de 0,093 s a 0,125 s.

- `1515_greedy_optimized.py`: 0.125 s / 244 KB; base `1515_greedy.py`: 0.093 s / 352 KB; cambio respecto a la base: tiempo +34.4%, memoria -30.7%.

`1515_greedy_optimized.rs`. Mantiene el mayor prefijo continuo de sumas no negativas representables. Un billete ordenado de valor no mayor que reach+1 lo extiende por su valor; el primero mayor revela el menor hueco, sin guardar ni procesar el resto de la entrada. Tiempo máximo O(N), espacio auxiliar O(1). Rust usa el entorno de C para entrada y salida, evitando cadenas String completas decodificadas y el formato de Rust. La fuente sencilla aceptada se conserva sin cambios.

Frente a `1515_greedy.rs`: tiempo 0.015 s → 0.031 s; memoria 220 KB → 64 KB.

### Nuevas versiones aceptadas

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

`1515_greedy_parsing_optimized.go` mantiene el barrido voraz, pero fastScan llama primero a ioutil.ReadAll y retiene los I bytes de entrada. Salir al primer hueco detiene la conversión, no la lectura inicial ni su asignación. Hay O(1) estado numérico, O(I) entrada retenida y un búfer de salida acotado: O(N) espacio con escritura ordinaria de ancho acotado. Incluso una salida temprana lee O(I). Especializar tipos cambia constantes, no la prueba voraz.

Accepted #11328888 (Go 1.14 x64): **0.015 s / 936 KB**. Comparación archivada: `1515_greedy.go` (Go 1.14 x64) — 0.031 s / 1072 KB (#11307979).

## Notas por lenguaje

Rigen los [criterios comunes](../../RATING_CRITERIA.md): diez primeros o 15% superior para las cinco familias; con menos de 1024 KB solo tiempo. Si hay 1–10 rivales elegibles en el compilador exacto, se sustituyen puestos por la primera/segunda/tercera referencia robusta y 15% de tolerancia, con al menos un tick mostrado en tiempo. Se excluyen rivales menores de 0.015 s antes de seleccionar la muestra; el tiempo propio menor de 0.015 s se eleva a 0.015 s. Los empates comparten puesto. Ni mejorar 30% ni un objetivo independiente de primer puesto admiten una versión ahora.

La comparación Rust guardada recurre a un rival Rust 1.25 al no haber otro autor en Rust 1.75. El sencillo ocupa 1/2 por tiempo y el optimizado 2/2; ambos usan menos de 1024 KB y cumplen el criterio de puestos tras recurrir a versiones antiguas. No es una excepción por mejora. Las muestras elegidas de Python y Go también cumplen sus reglas actuales; los porcentajes anteriores son comparaciones históricas.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1515_greedy.cpp](1515_greedy.cpp) | G++ 13.2 x64 | greedy | O(N) | AC | 0.015 s | 112 KB | 11307976 |
| [1515_greedy.go](1515_greedy.go) | Go 1.14 x64 | greedy | O(N) | AC | 0.031 s | 1072 KB | 11307979 |
| [1515_greedy.java](1515_greedy.java) | Java 1.8 | greedy | O(N) | AC | 0.078 s | 420 KB | 11307981 |
| [1515_greedy.py](1515_greedy.py) | Python 3.12 x64 | greedy | O(N) | AC | 0.093 s | 352 KB | 11307983 |
| [1515_greedy.rs](1515_greedy.rs) | Rust 1.75 x64 | greedy | O(N) | AC | 0.015 s | 220 KB | 11307984 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1515_greedy_optimized.py](1515_greedy_optimized.py) | PyPy 3.10 x64 | greedy | O(N) time; O(N) input tokens | AC | 0.125 s | 244 KB | 11309746 |
| [1515_greedy_optimized.rs](1515_greedy_optimized.rs) | Rust 1.75 x64 | greedy | O(N) | AC | 0.031 s | 64 KB | 11325100 |
| [1515_greedy_parsing_optimized.go](1515_greedy_parsing_optimized.go) | Go 1.14 x64 | greedy, parsing | O(N) | AC | 0.015 s | 936 KB | 11328888 |

# 1579. Transporte de abrigos

[Timus 1579](https://acm.timus.ru/problem.aspx?space=1&num=1579) · dificultad 499 · greedy

Problema original de Alexander Kokovin, del USU Junior Contest (XIV Campeonato Abierto por Equipos de Programación para Escolares de la Región de Sverdlovsk), octubre de 2007.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

N ≤ 10⁵ abrigos con tallas dadas en orden no decreciente se sacan de una
tienda poniéndolos uno encima de otro. Un abrigo cabe sobre otro solo si
su talla es mayor en más de R. Hay que repartir los abrigos en el menor
número de viajes e imprimir cada viaje como su número de abrigos y sus
números en orden creciente.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

La primera línea contiene enteros N y R: 1 ≤ N ≤ 10⁵, 0 ≤ R ≤ 10⁹. La siguiente contiene N tallas enteras no negativas, como máximo 10⁹, en orden no decreciente. Los abrigos se numeran 1…N según la entrada.

## Salida

El número K de viajes y luego K líneas con los abrigos de cada viaje.
Se acepta cualquier respuesta óptima.

## Evaluación

Emita K y K líneas de viajes: cantidad positiva y ese número de índices crecientes desde 1, separados por un espacio. Se admite cualquier partición óptima. El checker semántico separa por blancos, compara K con el óptimo del caso/referencia y verifica rango 1…N, cada índice exactamente una vez, cantidades, orden creciente y diferencia consecutiva de tallas estrictamente mayor que R. Rechaza tokens ausentes/sobrantes y enteros inválidos. No impone saltos de línea ni espacios únicos, por lo que debe emitirse el formato requerido.

## Ejemplos

### Ejemplo 1

Entrada:

```
7 2
0 1 2 3 4 7 10
```

Salida:

```
3
3 1 4 7
2 2 5
2 3 6
```

## Solución

Los abrigos cuyas tallas difieren como máximo en R entre sí nunca pueden
compartir viaje, así que el mayor número de tallas en una ventana
[x, x + R] es una cota inferior K; dos punteros sobre las tallas
ordenadas la hallan en una pasada.

K viajes también bastan: se reparten los abrigos en rueda, el abrigo i
al viaje i mod K. En un viaje, tras el abrigo i va el abrigo i + K, y los
K + 1 abrigos de i a i + K no caben en una misma ventana, así que la
talla del abrigo i + K supera en más de R a la del abrigo i. `O(N)`. La búsqueda independiente de cobertura exacta con subconjuntos válidos coincidió con el Python sencillo real en 3955 casos pequeños; los Go y C++ optimizados intactos pasaron además 68 entradas independientes cada uno, incluidos tamaños máximos.

Detalles a tener en cuenta:

- la talla debe crecer en más de R, así que tallas que difieren
  exactamente en R no pueden compartir viaje (prueba 04);
- con R = 0, las tallas iguales necesitan viajes distintos (pruebas 03,
  gen 2);
- hay varias respuestas válidas, así que un verificador comprueba los
  viajes.

## Soluciones optimizadas

C++, Go y Rust usan la misma ventana de dos punteros y el reparto cíclico. Los tamaños y sus diferencias no negativas son a lo sumo 10⁹, así que el arreglo ocupa 4 N bytes. En el viaje t, numerado desde cero, los números de las prendas empiezan en t+1 y crecen de K en K mientras no superen N. Hay ⌊(N−1−t)/K⌋+1 prendas, así que se puede imprimir la cantidad antes de enumerarlas. La entrada se lee en bloques de 4096 bytes y la salida usa un búfer de 8192 bytes. La búsqueda de la ventana y la enumeración cuestan O(N) tiempo y el arreglo ocupa O(N) espacio. Java y Python reutilizan las versiones base admitidas.

Java y Python reutilizan sus Accepted sencillos sin cambios. Java cumple el objetivo común en ambas métricas; Python usa referencia del mismo compilador en muestra pequeña, sin afirmar puesto no probado. C++ y Rust usan optimizados intactos. Go carece de rival numérico elegible tras fallback de lenguaje: su Accepted optimizado exacto se revalida cualitativamente contra C++, conservando la marca numérica desconocida.

## Notas por lenguaje

Rigen los [criterios comunes](../../RATING_CRITERIA.md): diez primeros o 15% superior para las cinco familias; con menos de 1024 KB solo tiempo. Si hay 1–10 rivales elegibles en el compilador exacto, se sustituyen puestos por la primera/segunda/tercera referencia robusta y 15% de tolerancia, con al menos un tick mostrado en tiempo. Se excluyen rivales menores de 0.015 s antes de seleccionar la muestra; el tiempo propio menor de 0.015 s se eleva a 0.015 s. Los empates comparten puesto. Ni mejorar 30% ni un objetivo independiente de primer puesto admiten una versión ahora.

Todos usan la cota de ventana máxima y reparto cíclico. C++/Go/Rust optimizados guardan tallas de 32 bits (4 N bytes) y búferes fijos; orden y no negatividad permiten restas seguras hasta 10⁹. Emiten N índices y K≤N cantidades sin almacenar todos los viajes. Se conservan docentes. Falta de comparación Go significa desconocido, no incumplimiento medido; la aprobación cualitativa no crea puesto numérico.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1579_greedy.cpp](1579_greedy.cpp) | G++ 13.2 x64 | greedy | O(N) | AC | 0.109 s | 984 KB | 11287884 |
| [1579_greedy.go](1579_greedy.go) | Go 1.14 x64 | greedy | O(N) | AC | 0.093 s | 4040 KB | 11287886 |
| [1579_greedy.java](1579_greedy.java) | Java 1.8 | greedy | O(N) | AC | 0.140 s | 9960 KB | 11287889 |
| [1579_greedy.py](1579_greedy.py) | Python 3.12 x64 | greedy | O(N) | AC | 0.203 s | 19332 KB | 11287887 |
| [1579_greedy.rs](1579_greedy.rs) | Rust 1.75 x64 | greedy | O(N) | AC | 0.046 s | 7672 KB | 11287890 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1579_greedy_optimized.cpp](1579_greedy_optimized.cpp) | G++ 13.2 x64 | greedy | O(N) | AC | 0.015 s | 512 KB | 11315408 |
| [1579_greedy_optimized.go](1579_greedy_optimized.go) \* | Go 1.14 x64 | greedy | O(N) | AC | 0.015 s | 1232 KB | 11315410 |
| [1579_greedy_optimized.rs](1579_greedy_optimized.rs) | Rust 1.75 x64 | greedy | O(N) | AC | 0.015 s | 600 KB | 11315417 |

\* Accepted; no hay comparación Go numérica elegible. La fuente exacta intacta tiene aprobación cualitativa contra C++; conserva la marca numérica pendiente.

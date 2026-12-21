# 1742. Formación de equipos

[Timus 1742](https://acm.timus.ru/problem.aspx?space=1&num=1742) · dificultad 312 · graphs

Problema original de Artyom Ripatti, del concurso de la USATU de Ufá en el campus de entrenamiento de verano de Petrozavodsk, agosto de 2009.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Cada uno de n programadores nombra al colega que considera el más
fuerte, quizá a sí mismo. Los grupos se forman de uno en uno: se elige
cualquier programador sin grupo y se va añadiendo al colega nombrado por
el último añadido mientras ese colega esté libre. Hallar el menor y el
mayor número de grupos que puede salir.

Límite de tiempo: 1.0 segundo. Memoria: 64 MB.

## Entrada

La primera línea contiene n (1 ≤ n ≤ 10⁵). La línea i de las n siguientes da el índice entre 1 y n indicado por el programador i.

## Salida

El menor y el mayor número de grupos.

## Evaluación

Se comparan exactamente dos tokens enteros: mínimo y después máximo. Se ignoran espacios, pero deben coincidir la escritura numérica y el número de tokens. No hay tolerancia ni testigo.

## Ejemplos

### Ejemplo 1

Entrada:

```
6
3
3
3
5
4
6
```

Salida:

```
4 5
```

## Solución

Los nombres forman un grafo donde de cada programador sale una flecha:
árboles que desembocan en ciclos. Un grupo es un recorrido por las
flechas.

- Menor: un programador al que nadie nombra solo puede estar en un
  grupo que empiece por él, y lo mismo un ciclo al que nadie de fuera
  apunta; empezando por ellos, cada recorrido sigue hasta topar con un
  grupo, así que cada uno da exactamente un grupo y no hace falta nada
  más.
- Mayor: un recorrido que entra en un ciclo lo da entero, así que cada
  ciclo es a lo sumo un grupo. Tomando primero los ciclos y luego a los
  demás desde los ciclos hacia fuera, cada otro programador puede formar
  un grupo solo.

Así las respuestas son (programadores a los que nadie nombra) + (ciclos
a los que nadie apunta) y (programadores fuera de los ciclos) +
(ciclos). Seguir las flechas desde cada programador nuevo marcando el
recorrido encuentra cada ciclo una vez. `O(n)`.

En nuestro ejemplo, 1 y 2 apuntan al bucle de 3; 4 y 5 forman un ciclo aparte y 6 se nombra a sí mismo. Dos vértices de grado entrante cero y dos ciclos aislados dan mínimo 4; dos vértices fuera de ciclos y tres ciclos dan máximo 5.

Trampas:

- un programador que se nombra a sí mismo es un ciclo de uno;
- un ciclo con un árbol colgando no necesita grupo propio para el
  mínimo;
- los recorridos deben hacerse con un bucle y no con recursión, porque
  una cadena puede medir 10⁵.

Las pruebas fijas y generadas actuales se contrastan con un oráculo independiente de eliminación por grado entrante cero; en grafos pequeños se enumeran todas las elecciones legales de inicios de grupos. Todos los fuentes conservados pasan la batería completa.

## Soluciones optimizadas

Solo importan los grados de entrada cero, uno y al menos dos. El cero fuerza el inicio de un grupo. Un ciclo carece de entradas externas si y solo si todos sus vértices tienen grado de entrada uno. Volver a un vértice activo descubre un ciclo nuevo. Se siguen otra vez las mismas flechas para marcar el recorrido como terminado sin almacenar la ruta. Cada vértice se activa y termina una vez, y cada ciclo se cuenta una vez. Muchos recorridos pueden acabar en el mismo vértice, pero cada recorrido añade solo un número constante de comprobaciones finales. En total se tarda O(n).

Estas diferencias se observan al comparar los registros de las tablas con las versiones básicas. Un solo intervalo del reloj no demuestra una aceleración reproducible.

- **C++** — menos tiempo, menos memoria.
- **Go** — menos tiempo, menos memoria.
- **Rust** — mismo tiempo, menos memoria.

## Notas por lenguaje

Todas las versiones básicas guardan el camino actual y los grados de entrada completos. Las optimizadas de C++, Go y Rust vuelven a seguir los sucesores sin guardar el camino. Usan un byte para el estado y otro para el grado de entrada limitado a dos. Go básico usa `fmt.Fscan` y sucesores de tipo `int`. Go optimizado emplea un lector de palabras con búfer y sucesores de 32 bits. Java y Python conservan el método básico. Todas las versiones usan O(n) de tiempo y espacio.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1742_graphs.cpp](1742_graphs.cpp) | G++ 13.2 x64 | graphs | O(n) | AC | 0.093 s | 2324 KB | 11327489 |
| [1742_graphs.go](1742_graphs.go) | Go 1.14 x64 | graphs | O(n) | AC | 0.078 s | 8728 KB | 11289503 |
| [1742_graphs.java](1742_graphs.java) | Java 1.8 | graphs | O(n) | AC | 0.140 s | 2020 KB | 11289505 |
| [1742_graphs.py](1742_graphs.py) | Python 3.12 x64 | graphs | O(n) | AC | 0.156 s | 13532 KB | 11327491 |
| [1742_graphs.rs](1742_graphs.rs) | Rust 1.75 x64 | graphs | O(n) | AC | 0.031 s | 5168 KB | 11327493 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1742_graphs_optimized.cpp](1742_graphs_optimized.cpp) | G++ 13.2 x64 | graphs | O(n) | AC | 0.015 s | 532 KB | 11344004 |
| [1742_graphs_optimized.go](1742_graphs_optimized.go) | Go 1.14 x64 | graphs | O(n) | AC | 0.031 s | 2088 KB | 11344005 |
| [1742_graphs_optimized.rs](1742_graphs_optimized.rs) | Rust 1.75 x64 | graphs | O(n) | AC | 0.031 s | 2088 KB | 11310368 |

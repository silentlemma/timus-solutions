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

n (1 ≤ n ≤ 10⁵) y luego el número nombrado por cada programador.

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

Revisiones Accepted solo de formato: `1742_graphs.cpp` #11327489, `1742_graphs.py` #11327491, `1742_graphs.rs` #11327493. Cada fila usa esa revisión exacta y su propio par tiempo/memoria; no se atribuye una mejora de rendimiento al formato.

`1742_graphs_optimized.cpp`. Conserva el recorrido lineal del grafo funcional y grados de entrada saturados a 0/1/2. Estados de un byte distinguen vértices nuevos, en camino y terminados; vuelve a seguir flechas para cerrar el camino sin arreglo aparte. C++ lee enteros con búfer fread fijo de 4096 bytes, en lugar de entrada numérica formateada. Tiempo O(n), espacio del grafo O(n), sin nuevo algoritmo ni archivo duplicado.

Accepted exacto G++ 13.2 x64 #11326976: 0.015 s / 532 KB. Comparación guardada del 2026-11-20: tiempo 1/53, memoria 1/53; ambas metas de diez primeros cumplidas, sin asterisco. Bajo 1024 KB la admisión estricta usa solo tiempo. Ejecución optimizada anterior #11310429: 0.062 s / 576 KB. Son pares independientes; la memoria registrada nueva es menor. El C++ didáctico conservado tiene su propio Accepted actual #11327489: 0.093 s / 2324 KB, sin cambiar su algoritmo.

Las versiones compactas limitan a dos el contador de aristas entrantes. Cero identifica un inicio y un ciclo está aislado si todos sus vértices tienen contador uno. Un byte por vértice indica si está sin visitar, en el recorrido actual o terminado. Tras contar el ciclo encontrado, se siguen otra vez las mismas flechas para marcar el recorrido como terminado. Cada vértice se visita un número constante de veces y no se necesita un vector separado con el recorrido.

Rust optimizado / base didáctica conservada: Accepted #11310368 0.031 s / 2088 KB; Accepted #11327493 0.031 s / 5168 KB.

Todas las bases necesitan O(n) espacio auxiliar para sucesores, grados de entrada, estados y camino actual. path.index y la porción del ciclo en Python recorren caminos/ciclos terminados disjuntos: O(n) total, no O(n²). Python de lectura completa y Rust sencillo también conservan I bytes físicos y valores analizados: máximo O(I+n). C++/Go/Rust compactos eliminan el camino: sucesores de 32 bits y dos arrays de un byte ocupan unos 6(n+1) bytes de datos, aparte de búferes y gastos del asignador/runtime. IDs hasta 100000 caben en uint32; saturar el grado a dos conserva cero, uno y varios. Un ciclo aislado tiene grado uno en cada vértice, pues el predecesor del ciclo ya aporta una arista. Rust compacto libera la cadena antes del recorrido, aunque el análisis cuenta en el máximo. No hay recursión.

## Notas por lenguaje

Go sencillo usa fmt.Fscan, arrays int nativos y un camino. El compacto usa bufio.Scanner/ScanWords, búfer y máximo explícitos de 4096 bytes, strconv.Atoi, sucesores uint32, grados/estados de bytes y segundo recorrido sin guardar el camino. Los tokens decimales legales tienen hasta seis dígitos. strconv.AppendInt monta ambas respuestas en un array fijo de 24 bytes y escribe una vez; con respuestas hasta 100000 bastan 14 bytes incluido separador/salto. Cambian análisis y almacenamiento, no fórmula ni tiempo O(n). Java sencillo usa DataInputStream sobre BufferedInputStream y arrays int; Python split completo y listas; C++ scanf en la base y fread en el compacto.

Se aplican los [criterios comunes](../../RATING_CRITERIA.md): top 10 O top 15%, solo tiempo bajo 1024 KB, y referencia escasa en lugar de puestos con 1–10 rivales del compilador exacto. Se excluyen tiempos ajenos inferiores a 0.015 s y se toma el mayor límite relativo o de un tick. En caché C++ tiene 52 rivales: base falla tiempo 35/53 y memoria 17/53; compacto de 532 KB pasa tiempo 1/53. Java tiene 26: base pasa tiempo 7/27 y memoria 2/27. Python tiene 12 rivales actuales de la familia, incluidos 11 CPython exactos: base pasa tiempo 3/13 y memoria 4/13. Estas bases Java/Python cubren sus lenguajes sin copias ni asteriscos. Go y Rust no tienen rivales actuales, pero al ampliar a la familia cada uno tiene un rival antiguo; todas sus versiones pasan métricas aplicables con 1/2. Son comparaciones numéricas, no aprobaciones cualitativas sin rivales. Los ocho fuentes y sus propios pares Accepted/tiempo/memoria se conservan.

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
| [1742_graphs_optimized.cpp](1742_graphs_optimized.cpp) | G++ 13.2 x64 | graphs | O(n) | AC | 0.015 s | 532 KB | 11326976 |
| [1742_graphs_optimized.go](1742_graphs_optimized.go) | Go 1.14 x64 | graphs | O(n) | AC | 0.046 s | 2084 KB | 11310371 |
| [1742_graphs_optimized.rs](1742_graphs_optimized.rs) | Rust 1.75 x64 | graphs | O(n) | AC | 0.031 s | 2088 KB | 11310368 |

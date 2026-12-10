# 1521. Eliminación circular por orden estadístico

[Timus 1521](https://acm.timus.ru/problem.aspx?space=1&num=1521) · dificultad 121 · fenwick

Problema original de Ilya Grebnov, Nikita Rybak y Dmitry Kovalioff, de Timus Top Coders: Third Challenge.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

N soldados (1 ≤ N ≤ 100000), numerados de 1 a N, marchan en círculo. En
cada ronda sale un soldado: primero el soldado K (1 ≤ K ≤ N), y luego
cada vez el que está K puestos por delante del último en salir,
contando solo los que siguen marchando. Hay que escribir los soldados
en el orden en que salen.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

La única línea contiene los enteros N y K.

## Salida

Los números de los soldados en el orden en que salen.

## Evaluación

Las pruebas comparan toda la salida quitando solo blancos finales. Emita N etiquetas en el único orden de eliminación, en una línea separadas por un espacio. Los blancos iniciales, cambios de espaciado interno y tokens adicionales son significativos.

## Ejemplos

### Ejemplo 1

Entrada:

```
8 5
```

Salida:

```
5 2 8 7 1 4 6 3
```

## Solución

Se numeran los soldados que siguen marchando 0, 1, … en el orden del
círculo. Si el último en salir tenía el rango r entre ellos, el
siguiente tiene el rango (r + K − 1) mod (soldados restantes), porque
el puesto del que sale lo ocupa el soldado de detrás. Un árbol de
Fenwick guarda 1 por cada soldado que sigue marchando; descender por
potencias de dos encuentra el soldado de un rango dado en `O(log N)`,
y quitar un soldado es una actualización puntual. `O(N log N)` en
total.

Detalles a tener en cuenta:

- borrar de una lista simple cuesta `O(N)` por ronda, `O(N²)` en total,
  demasiado lento para 100000 soldados (gen1);
- con K = 1 los soldados salen en orden (prueba 03, gen5);
- con K = N empieza el último soldado (prueba 04, gen4).

Todos mantienen O(N) contadores Fenwick, sin eliminación cuadrática de listas. Sea L la salida decimal completa, O(N log N) caracteres, e I la entrada. C++, Java y Rust sencillos retienen un constructor de L caracteres; Python sencillo guarda N índices retirados y crea la salida final L. Usan O(N + L) almacenamiento más O(I) entrada donde se retenga. Go sencillo ya usa bufio.Writer acotado, sin guardar todo el orden. Los nativos alternativos emiten con búferes fijos (C++ también reserva el árbol máximo); Python alternativo retiene hasta B = 1024 cadenas, O(B log N) caracteres, junto al árbol O(N). Rust y Python retienen O(I) entrada; los otros búferes son acotados. El S indefinido de la tabla Python se sustituye por B.

## Soluciones optimizadas

versión optimizada en Python usa una lista Python, igual que el docente actual. Frente a esa base inicializa i & -i directamente, fusiona selección y retirada en un descenso binario y vacía lotes de hasta B = 1024 resultados en vez de guardar todo el orden. El docente actual también usa una lista, no un arreglo compacto sustituido. Tiempo O(N log N), árbol O(N) entradas y O(B log N) caracteres de salida. Se conserva la versión sencilla de dos recorridos.

La fila Python optimizada actual usa PyPy y cumple los criterios compartidos de tiempo y memoria. Las observaciones anteriores de CPython pertenecen a otro intérprete y a otra medición emparejada; no aíslan una mejora algorítmica. Cada tiempo y memoria corresponden siempre al mismo envío indicado.

- versión optimizada en Python: 0.218 s / 6620 KB; base didáctica conservada versión básica en Python (Python 3.12 x64): 0.64 s / 12028 KB.

La solución alternativa en C++ llena el árbol directamente, cada nodo con
la longitud de su intervalo, ya que al principio marchan todos los
soldados, y retira al soldado durante la propia búsqueda: los nodos
donde el descenso no avanza son justo aquellos cuyo intervalo contiene
al soldado encontrado, así que los decrementa por el camino en lugar de
hacer una segunda pasada. Guarda el árbol en un arreglo estático e
imprime cada número enseguida con `printf` en lugar de reunir la salida
en una cadena: {versión alternativa en C++}.

La solución optimizada en Go llena el árbol directamente, cada nodo con
la longitud de su intervalo, ya que al principio marchan todos los
soldados, y retira al soldado durante la propia búsqueda: los nodos
donde el descenso no avanza son justo aquellos cuyo intervalo contiene
al soldado encontrado, así que los decrementa por el camino en lugar de
hacer una segunda pasada. Los contadores son `int32`, que basta porque
no pasan de N ≤ 100000; N y K se leen byte a byte en lugar de con
`fmt.Scan`, y los números se formatean con `strconv.AppendInt` en un
único búfer reutilizado: {versión optimizada en Go}.

La solución optimizada en Java llena el árbol directamente, cada nodo
con la longitud de su intervalo, ya que al principio marchan todos los
soldados, y retira al soldado durante la propia búsqueda: los nodos
donde el descenso no avanza son justo aquellos cuyo intervalo contiene
al soldado encontrado, así que los decrementa por el camino en lugar de
hacer una segunda pasada. Lee N y K cifra a cifra desde `System.in` en
lugar de usar `BufferedReader` y `StringTokenizer`, y escribe los
dígitos con un `BufferedOutputStream` de 4 KB en lugar de reunir la
salida en un `StringBuilder`: {versión optimizada en Java}.

La solución optimizada en Rust llena el árbol directamente, cada nodo
con la longitud de su intervalo, ya que al principio marchan todos los
soldados, y retira al soldado durante la propia búsqueda: los nodos
donde el descenso no avanza son justo aquellos cuyo intervalo contiene
al soldado encontrado, así que los decrementa por el camino en lugar de
hacer una segunda pasada. Los contadores son `u32` en lugar de `usize`;
`u32` basta porque no pasan de N ≤ 100000, y los números pasan por un
`BufWriter` en lugar de reunirse en un `String`:
{versión optimizada en Rust}.

### Mejora medida

Son comparaciones históricas de mediciones emparejadas, no otra regla de admisión. Se conservan las bases. Una reducción negativa indica mayor coste; un solo tick no demuestra aceleración computacional. La admisión actual sigue los criterios comunes siguientes.

- versión alternativa en C++: reducción de tiempo -48.39%; reducción
  de memoria +75.84%; base: versión básica en C++.

- versión optimizada en Go: reducción de tiempo +25.81%; reducción de
  memoria +46.34%; base: versión básica en Go.

- versión optimizada en Java: reducción de tiempo +26.90%; reducción
  de memoria +82.85%; base: versión básica en Java.

- versión optimizada en Rust: reducción de tiempo +0.00%; reducción de
  memoria +74.68%; base: versión básica en Rust.

## Notas por lenguaje

La recurrencia de rango es común; todos los optimizados fusionan retirada y selección. Go usa int32 en vez de int nativo, Rust u32 en vez de usize; Java usa int en ambos y emite por BufferedOutputStream de 4 KB. Ambos Python usan listas: distinguen al optimizado actual los lotes y descenso fusionado, no sustituir el tipo del árbol docente.

Rigen los [criterios comunes](../../RATING_CRITERIA.md): diez primeros o 15% superior para las cinco familias; con menos de 1024 KB solo tiempo. Si hay 1–10 rivales elegibles en el compilador exacto, se sustituyen puestos por la primera/segunda/tercera referencia robusta y 15% de tolerancia, con al menos un tick mostrado en tiempo. Se excluyen rivales menores de 0.015 s antes de seleccionar la muestra; el tiempo propio menor de 0.015 s se eleva a 0.015 s. Los empates comparten puesto. Ni mejorar 30% ni un objetivo independiente de primer puesto admiten una versión ahora.

Las tablas siguen la [política de implementaciones](../../IMPLEMENTATION_POLICY.md). La básica conserva soluciones legibles y algoritmos diferentes útiles; una base que cumple ya cubre su lenguaje. Las filas optimizadas se eligen primero por tiempo registrado y luego por menor memoria a igual tiempo. Los nombres históricos no determinan el papel en la tabla.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1521_fenwick.cpp](1521_fenwick.cpp) | G++ 13.2 x64 | fenwick | O(N log N) | AC | 0.031 s | 2136 KB | 11287371 |
| [1521_fenwick.go](1521_fenwick.go) | Go 1.14 x64 | fenwick | O(N log N) | AC | 0.062 s | 2460 KB | 11287372 |
| [1521_fenwick.java](1521_fenwick.java) | Java 1.8 | fenwick | O(N log N) | AC | 0.171 s | 5016 KB | 11287374 |
| [1521_fenwick.py](1521_fenwick.py) | Python 3.12 x64 | fenwick | O(N log N) | AC | 0.640 s | 12028 KB | 11287373 |
| [1521_fenwick.rs](1521_fenwick.rs) | Rust 1.75 x64 | fenwick | O(N log N) | AC | 0.031 s | 2512 KB | 11287375 |
| [1521_fenwick_optimized.cpp](1521_fenwick_optimized.cpp) | G++ 13.2 x64 | fenwick | O(N log N) | AC | 0.046 s | 516 KB | 11304369 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1521_fenwick_optimized.go](1521_fenwick_optimized.go) | Go 1.14 x64 | fenwick | O(N log N) | AC | 0.046 s | 1320 KB | 11304370 |
| [1521_fenwick_optimized.java](1521_fenwick_optimized.java) | Java 1.8 | fenwick | O(N log N) | AC | 0.125 s | 860 KB | 11304371 |
| [1521_fenwick_optimized.py](1521_fenwick_optimized.py) | PyPy 3.10 x64 | fenwick | O(N log N) time; O(N) counts + O(B log N) output; B=1024 | AC | 0.218 s | 6620 KB | 11326706 |
| [1521_fenwick_optimized.rs](1521_fenwick_optimized.rs) | Rust 1.75 x64 | fenwick | O(N log N) | AC | 0.031 s | 636 KB | 11304373 |

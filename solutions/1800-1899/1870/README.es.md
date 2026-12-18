# 1870. Zinium 2

[Timus 1870](https://acm.timus.ru/problem.aspx?space=1&num=1870) · dificultad 714 · constructive

Problema original de Igor Chevdar (preparado por Eugene Kurpilyanskiy), del Campeonato Abierto de la Universidad Federal de los Urales, 2011.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Colocar n reinas en un tablero toroidal n × n (la fila de arriba está
pegada a la de abajo y la columna izquierda a la derecha, así que las
diagonales dan la vuelta) de modo que ninguna ataque a otra, o decir
que es imposible.

Límite de tiempo: 1.0 segundo. Límite de memoria: 64 MB.

## Entrada

Un entero n (4≤n≤100000).

## Salida

"Yes" y, para x = 1, …, n, la fila de la reina de la columna x; o "No".
Se acepta cualquier colocación válida.

## Evaluación

El manifest usa checker.py, no comparación literal. La respuesta guardada o generada aporta existencia: No se acepta exactamente si la referencia dice No. Yes exige n enteros de filas, permutación 1..n, y todos los residuos(x+y) mod n y(x-y) mod n distintos. Acepta colocaciones diferentes, espacios variables y banderas sensibles a mayúsculas. Columnas desde 0 y filas desde 1 solo desplazan residuos diagonales, sin cambiar unicidad. Matemática y búsqueda pequeña independientes comprueban aparte los indicadores esperados, sin depender circularmente de la referencia.

## Ejemplos

### Ejemplo 1

Entrada:

```
7
```

Salida:

```
Yes
2 4 6 1 3 5 7
```

### Ejemplo 2

Entrada:

```
12
```

Salida:

```
No
```

## Solución

Se numeran filas y columnas desde 0. En el toro dos reinas se atacan
cuando comparten x, y, x + y mod n o x − y mod n, así que cada una de
estas cantidades debe tomar cada valor una vez.

Si n es coprimo con 6, la reina de la columna i va a la fila 2i mod n.
Las filas 2i, las sumas 3i y las diferencias −i son todas distintas
porque 2 y 3 son invertibles módulo n.

Si no, no hay colocación. Si n es par, se suma x + y sobre todas las
reinas. Como las sumas toman cada resto una vez, el total es
n(n − 1)/2 ≡ n/2 (mod n). Pero también es Σx + Σy = n(n − 1) ≡ 0, una
contradicción. Si 3 divide a n (y n es impar), se suman los cuadrados.
Como (x + y)² + (x − y)² = 2x² + 2y², la suma S de los cuadrados de
todos los restos cumple S + S ≡ 2S + 2S, es decir 2S ≡ 0 (mod n). Con
S = (n − 1)n(2n − 1)/6 esto exige que 3 divida a (n − 1)(2n − 1), pero
ambos factores dan 2 módulo 3. `O(n)`.

En el ejemplo propio n=7, filas 2,4,6,1,3,5,7 usan desplazamiento cíclico. Los programas pueden dar 1,3,5,7,2,4,6, también válido. n=12 del segundo ejemplo es imposible.

Trampas:

- la respuesta depende de n módulo 6, no de que n sea primo: 35 tiene
  colocación, 9 y 8 no;
- el paso 2 es el menor que funciona; el paso 1 pone todas las reinas
  en una diagonal;
- la salida tiene hasta 10⁵ números. Un búfer permite escribirlos
  por bloques.

Las colocaciones pasan un comprobador para cada n de 4 a 400 y para los
n más grandes, y las respuestas "No" coinciden con una implementación
aceptada independiente.

**Envíos de las versiones sencillas en Timus**

G++ 13.2 x64 №11321969 · Java 1.8 №11321970 · Go 1.14 x64 №11322301 · Python 3.12 x64 №11322302 · Rust 1.75 x64 №11322303.

Para n factible, L es longitud de salida e I bytes de entrada. Cada versión convierte O(n) números; contando caracteres tarda O(I+L). Hasta seis cifras por valor bajo la cota, L=O(n), luego O(I+n). Los imposibles terminan tras O(I) lectura y aritmética constante. C++/Java sencillos acumulan salida completa, O(L) y O(I+L) de espacio máximo. Python materializa cadenas para join, O(n+L+I); Rust retiene Vec<String>, salida unida/formateada y String de entrada, O(n+L+I). Go sencillo ya transmite con bufio fijo, O(1) bajo token acotado. No se guarda tablero n×n.

## Soluciones optimizadas

Para n impar factible, filas numeradas desde uno de y=2i mod n son1,3,...,n,2,4,...,n-1. Todos compactos enumeran sin arreglo de colocación. C++ usa to_chars en 8192 bytes, reservando ROW_SPACE=8 antes del número para seis cifras, separador y salto final. Go usa bufio y seis bytes reutilizados de AppendInt. Java BufferedOutputStream y seis cifras reutilizadas; Rust BufWriter y seis bytes locales. Los búferes de salida no dependen de n.

Python compacto une como máximo BATCH_SIZE=1024 números por lote y lo descarta. Espacio de salida O(BATCH_SIZE·D), D≤6, constante para esas constantes, no join completo. Java/Rust/Python leen toda la única línea, máximo O(I+1) si cuenta entrada arbitraria; C++/Go O(1) con token acotado. Entrada canónica I≤7, todos compactos tienen espacio auxiliar constante. Tiempo factible O(I+L), aquí O(I+n), impuesto por la propia salida.

Pares históricos: C++0.015 s/1504 KB → 0.015 s/112 KB; Go0.031 s/1632 KB → 0.031 s/924 KB; Java0.109 s/5368 KB → 0.093 s/504 KB; Python0.093 s/6424 KB → 0.109 s/824 KB; Rust0.031 s/5812 KB → 0.015 s/200 KB. Python es menor pero más lento; C++/Go empatan. No todos los compactos aceleran. Sencillos, comentarios, IDs Accepted y parejas de una misma ejecución se conservan.

## Notas por lenguaje

Go sencillo ya transmite salida; compacto cambia sobrecostes de análisis/formato. Constructores C++/Java retienen respuesta completa, Python join consume cadenas numéricas, Rust guarda vector de cadenas y respuesta final. C++ compacto reserva espacio antes de convertir, Go/Java reutilizan cifras, Rust formatea bloques acotados y Python une hasta 1024 números. Orden impar/par y desplazamiento cíclico del ejemplo cumplen las mismas diagonales toroidales.

Los [criterios comunes](../../RATING_CRITERIA.md) son diez primeros O 15% superior, solo tiempo bajo 1024 KB; con 1–10 rivales exactos se usa referencia primera/segunda/tercera prescrita,15% y mínimo un tick mostrado. Se excluyen tiempos ajenos menores de 0.015 s antes de seleccionar y se declara compilador antiguo. C++ tiene 16 actuales: base tiempo 1/17 pero memoria 14/17 a 1504 KB falla, compacto 1/17 a 112 KB pasa por tiempo. Java seis exactos, tercero 7168418 de 0.093 s/5180 KB da 0.109 s/5957 KB; base 0.109 s/5368 KB pasa ambas, compacto 0.093 s/504 KB solo tiempo.

CPython tres exactos, tercero 10589248 de 0.281 s/788 KB da 0.32315 s/906.20 KB cuando cuenta memoria. Base 0.093 s/6424 KB falla memoria; compacto 0.109 s/824 KB pasa tiempo pese a pareja más lenta. Rust no tiene rivales actuales, uno histórico Rust1.45 x64: base tiempo 1/2 y memoria 2/2 ordinarios pasan diez primeros; compacto 1/2 a 200 KB pasa tiempo. Se explicita el compilador antiguo.

Go no tiene rivales elegibles en ninguna versión, su puesto numérico es desconocido. Conserva marcador histórico compacto y revisión individual ligada al código frente a compacto C++ Accepted intacto para cobertura cualitativa, sin puesto inventado ni excepción porcentual. Generadores 5/4 dan 99997 y 0/4 dan 99999, realmente máximo factible y máximo impar; notas ya correctas. El modo explícito es útil para límites de lotes, no requisito para semillas deterministas.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1870_constructive.cpp](1870_constructive.cpp) | G++ 13.2 x64 | constructive | O(I+L) time; O(L) space | AC | 0.015 s | 1504 KB | 11321969 |
| [1870_constructive.go](1870_constructive.go) | Go 1.14 x64 | constructive | O(I+L) time; O(1) space | AC | 0.031 s | 1632 KB | 11322301 |
| [1870_constructive.java](1870_constructive.java) | Java 1.8 | constructive | O(I+L) time; O(I+L) space | AC | 0.109 s | 5368 KB | 11321970 |
| [1870_constructive.py](1870_constructive.py) | Python 3.12 x64 | constructive | O(I+L) time; O(n+L+I) space | AC | 0.093 s | 6424 KB | 11322302 |
| [1870_constructive.rs](1870_constructive.rs) | Rust 1.75 x64 | constructive | O(I+L) time; O(n+L+I) space | AC | 0.031 s | 5812 KB | 11322303 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1870_constructive_optimized.rs](1870_constructive_optimized.rs) | Rust 1.75 x64 | constructive | O(I+L) time; O(I+1) space | AC | 0.015 s | 200 KB | 11322002 |
| [1870_constructive_optimized.py](1870_constructive_optimized.py) | Python 3.12 x64 | constructive | O(I+L) time; O(I+1) space | AC | 0.109 s | 824 KB | 11322003 |
| [1870_constructive_optimized.go](1870_constructive_optimized.go) \* | Go 1.14 x64 | constructive | O(I+L) time; O(1) space | AC | 0.031 s | 924 KB | 11322004 |
| [1870_constructive_optimized.java](1870_constructive_optimized.java) | Java 1.8 | constructive | O(I+L) time; O(I+1) space | AC | 0.093 s | 504 KB | 11322005 |
| [1870_constructive_optimized.cpp](1870_constructive_optimized.cpp) | G++ 13.2 x64 | constructive | O(I+L) time; O(1) space | AC | 0.015 s | 112 KB | 11322006 |

\* Go no tiene rivales elegibles: puesto numérico desconocido. Permanece el marcador histórico; el compacto Accepted intacto tiene cobertura cualitativa separada ligada al código.

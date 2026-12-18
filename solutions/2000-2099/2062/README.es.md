# 2062. Acumular radiación por divisores

[Timus 2062](https://acm.timus.ru/problem.aspx?space=1&num=2062) · dificultad 296 · fenwick

Problema original de Alexey Danilyuk, preparado por Nikita Sivukhin, del Concurso Regional de Programación por Equipos de los Urales 2015.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Una cadena tiene n partículas con cargas iniciales a[i]. Dirigir una
potencia d a la partícula k suma d a cada partícula cuyo número es
múltiplo de k. La operación `2 l r d` dirige la potencia d a cada
partícula de l a r por separado, así que una partícula alcanzada desde
varias recibe varias sumas; la operación `1 i` pregunta la carga actual
de la partícula i. Los límites son 3 segundos y 128 MB.

## Entrada

Primero n, luego las n cargas a[i], después q y las q operaciones. 1 ≤
n, q ≤ 300 000, 0 ≤ a[i], d ≤ 10⁶, 1 ≤ i ≤ n, 1 ≤ l ≤ r ≤ n.

## Salida

Las respuestas a las consultas, una por línea.

## Evaluación

Las salidas se comparan token a token.

## Ejemplos

Cada bloque de entrada va seguido de su salida.

```
4
0 3 5 7
6
2 1 2 4
1 4
1 3
2 2 4 3
1 4
1 1
```

```
15
9
21
4
```

```
9
0 1 2 3 4 5 6 7 8
7
1 9
2 3 9 2
1 9
2 1 3 1
1 9
2 1 9 0
1 9
```

```
8
12
14
14
```

En el primer ejemplo, actualizar [1,2] añade ocho a la partícula cuatro y cuatro a la tres: 15 y9. Actualizar después [2,4] añade otros seis a la cuatro mediante las fuentes dos y cuatro:21. La partícula uno solo recibió cuatro de la fuente uno.

En el segundo ejemplo, la partícula nueve empieza en ocho. Las fuentes tres y nueve añaden dos cada una:12. La actualización [1,3] añade uno mediante cada fuente uno y tres:14. La potencia cero mantiene la respuesta repetida. La fuente tres es la raíz cuadrada de nueve y se cuenta una sola vez.

## Solución

### Separar potencia dirigida y carga física

Sea `v[k]` la potencia acumulada dirigida a la fuente `k`, inicialmente
cero. Una actualización suma `d` a `v[l..r]`. La fuente alcanza la
partícula `i` exactamente cuando su índice divide `i`. Por tanto, la
carga es `a[i]+sum(v[k] : k divide i)`. La regla demuestra la igualdad
para una irradiación y la suma la conserva después de todas las
operaciones. Divisores diferentes representan fuentes diferentes: sus
ondas no cancelan ni fusionan las aportaciones.

### Sumas de intervalo mediante Fenwick

Guardamos las diferencias de `v` en un árbol Fenwick. Sumar `d` al
intervalo cerrado requiere sumar en `l` y restar en `r+1` cuando este
índice existe. El prefijo hasta `k` es exactamente `v[k]`: los dos
deltas dejan una contribución `d` solamente dentro del intervalo. Los
caminos de actualización y prefijo cubren correctamente sus rangos y
cuestan `O(log n)`. Una medición suma esos prefijos para todos los
divisores del índice y añade únicamente la carga inicial de esa
partícula. El invariante anterior demuestra así cada respuesta.

### Pares de divisores en un CSR compacto

Cada divisor pertenece al par `(d,i/d)` cuyo elemento menor cumple
`d²≤i`. Precalculamos solamente esos menores: para cada `d²≤n`
recorremos `d²,d²+d,…≤n`, exactamente los múltiplos donde `d` es divisor
pequeño. Una primera pasada cuenta entradas por partícula; sus prefijos
dan los offsets de un array plano; otra pasada rellena los segmentos. Al
medir `i` recorremos su segmento y consultamos ambos miembros de cada
par, solo una vez si coinciden. El menor identifica un par único, de
modo que todos los divisores positivos, incluidos uno y el propio
índice, aparecen exactamente una vez. Los cuadrados requieren comprobar
la igualdad para no duplicar su raíz.

Los divisores pequeños caben en 16 bits, pues
`d≤floor(sqrt(300000))=547`; también basta short con signo en Java. Hay
como máximo `n·547=164100000<2³¹` entradas, por lo que los offsets caben
en 32 bits con signo; se reserva el tamaño realmente contado. El número
exacto es `S=sum(floor(n/d)−d+1,1≤d≤floor(sqrt(n)))`. La cota armónica
da `O(n log n)` para las dos pasadas y el almacenamiento, sin listas de
enteros empaquetados en objetos por partícula.

No sumar las cargas iniciales sobre los divisores. Actualizar las
potencias dirigidas. Como el extremo derecho está incluido, el delta
negativo corresponde a `r+1`; si `r=n` queda fuera del árbol y se omite.
Usar índices desde uno: una actualización en cero no avanza. No duplicar
la raíz de un cuadrado, truncar respuestas a 32 bits, olvidar la fuente
uno ni imprimir respuestas para actualizaciones. Las mediciones
repetidas y la potencia cero son válidas.

## Soluciones optimizadas

C++ y Go rellenan cada tramo de divisores hacia atrás. Así, el desplazamiento final pasa a ser el inicial sin un segundo vector de cursores. Las cargas iniciales usan 32 bits y el árbol de Fenwick y las sumas conservan 64 bits. PyPy guarda los menores factores primos y enumera divisores al medir. La medición se puede reutilizar hasta la siguiente actualización no nula del árbol.

El envío aceptado en G++ 13.2 x64 tarda 0.453 s frente a 0.437 s de la base y usa 8 152 KB frente a 10720 KB.

La base Java sin cambios [2062_fenwick.java](2062_fenwick.java) cubre el conjunto rápido: puestos guardados de tiempo y memoria 1/22 y 2/22. Rust utiliza el archivo distinto [2062_fenwick_parsing_optimized.rs](2062_fenwick_parsing_optimized.rs), no la base. Con un rival exactamente en Rust1.75, los límites relativos obligatorios son 1.04190 s / 22981.60 KB: optimizado #11328996 (0.39 s / 10716 KB) cumple ambos; base #11294065 (0.406 s / 27256 KB) excede memoria. Con un rival exactamente en PyPy3.10, los límites son 1.49040 s / 49615.60 KB: optimizado #11310432 cumple, pero Python base excede tiempo. C++ optimizado ocupa 4/51 en tiempo y 8/51 en memoria; la base ocupa 11/51 en memoria y no cumple la regla aplicable de diez primeros/15% superior. Son comparaciones guardadas, no mediciones nuevas. Las nueve versiones usan al menos1024 KB, por lo que se comprueban ambas métricas. Se conservan las bases para explicar; una base adecuada se reutiliza sin copias idénticas.

### Nuevas versiones aceptadas

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

`2062_fenwick_parsing_optimized.rs`. Las posiciones y cursores de la tabla acotada de divisores usan 32 bits en lugar del tamaño de máquina. No cambian el recuento ni las consultas. Se leen tokens con un búfer nativo acotado; los cortos se guardan dentro del objeto y solo los largos reservan espacio extra. La conversión decimal conserva las cotas con signo sin guardar toda la entrada de comandos. Esta alternativa conserva el inicio y cierre habituales de Rust con el mismo estado compacto.

Accepted #11328996 (Rust 1.75 x64): **0.39 s / 10716 KB**. Comparación archivada: `2062_fenwick.rs` (Rust 1.75 x64) — 0.406 s / 27256 KB (#11294065).

## Notas por lenguaje

Estas notas describen las implementaciones sencillas.

Las cargas y celdas Fenwick son enteros de 64 bits con signo. Una cota
segura, aunque holgada, es `1000000+q·n·1000000≤90000000001000000<2⁶³`:
una operación tiene a lo sumo `n` fuentes. Las diferencias pueden ser
negativas aunque las potencias reales sean no negativas. Los índices y
`d²` caben en 32 bits.

El precálculo usa `O(n log n)` tiempo y espacio. Con `u` actualizaciones
e índices medidos `i₁,…,iₘ`, el tiempo total es `O(n log n+u log
n+sum(τ(iⱼ) log n))`, donde `τ(i)` cuenta divisores. Una actualización
cuesta `O(log n)` y una medición `O(τ(i) log n)`, no tiempo constante.
Los cinco programas usan los mismos segmentos de pares. C++, Go, Java y
Rust usan arrays/vectores primitivos y entrada/salida con búfer. Python
guarda divisores de 16 bits, offsets de 32 y cargas/Fenwick de 64, lee
por líneas y escribe lotes de 1024 respuestas. La solución en Python corre en PyPy,
porque CPython es demasiado lento en las pruebas más grandes.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2062_fenwick.cpp](2062_fenwick.cpp) | G++ 13.2 x64 | fenwick | O(n log n + q tau_max log n) | AC | 0.437 s | 10720 KB | 11294050 |
| [2062_fenwick.go](2062_fenwick.go) | Go 1.14 x64 | fenwick | O(n log n + q tau_max log n) | AC | 0.843 s | 42280 KB | 11294053 |
| [2062_fenwick.java](2062_fenwick.java) | Java 1.8 | fenwick | O(n log n + q tau_max log n) | AC | 0.75 s | 14896 KB | 11328340 |
| [2062_fenwick.py](2062_fenwick.py) | PyPy 3.10 x64 | fenwick | O(n log n + q tau_max log n) | AC | 1.875 s | 38992 KB | 11294055 |
| [2062_fenwick.rs](2062_fenwick.rs) | Rust 1.75 x64 | fenwick | O(n log n + q tau_max log n) | AC | 0.406 s | 27256 KB | 11294065 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2062_fenwick_optimized.cpp](2062_fenwick_optimized.cpp) | G++ 13.2 x64 | fenwick | O(n log n + q tau_max log n) | AC | 0.453 s | 8152 KB | 11310424 |
| [2062_fenwick_optimized.go](2062_fenwick_optimized.go) \* | Go 1.14 x64 | fenwick | O(n log n + q tau_max log n) | AC | 0.812 s | 10192 KB | 11310366 |
| [2062_fenwick_optimized.py](2062_fenwick_optimized.py) | PyPy 3.10 x64 | fenwick | O(n log log n + q tau_max log n) | AC | 1.234 s | 16884 KB | 11310432 |
| [2062_fenwick_parsing_optimized.rs](2062_fenwick_parsing_optimized.rs) | Rust 1.75 x64 | fenwick, parsing | O(n log n + q tau_max log n) | AC | 0.39 s | 10716 KB | 11328996 |

\* Accepted. El marcador Go conservado corresponde a clasificación numérica desconocida: las tablas completas guardadas no contienen envíos ajenos elegibles, ni al recurrir a todas las versiones de Go. Go optimizado #11310366 tiene aprobación cualitativa existente vinculada al código exacto frente a C++ #11294050, mediante revisión asistida por modelo, comprobación manual adicional y3590 verificaciones aleatorias registradas. No asigna puesto numérico ni demuestra un fallo medido de clasificación. Un puesto desconocido por sí solo no añade ni elimina marcadores.

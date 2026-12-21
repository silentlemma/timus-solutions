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

Todos los campos son enteros. La primera línea contiene n, la segunda las n cargas a[i] y la tercera q. Cada una de las q líneas siguientes contiene una operación. 1 ≤ n, q ≤ 300 000, 0 ≤ a[i], d ≤ 10⁶, 1 ≤ i ≤ n, 1 ≤ l ≤ r ≤ n.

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
deltas dejan una contribución `d` solamente dentro del intervalo. Una consulta divide el prefijo en bloques disjuntos. Una actualización puntual visita los bloques anidados que contienen el índice. Ambas operaciones cuestan `O(log n)`. Una medición suma esos prefijos para todos los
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

C++ y PyPy criban el menor factor primo de cada compuesto. Para cada primo p del índice consultado se multiplican los divisores anteriores por p, p² y así hasta su exponente máximo. La factorización única da cada divisor una vez, incluido el 1. La criba cuesta O(n log log n) tiempo y O(n) espacio. Cada consulta cuesta O(τ(i) log n). C++ conserva los últimos divisores y la última respuesta. Una actualización no nula invalida la respuesta. PyPy identifica las respuestas por versión del árbol.

Estas diferencias se observan al comparar los registros de las tablas con las versiones básicas. Un solo intervalo del reloj no demuestra una aceleración reproducible.

- **C++** — menos tiempo, menos memoria.
- **Go** — menos tiempo, menos memoria.
- **Python** — menos tiempo, menos memoria.
- **Rust** — menos tiempo, menos memoria.

## Notas por lenguaje

Go y Rust básicos retienen I bytes de entrada además de la tabla de divisores, lo que añade O(I) de espacio. Copian los desplazamientos de una palabra para rellenar los segmentos hacia delante. Ambas versiones optimizadas leen mediante búferes acotados y usan desplazamientos de 32 bits. Go rellena hacia atrás usando los propios desplazamientos como cursores. Rust aún los copia. Java conserva la solución básica. El árbol de Fenwick y las respuestas necesitan 64 bits. Incluso q actualizaciones de las n fuentes suman como máximo 9·10¹⁶ a una partícula.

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
| [2062_fenwick_optimized.cpp](2062_fenwick_optimized.cpp) | G++ 13.2 x64 | fenwick | O(n log log n + q tau_max log n) | AC | 0.250 s | 3856 KB | 11344018 |
| [2062_fenwick_optimized.go](2062_fenwick_optimized.go) | Go 1.14 x64 | fenwick | O(n log n + q tau_max log n) | AC | 0.812 s | 10192 KB | 11310366 |
| [2062_fenwick_optimized.py](2062_fenwick_optimized.py) | PyPy 3.10 x64 | fenwick | O(n log log n + q tau_max log n) | AC | 1.296 s | 16940 KB | 11344019 |
| [2062_fenwick_parsing_optimized.rs](2062_fenwick_parsing_optimized.rs) | Rust 1.75 x64 | fenwick, parsing | O(n log n + q tau_max log n) | AC | 0.39 s | 10716 KB | 11328996 |

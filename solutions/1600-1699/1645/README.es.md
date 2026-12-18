# 1645. Límites de clasificación según el orden de llegada

[Timus 1645](https://acm.timus.ru/problem.aspx?space=1&num=1645) · dificultad 200 · fenwick

Problema original de Eugene Kurpilyansky y Alexey Samsonov, del USU Junior Contest, octubre de 2008.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Los esquiadores 1 a n salen uno tras otro con 30 segundos de diferencia,
y la clasificación final los ordena por su propio tiempo. Solo se conoce
el orden de llegada. Para cada esquiador hay que hallar el mejor y el
peor puesto que puede ocupar.

Límite de tiempo: 1,5 segundos. Límite de memoria: 64 MB.

## Entrada

La primera línea contiene el entero n, 1≤n≤2000. Los esquiadores se numeran 1..n por orden de salida. La segunda es una permutación de 1..n con el orden de llegada.

## Salida

Imprime n líneas por número de salida. La i contiene el menor y mayor puesto posibles del esquiador i, separados por espacio. Cada cota se considera aparte; no se exige que todos alcancen sus extremos en una misma carrera.

## Evaluación

El comprobador local compara los 2n tokens en orden. Ignora la disposición de los espacios, pero exige que los enteros se escriban igual. El enunciado pide un par por línea.

## Ejemplos

### Ejemplo 1

Entrada:

```
4
2 4 1 3
```

Salida:

```
3 4
1 3
2 4
1 2
```

## Solución

Los números indican el orden de salida, con intervalos de 30 segundos.
Respecto de `i`, quien sale después pero llega antes es necesariamente más
rápido; quien sale antes pero llega después es necesariamente más lento.
Los otros órdenes permiten ambas comparaciones. El mejor puesto es
`1 + forzosamente_más_rápidos`; el peor, `n − forzosamente_más_lentos`.

Ambas cotas son alcanzables simultáneamente para todos los rivales
indeterminados del esquiador elegido. Para su mejor puesto, agrupa todas
las llegadas anteriores justo antes de la suya en menos de 30 segundos,
y aleja las posteriores más de `30n` segundos. Quienes salieron y llegaron
antes tardarán más; quienes salieron y llegaron después también. Para su
peor puesto, adelanta las llegadas anteriores más de `30n` segundos y agrupa
las posteriores justo después, en menos de 30 segundos. Todos los rivales
indeterminados serán más rápidos. Conserva el orden estricto de cada grupo
y suma una constante grande a todas las llegadas para obtener duraciones
positivas, que se pueden elegir distintas. Se construye por separado para
cada esquiador y cota; no se exige que todos alcancen extremos en una misma carrera.

Sean `p=place[i]` y `e` quienes salieron y llegaron antes. Hay `p−1−e`
forzosamente más rápidos e `i−1−e` más lentos; las respuestas son `p−e`
y `n−i+e+1`.

Procesa por orden de salida. Un árbol Fenwick contiene exactamente las
posiciones de llegada de los que salieron antes. Su prefijo hasta `p−1`
da `e`; imprime ambas cotas e inserta `p` después. El invariante y la
inducción prueban cuentas y respuestas. Tiempo `O(n log n)`, espacio `O(n)`;
con `n≤2000` los contadores e índices caben en enteros de máquina. Llegar
en orden de salida permite todos los puestos; el orden inverso los fija.

## Soluciones optimizadas

Rust almacena posiciones y contadores en 32 bits porque ninguno supera 2000. Con un punto de entrada en C y el uso de getchar y putchar evita guardar la cadena de entrada, el vector de números y la salida completa. Requiere conversión manual y llamadas unsafe. La memoria medida disminuye con el mismo tiempo registrado.

## Notas por lenguaje

Los cinco lenguajes usan el mismo invariante del árbol de Fenwick y O(n) espacio.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1645_fenwick.cpp](1645_fenwick.cpp) | G++ 13.2 x64 | fenwick | O(n log n) | AC | 0.015 s | 184 KB | 11308415 |
| [1645_fenwick.go](1645_fenwick.go) | Go 1.14 x64 | fenwick | O(n log n) | AC | 0.031 s | 1176 KB | 11288492 |
| [1645_fenwick.java](1645_fenwick.java) | Java 1.8 | fenwick | O(n log n) | AC | 0.093 s | 652 KB | 11288494 |
| [1645_fenwick.py](1645_fenwick.py) | Python 3.12 x64 | fenwick | O(n log n) | AC | 0.093 s | 852 KB | 11288493 |
| [1645_fenwick.rs](1645_fenwick.rs) | Rust 1.75 x64 | fenwick | O(n log n) | AC | 0.046 s | 268 KB | 11308416 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1645_fenwick_optimized.rs](1645_fenwick_optimized.rs) | Rust 1.75 x64 | fenwick | O(N log N) time; O(N) space | AC | 0.046 s | 76 KB | 11325530 |

# 1501. Sentido de la belleza

[Timus 1501](https://acm.timus.ru/problem.aspx?space=1&num=1501) · dificultad 268 · dp

Problema original de Leonid Volkov y Stanislav Vasiliev, del cuarto de final de Ekaterimburgo del XXXI ACM ICPC, 2006.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Dos montones iniciales de N cartas cada uno (4 ≤ N ≤ 1000) contienen
en total N cartas rojas y N negras. Hay dos montones de destino vacíos,
uno por color. En cada paso se mueve la carta superior de cualquier
montón inicial no vacío al de su color. Tras cada paso los tamaños de
los montones de destino deben diferir a lo sumo en una carta. Escriba
una secuencia de 2N cifras 1 y 2 que indique el origen de cada carta
para moverlas todas, o «Impossible» si no existe tal secuencia.

Límite de tiempo: 0.5 segundos. Límite de memoria: 64 MB.

## Entrada

N y luego los dos montones de arriba abajo, 1 para roja y 0 para negra.

## Salida

Las 2N cifras o «Impossible». Se acepta cualquier orden válido.

## Evaluación

El verificador acepta el único token `Impossible` exactamente cuando la referencia declara que no existe orden válido; lo rechaza si hay solución. En otro caso exige un token de exactamente 2N cifras 1/2, sin sacar de una pila agotada, respetando el orden interno y con diferencia rojo/negro máxima de uno tras cada movimiento. Cualquier testigo válido sirve, sin coincidir con la secuencia de referencia.

## Ejemplos

### Ejemplo 1

Entrada:

```
5
10100
11010
```

Salida:

```
1111122222
```

### Ejemplo 2

Entrada:

```
5
11100
11000
```

Salida:

```
Impossible
```

## Solución

Un momento se describe con los números i y j de cartas tomadas de los
dos montones. Con d = 2 · (cartas rojas) − (cartas) sobre la parte
tomada de cada montón, los montones rojo y negro difieren en
d1[i] + d2[j], así que el estado es válido cuando eso vale −1, 0 o 1.
Un estado es alcanzable si es válido y lo es el estado de encima o el
de la izquierda; (0, 0) es el inicio. Si (N, N) es alcanzable, se
vuelve desde él tomando cualquier predecesor alcanzable y se leen los
movimientos al revés. `O(N²)`.

La memoria auxiliar depende del archivo. Los sencillos nativos guardan O(N²) celdas alcanzables, O(N) prefijos de balance y una ruta O(N). Python guarda N+1 filas como enteros-bitset; junto con máscaras de balance son O(N²) bits, más O(N) objetos/prefijos y salida, no O(N) bytes totales. Las operaciones de enteros grandes no son constantes para N ilimitado; O(N²) sigue siendo cota temporal conservadora. Los nativos de divide y vencerás reutilizan dos fronteras, balances y ruta, lineales en capacidad, más O(log N) marcos recursivos. C++ y Go reservan espacio para 1000 cartas por pila. Solo se conserva la columna de corte antes de reutilizar búferes, sin matriz por nivel. El trabajo total es O(N²); lectores completos añaden I bytes.

Detalles a tener en cuenta:

- la condición rige tras cada movimiento, no solo al final (prueba 02,
  gen4);
- puede haber muchos órdenes correctos, así que las pruebas usan un
  comprobador (todas las pruebas);
- con el límite de 0,5 segundos la tabla de N² estados debe ser barata;
  la solución en Python guarda cada fila como una máscara entera y
  extiende la alcanzabilidad por los tramos de estados válidos con una
  sola suma.

## Soluciones optimizadas

Intersecamos las fronteras de ambos recorridos en la fila central. Una columna común divide el camino en dos rectángulos que resolvemos recursivamente. Para un solo cambio de fila, elegimos una arista vertical entre los tramos alcanzables y completamos los pasos horizontales a ambos lados.

Estas diferencias se observan al comparar los registros de las tablas con las versiones básicas. Un solo intervalo del reloj no demuestra una aceleración reproducible.

- **C++** — mismo tiempo, menos memoria.
- **Go** — menos tiempo, menos memoria.

## Notas por lenguaje

C++ y Go ofrecen ambas reconstrucciones. Java y Rust guardan la cuadrícula completa. Python propaga la alcanzabilidad mediante máscaras de bits y acarreos.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1501_dp.cpp](1501_dp.cpp) | G++ 13.2 x64 | dp | O(N^2) | AC | 0.015 s | 856 KB | 11287253 |
| [1501_dp.go](1501_dp.go) | Go 1.14 x64 | dp | O(N^2) | AC | 0.031 s | 2216 KB | 11287254 |
| [1501_dp.java](1501_dp.java) | Java 1.8 | dp | O(N^2) | AC | 0.109 s | 2704 KB | 11287256 |
| [1501_dp.py](1501_dp.py) | Python 3.12 x64 | dp | O(N^2) | AC | 0.093 s | 836 KB | 11287255 |
| [1501_dp.rs](1501_dp.rs) | Rust 1.75 x64 | dp | O(N^2) | AC | 0.031 s | 1164 KB | 11287257 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1501_dp_optimized.cpp](1501_dp_optimized.cpp) | G++ 13.2 x64 | dp | O(N^2) | AC | 0.015 s | 116 KB | 11309287 |
| [1501_dp_optimized.go](1501_dp_optimized.go) | Go 1.14 x64 | dp | O(N^2) | AC | 0.015 s | 916 KB | 11309289 |

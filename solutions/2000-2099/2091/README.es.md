# 2091. Dos asignaturas que reparten los planes de forma más pareja

[Timus 2091](https://acm.timus.ru/problem.aspx?space=1&num=2091) · dificultad 271 · bitmask, bruteforce

Problema original de Dmitry Ivankov, del Concurso Individual Abierto de la UrFU 2014.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Una tabla n × m dice cuáles de m asignaturas incluye cada uno de n
planes de estudio. Elegir dos asignaturas distintas A y B; reparten los
planes en cuatro grupos: con ambas, solo con A, solo con B y con
ninguna. Hacer el grupo mayor lo más pequeño posible e imprimir su
tamaño y las dos asignaturas. Se acepta cualquier pareja óptima. Los
límites son 1 segundo y 64 MB.

## Entrada

n y m, 4 ≤ n, m ≤ 100, y después las n filas de m ceros y unos.

## Salida

En la primera línea imprimir el mínimo tamaño posible del grupo mayor. En la segunda, dos números DISTINTOS A y B en 1..m, usando los índices originales de columna desde 1. Se admite cualquier pareja óptima en cualquier orden.

## Evaluación

El verificador lee tres enteros decimales sin signo y compara el primero con el óptimo conocido. Vuelve a calcular los tamaños de los grupos para los dos índices válidos y distintos. Admite ambos órdenes.

## Ejemplos

### Ejemplo 1

Entrada:

```
9 5
0 0 0 0 0
0 0 0 0 0
0 0 0 0 0
0 0 0 0 1
0 0 0 0 1
0 1 0 0 0
0 1 0 0 0
0 1 0 0 1
0 1 0 0 1
```

Salida:

```
3
2 5
```

## Solución

Hay menos de 5000 parejas de asignaturas, y los grupos de una pareja se
cuentan en una pasada por los planes, con número de grupo 2·[A] + [B].
Probar todas las parejas cuesta O(m² n), medio millón de pasos.

En el ejemplo propio, cursos 2 y 5 dan ambas={8,9}, solo 2={6,7}, solo 5={4,5}, ninguna={1,2,3}. Máximo 3=ceil(9/4), por tanto óptimo. Las otras columnas son constantes; las filas repetidas siguen contando como planes diferentes.

I denota bytes de entrada, n,m≤100. Todas las bases guardan nmvalores: tiempoO(I+nm²), espacioO(nm), más entradaO(I) en Python/Rust. Versiones nativas rápidas leen una vez y prueban hasta 4950 parejas con dos intersecciones/popcounts de 64 bits: tiempoO(I+nm+m²). Máscaras Python de hasta 100 bits permiten el mismo tiempo bajo el límite real. C++ y Go rápidos guardan estado numéricoO(m) y búferes fijos; Python/Rust además entradaO(I). Java reserva además cabezas de cubetasO(n), espacio totalO(m+n), no soloO(m). La cota por columna ceil(max(c,n−c)/2) vale porque cada lado se divide en máximo dos grupos; ordenar cotas ascendentes permite descartar solo parejas que no mejoran el mejor.

## Soluciones optimizadas

Cada curso guarda una máscara de programas. Para conjuntos de tamaños a y b con intersección t, los tamaños son t, a−t, b−t y n−a−b+t. Contar los bits de la intersección evita recorrer todos los programas por pareja.

Estas diferencias se observan al comparar los registros de las tablas con las versiones básicas. Un solo intervalo del reloj no demuestra una aceleración reproducible.

- **C++** — mismo tiempo, menos memoria.
- **Go** — menos tiempo, menos memoria.
- **Java** — menos tiempo, menos memoria.
- **Python** — menos tiempo, menos memoria.
- **Rust** — mismo tiempo, menos memoria.

## Notas por lenguaje

Bastan dos palabras de 64 bits por máscara. Python usa un entero. Java también ordena los cursos por la cota inferior anterior y descarta las parejas que ya no pueden mejorar el resultado.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2091_bruteforce.cpp](2091_bruteforce.cpp) | G++ 13.2 x64 | bruteforce | O(I+nm²) time; O(nm) space | AC | 0.015 s | 228 KB | 11308118 |
| [2091_bruteforce.go](2091_bruteforce.go) | Go 1.14 x64 | bruteforce | O(I+nm²) time; O(nm) space | AC | 0.031 s | 1200 KB | 11294643 |
| [2091_bruteforce.java](2091_bruteforce.java) | Java 1.8 | bruteforce | O(I+nm²) time; O(nm) space | AC | 0.125 s | 5664 KB | 11308125 |
| [2091_bruteforce.py](2091_bruteforce.py) | Python 3.12 x64 | bruteforce | O(I+nm²) time; O(I+nm) space | AC | 0.125 s | 676 KB | 11308827 |
| [2091_bruteforce.rs](2091_bruteforce.rs) | Rust 1.75 x64 | bruteforce | O(I+nm²) time; O(I+nm) space | AC | 0.015 s | 464 KB | 11308829 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2091_bitmask_optimized.cpp](2091_bitmask_optimized.cpp) | G++ 13.2 x64 | bitmask | O(I+nm+m²) time; O(m) words for n≤100 | AC | 0.015 s | 112 KB | 11308002 |
| [2091_bitmask_optimized.go](2091_bitmask_optimized.go) | Go 1.14 x64 | bitmask | O(I+nm+m²) time; O(m) words for n≤100 | AC | 0.015 s | 304 KB | 11309740 |
| [2091_bitmask_optimized.java](2091_bitmask_optimized.java) | Java 1.8 | bitmask | O(I+nm+m²) time; O(m+n) space | AC | 0.078 s | 468 KB | 11327755 |
| [2091_bitmask_optimized.py](2091_bitmask_optimized.py) | Python 3.12 x64 | bitmask | O(I+nm+m²) time; O(I+m) space for n≤100 | AC | 0.078 s | 592 KB | 11308000 |
| [2091_bitmask_optimized.rs](2091_bitmask_optimized.rs) | Rust 1.75 x64 | bitmask | O(I+nm+m²) time; O(I+m) space for n≤100 | AC | 0.015 s | 220 KB | 11308009 |

# 1082. Una entrada que hace contar a un quicksort un número dado de pasos

[Timus 1082](https://acm.timus.ru/problem.aspx?space=1&num=1082) · dificultad 127 · constructive

Problema original de Nikita Shamgunov, de la Tercera Competición por Equipos de Programación para Escolares de la Región de Sverdlovsk, 4 de marzo de 2001.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

El programa lee `N` enteros (`1 ≤ N ≤ 1000`) y ejecuta el quicksort contado que se precisa abajo. Cada movimiento individual de `i` o `j` suma uno, incluido el primero de cada exploración. Un rango vacío o unitario aporta cero. El pivote es el primer elemento; solo se intercambia si `i < j`, y en otro caso se divide en `j`. Imprime `N` enteros de valor absoluto no mayor que `10^9` cuyo recuento total sea exactamente `(N² + 3N − 4)/2`.

```text
Q(l, r):
    if l >= r: return 0
    x = A[l]; i = l - 1; j = r + 1; c = 0
    repeat:
        repeat: j -= 1; c += 1
        until A[j] <= x
        repeat: i += 1; c += 1
        until A[i] >= x
        if i >= j: break
        swap(A[i], A[j])
    return c + Q(l, j) + Q(j + 1, r)
```

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

`N`.

## Salida

`N` enteros separados por espacios.

## Evaluación

Se acepta cualquier secuencia adecuada. El comprobador exige exactamente N enteros en una sola línea física, con un salto final opcional. Ejecuta la misma partición sobre el arreglo candidato y compara la cuenta de movimientos con `(N² + 3N − 4)/2`.

## Ejemplos

### Ejemplo 1

Entrada:

```
3
```

Salida:

```
1 2 3
```

## Solución

Se imprimen los números ordenados `1, 2, …, N`. En un rango ordenado de
longitud `k` con el pivote en su extremo izquierdo, `j` recorre desde el
extremo derecho hasta el propio pivote, `k` movimientos, e `i` hace un
movimiento hasta el pivote; se encuentran enseguida, así que el rango se
parte en el pivote solo y los otros `k − 1` elementos, todavía
ordenados. La cuenta es `k + 1` para cada `k` de `N` a 2:

`(N + 1) + N + … + 3 = (N² + 3N − 4)/2`,

que es exactamente el objetivo. `O(N)`.

C++ emite la secuencia creciente con O(1) espacio auxiliar. Las bases Go/Rust/Python conservan la respuesta unida; Java un StringBuilder, O(N+D) para D bytes de salida. Las alternativas Go/Rust retienen esas estructuras y Java usa búferes acotados. N<=1000 limita a cuatro dígitos: O(N) con ancho acotado u O(D) contando salida.

Detalles a tener en cuenta:

- otros órdenes dan otras cuentas: con `3 2 1` el programa cuenta 8
  movimientos en lugar de 7, porque el intercambio cambia cómo se parten
  los rangos;
- con `N = 1` el programa no cuenta nada, y el objetivo también es 0.

El comprobador simula la partición con una pila explícita y compara la
cuenta.

## Soluciones optimizadas

versión optimizada en Java. Conserva la construcción ascendente 1..N que obtiene el recuento exacto exigido mediante particiones máximamente desequilibradas. Emite cada entero con un arreglo de dígitos reutilizado y búfer de 4096 bytes, sin construir todo el StringBuilder. Trabajo proporcional a los dígitos emitidos, O(N log N), y espacio auxiliar fijo. Conserva el argumento constructivo y la base didáctica.

Accepted exacto Java 1.8 : 0.078 s / 336 KB. Comparación guardada del grupo de compiladores del 2026-11-20: tiempo 1/165, memoria 1/165. Bajo 1024 KB la admisión estricta solo usa tiempo: diez primeros o 15% superior, con empates compartidos y corte porcentual redondeado hacia arriba. Se cumple el criterio actual solo temporal; no hay meta separada del lenguaje y la fila sigue sin asterisco. El registro optimizado documentado antes  era 0.109 s / 364 KB; es un par histórico distinto, no la medición actual de este fuente. Las bases didácticas permanecen intactas.

- versión optimizada en Java: 0.078 s / 336 KB; base didáctica conservada versión básica en Java: 0.093 s / 1592 KB.

### Mejora medida

Hoy rigen los [criterios compartidos](../../RATING_CRITERIA.md), solo tiempo bajo 1 MiB y sin meta separada de primer puesto. Los pares y ganancias de ejecuciones anteriores siguen como evidencia histórica; se guardan las bases.

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

versión optimizada en Rust. Se mantienen el algoritmo y los tipos enteros. Los tokens decimales se convierten directamente; los negativos se acumulan con su signo para representar también el mínimo entero con signo. No cambian el almacenamiento de entrada ni la complejidad del algoritmo.

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

Go sigue convirtiendo cada entero con strconv.Itoa y une todo parts
con strings.Join. El fastPrint especializado recibe esa única cadena y
la añade al búfer reutilizable; no convierte enteros de salida
directamente ni los emite uno a uno. La conversión de entrada se
especializa aparte. Todas las versiones construyen la misma secuencia creciente.

La pareja Rust registra un tick menos de tiempo con mayor memoria. Solo cambia el análisis del único token positivo de entrada, de hasta cuatro cifras; se conservan la entrada, el vector y la salida unida. Estas observaciones emparejadas no demuestran una aceleración general ni asintótica.

## Notas por lenguaje

En la clasificación del 2026-10-31, las siguientes implementaciones
básicas ya alcanzan los objetivos de tiempo y memoria. Se conservan sus
archivos en el conjunto básico; estos lenguajes no necesitan otra
implementación para alcanzar el objetivo.

- versión básica en C++.

- Todos los lenguajes imprimen `1 … N` separados por espacios.

Las tablas siguen la [política de implementaciones](../../IMPLEMENTATION_POLICY.md). La básica conserva soluciones legibles y algoritmos diferentes útiles; una base que cumple ya cubre su lenguaje. Las filas optimizadas se eligen primero por tiempo registrado y luego por menor memoria a igual tiempo. Los nombres históricos no determinan el papel en la tabla.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1082_constructive.cpp](1082_constructive.cpp) | G++ 13.2 x64 | constructive | O(N) | AC | 0.015 s | 128 KB | 11279016 |
| [1082_constructive.go](1082_constructive.go) | Go 1.14 x64 | constructive | O(N) | AC | 0.031 s | 1116 KB | 11279017 |
| [1082_constructive.java](1082_constructive.java) | Java 1.8 | constructive | O(N) | AC | 0.093 s | 1592 KB | 11279019 |
| [1082_constructive.py](1082_constructive.py) | Python 3.12 x64 | constructive | O(N) | AC | 0.062 s | 452 KB | 11279018 |
| [1082_constructive.rs](1082_constructive.rs) | Rust 1.75 x64 | constructive | O(N) | AC | 0.046 s | 252 KB | 11279020 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1082_constructive_optimized.java](1082_constructive_optimized.java) | Java 1.8 | constructive | O(N log N) time; O(1) auxiliary space | AC | 0.078 s | 336 KB | 11327337 |
| [1082_constructive_optimized.rs](1082_constructive_optimized.rs) | Rust 1.75 x64 | constructive | O(N) | AC | 0.031 s | 288 KB | 11328494 |
| [1082_constructive_parsing_optimized.go](1082_constructive_parsing_optimized.go) | Go 1.14 x64 | constructive, parsing | O(N) | AC | 0.015 s | 924 KB | 11328879 |

# 1020. La longitud de un hilo alrededor de clavos redondos

[Timus 1020](https://acm.timus.ru/problem.aspx?space=1&num=1020) · dificultad 100 · geometry

Problema original de la Segunda Competición por Equipos de Programación para Escolares de la Región de Sverdlovsk, 7 de octubre de 2000. Autores originales: Alexander Petrov y Nikita Shamgunov.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

`N` cabezas redondas de clavos (`1 ≤ N ≤ 16`) del mismo radio `R` están en
los vértices de un polígono convexo, dadas en orden alrededor de él (en
sentido horario o antihorario); las cabezas no se solapan y las coordenadas
no superan 100 en valor absoluto. Un hilo se tensa alrededor de todas las
cabezas. Halla su longitud redondeada a dos decimales.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

`N` y el número real `R`, y luego `N` líneas con las coordenadas reales de
los centros, en orden alrededor del polígono.

## Salida

La longitud del hilo con dos decimales.

## Evaluación

El enunciado exige redondear a dos decimales. Las pruebas locales comparan
un token numérico finito con
`abs(actual - expected) <= 0.01 * max(1, abs(expected))`, ignorando espacios
en blanco extra. Esta es la regla local `float:0.01`, no una afirmación
de tolerancia absoluta fija del juez original.

## Ejemplos

### Ejemplo 1

Entrada:

```
3 1
0 0
3 0
0 4
```

Salida:

```
18.28
```

### Ejemplo 2

Entrada:

```
1 2.5
1.5 -2.0
```

Salida:

```
15.71
```

## Solución

El hilo está formado por segmentos rectos y arcos. Cada segmento recto es
tangente por fuera a dos cabezas vecinas, así que es el lado entre sus
centros desplazado hacia fuera `R`: su longitud es la del lado del polígono.
En cada clavo el hilo gira de la dirección de un lado a la del siguiente por
un arco de radio `R`, tanto como el ángulo exterior del polígono en ese
vértice. Los ángulos exteriores de un polígono convexo suman una vuelta
completa, `2π`, así que todos los arcos juntos forman una circunferencia de
radio `R`.

Respuesta: el perímetro del polígono más `2πR`, `O(N)`.

La cota `O(N)` cuenta operaciones geométricas sobre coordenadas flotantes.
Las bases guardan `O(N)` coordenadas; C++ y Java optimizados solo conservan
el primer punto y el anterior, con estado geométrico `O(1)`. Python y Rust
guardan toda la entrada, añadiendo `O(I)` bytes para prepararla, donde `I`
es su longitud. Java optimizado también tiene un búfer creciente del token
actual `O(T)`, con `T` igual al token más largo, más búferes fijos. Leer
procesa `O(I)` bytes; convertir tokens numéricos tiene un coste adicional
según su longitud. Aquí `N <= 16`.

Detalles a tener en cuenta:

- `N = 1`: el hilo es solo la circunferencia `2πR`; `N = 2`: el «perímetro»
  es la distancia de ida y vuelta;
- el polígono puede venir en sentido horario; a la fórmula le da igual;
- imprime exactamente dos decimales.

## Soluciones optimizadas

La versión C++ optimizada recorre el polígono al leer, sin guardar los vértices: 156 KB frente a 224 KB, con el mismo tiempo medido.

`1020_geometry_optimized.java`. Conserva el cálculo del perímetro al leer los vértices. Un arreglo char reutilizable y ampliable recoge cada token; Double.parseDouble sigue recibiendo un String nuevo, sin un analizador flotante aproximado propio. Elimina las capas de constructor, decodificador y arreglo temporal de bytes por token, manteniendo el búfer de entrada de 1 KB. La salida conserva BigDecimal.valueOf(length), dos decimales, HALF_UP y toPlainString. Se mantiene la versión Java simple.

Accepted del fuente exacto #11326599: 0.093 s / 796 KB. En la muestra Java 1.8 guardada el 2026-11-20: puesto de tiempo 15/424, de memoria 9/424.

Esta fila Java sin asterisco cumple los
[criterios compartidos](../../RATING_CRITERIA.md); sus 796 KB de memoria
hacen que solo se compare tiempo. No hay una meta propia del lenguaje.

Frente a `1020_geometry.java`: tiempo 0.109 s → 0.093 s; memoria 2096 KB → 796 KB.

## Notas por lenguaje

La misma fórmula en todos los lenguajes. La solución simple en Java lee
e imprime con `Locale.US`, para que el separador decimal sea un punto.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1020_geometry.cpp](1020_geometry.cpp) | G++ 13.2 x64 | geometry | O(N) | AC | 0.015 s | 224 KB | 11278243 |
| [1020_geometry.go](1020_geometry.go) | Go 1.14 x64 | geometry | O(N) | AC | 0.015 s | 1084 KB | 11278244 |
| [1020_geometry.java](1020_geometry.java) | Java 1.8 | geometry | O(N) | AC | 0.109 s | 2096 KB | 11278246 |
| [1020_geometry.py](1020_geometry.py) | Python 3.12 x64 | geometry | O(N) | AC | 0.062 s | 392 KB | 11278245 |
| [1020_geometry.rs](1020_geometry.rs) | Rust 1.75 x64 | geometry | O(N) | AC | 0.031 s | 264 KB | 11278249 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1020_geometry_optimized.cpp](1020_geometry_optimized.cpp) | G++ 13.2 x64 | geometry | O(N) | AC | 0.015 s | 156 KB | 11303701 |
| [1020_geometry_optimized.java](1020_geometry_optimized.java) | Java 1.8 | geometry | O(N) | AC | 0.093 s | 796 KB | 11326599 |

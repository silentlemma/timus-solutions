# 1537. Contar los nodos con una etiqueta dada en un árbol binario

[Timus 1537](https://acm.timus.ru/problem.aspx?space=1&num=1537) · dificultad 283 · dp

Problema original de Sergey Pupyrev, del Octavo Campeonato Personal Abierto de la Universidad Estatal de los Urales, 3 de marzo de 2007.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

La raíz de un árbol infinito tiene etiqueta 2. Cada nodo w tiene dos hijos distintos con etiquetas w + 1 y 2w. Cuente los nodos con etiqueta K módulo P, con 1 ≤ K ≤ 10⁷ y 1 ≤ P ≤ 10⁹. Etiquetas iguales no fusionan nodos.

Límite de tiempo: 1 segundo. Memoria: 64 MB.

## Entrada

Una línea contiene dos enteros K y P separados por un espacio.

## Salida

Imprima el número de nodos con etiqueta K módulo P.

## Evaluación

Las pruebas comparan la salida completa quitando solo blancos finales. Emita un entero; los blancos iniciales, el texto interno y los tokens adicionales son significativos.

## Ejemplos

### Ejemplo 1

Entrada:

```
12 7
```

Salida:

```
3
```

## Solución

Sea f(w) el número de nodos de etiqueta w. La raíz da f(2)=1. Para w>2 el padre puede tener etiqueta w−1 o, si w es par, w/2. Se cuentan ambas transiciones aunque lleguen a una misma etiqueta. Por tanto f(2m+1)=f(2m). Para g(m)=f(2m) se cumple g(1)=1 y g(m)=g(m−1)+g(⌊m/2⌋) si m≥2. Para K=1 la respuesta es cero. En los demás casos es g(⌊K/2⌋) módulo P.

Los índices divididos por dos llegan hasta ⌊K/4⌋. El bucle básico requiere O(K) tiempo y espacio. Se reduce cada suma módulo P, incluido el valor inicial si P=1. Dos residuos suman a lo sumo 1 999 999 998. Como comprobación, para m≥1 g(m) es la mitad del número de particiones de 2m en potencias de dos. Por ejemplo, 4 tiene cuatro particiones y dos nodos del árbol, obtenidos al duplicar 2 o al incrementarlo dos veces.

## Soluciones optimizadas

Sea T=⌊K/2⌋. La última lectura posible de g(j) ocurre en 2j+1. Go y Rust guardan solo términos hasta ⌊T/2⌋ y reutilizan un búfer circular de ⌊T/4⌋+1 residuos. Cada valor se lee antes de sobrescribir su posición. Tiempo y espacio siguen siendo O(K).

Estas diferencias se observan al comparar los registros de las tablas con las versiones básicas. Un solo intervalo del reloj no demuestra una aceleración reproducible.

- **Go** — menos tiempo, menos memoria.
- **Rust** — menos tiempo, menos memoria.

## Notas por lenguaje

La versión básica de PyPy evalúa la recurrencia hasta T. La alternativa de CPython se detiene en H=⌊T/2⌋ y suma los incrementos restantes g(⌊m/2⌋) por parejas corrigiendo los extremos. Usó menos memoria pero tardó más. Ambas requieren O(K) tiempo y espacio. Go y Rust guardan residuos de 32 bits y amplían el tipo para sumar.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1537_dp.cpp](1537_dp.cpp) | G++ 13.2 x64 | dp | O(K) | AC | 0.046 s | 9684 KB | 11287481 |
| [1537_dp.go](1537_dp.go) | Go 1.14 x64 | dp | O(K) | AC | 0.109 s | 11700 KB | 11287482 |
| [1537_dp.java](1537_dp.java) | Java 1.8 | dp | O(K) | AC | 0.140 s | 11368 KB | 11287485 |
| [1537_dp.py](1537_dp.py) | PyPy 3.10 x64 | dp | O(K) | AC | 0.203 s | 20812 KB | 11287484 |
| [1537_dp_math.py](1537_dp_math.py) | Python 3.12 x64 | dp | O(K) | AC | 0.656 s | 5276 KB | 11309315 |
| [1537_dp.rs](1537_dp.rs) | Rust 1.75 x64 | dp | O(K) | AC | 0.046 s | 9836 KB | 11287488 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1537_dp_optimized.go](1537_dp_optimized.go) | Go 1.14 x64 | dp | O(K) | AC | 0.078 s | 6252 KB | 11328276 |
| [1537_dp_optimized.rs](1537_dp_optimized.rs) | Rust 1.75 x64 | dp | O(K) | AC | 0.015 s | 4792 KB | 11325101 |

# 1984. Una circunferencia que toca todos los discos unitarios

[Timus 1984](https://acm.timus.ru/problem.aspx?space=1&num=1984) · dificultad 214 · geometry

Problema popular, del Campeonato Abierto de la UrFU 2013.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Colocar `n` discos de radio 1 dentro de una circunferencia, con
interiores disjuntos, de modo que cada disco sea tangente interiormente
a la frontera exterior. Hallar el mínimo radio exterior. La entrada es
un entero con `1≤n≤10`. Límites: 0,5 segundos y 64 MB.

## Entrada

Un entero `n`.

## Salida

Un número real: el radio mínimo.

## Evaluación

El comprobador local float:1e-6 espera un número finito. Admite una diferencia absoluta de hasta 10⁻⁶ por el máximo entre 1 y el valor absoluto de la referencia.

## Ejemplos

Entrada:

```
6
```

Salida:

```
3
```

## Solución

Con un disco, la respuesta es 1. Para `n≥2`, sean `R` el radio exterior
y `r=R−1>0`. La tangencia interior obliga a que todos los centros estén
en la circunferencia concéntrica de radio `r`. Dos centros cualesquiera
deben estar separados al menos por 2.

Ordenar los centros por ángulo polar. Los `n` intervalos angulares
cíclicos suman `2π`, así que alguno tiene tamaño `α≤2π/n≤π`. La
distancia de esa pareja es `2r sin(α/2)≤2r sin(π/n)`. Como debe ser al
menos 2, resulta `R≥1+1/sin(π/n)`.

La cota se alcanza colocando los centros en los vértices de un polígono
regular de `n` lados sobre una circunferencia de radio `1/sin(π/n)`. Los
centros vecinos distan exactamente 2 y las demás parejas no están más
cerca. Cada disco unitario llega al radio exterior `R=r+1`, cumpliendo
todas las tangencias. Por tanto, para `n≥2` el mínimo es `1+1/sin(π/n)`.

Para n = 6 los centros forman un hexágono regular de lado 2. El radio de su circunferencia circunscrita coincide con el lado. Al sumar el radio de un disco se obtiene el radio exterior mínimo de 3.

La fórmula requiere un número constante de operaciones: tiempo y memoria
`O(1)`. La doble precisión y diez cifras decimales bastan para la
tolerancia en todo el rango permitido.

Trampas:

- Cada disco debe tocar la frontera exterior; el empaquetamiento sin esa
  condición es otro problema.
- Los centros están a distancia `R−1`, no `R`.
- Resolver primero el caso de un disco para evitar dividir entre `sin(π)`.
- Usar `π/n` en radianes.
- Los interiores no pueden solaparse, pero los discos sí pueden tocarse.

## Soluciones optimizadas

Ambas variantes usan la misma fórmula en tiempo y espacio constantes. C++ usa stdio. Java lee el entero directamente e imprime el double en un formato independiente de la configuración regional. Para 2 ≤ n ≤ 10 el seno es al menos sin(π/10) > 0,30, lejos de cero. Redondear a diez decimales añade como máximo 5·10⁻¹¹.

## Notas por lenguaje

C++ usó menos memoria a igual tiempo. Java redujo tanto el tiempo como la memoria.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1984_geometry.cpp](1984_geometry.cpp) | G++ 13.2 x64 | geometry | O(1) | AC | 0.015 s | 444 KB | 11292346 |
| [1984_geometry.go](1984_geometry.go) | Go 1.14 x64 | geometry | O(1) | AC | 0.015 s | 1100 KB | 11292347 |
| [1984_geometry.java](1984_geometry.java) | Java 1.8 | geometry | O(1) | AC | 0.125 s | 1796 KB | 11309215 |
| [1984_geometry.py](1984_geometry.py) | Python 3.12 x64 | geometry | O(1) | AC | 0.078 s | 396 KB | 11292348 |
| [1984_geometry.rs](1984_geometry.rs) | Rust 1.75 x64 | geometry | O(1) | AC | 0.015 s | 256 KB | 11292350 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1984_geometry_optimized.cpp](1984_geometry_optimized.cpp) | G++ 13.2 x64 | geometry | O(1) | AC | 0.015 s | 120 KB | 11308253 |
| [1984_geometry_optimized.java](1984_geometry_optimized.java) | Java 1.8 | geometry | O(1) | AC | 0.078 s | 460 KB | 11326960 |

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

Se permite error absoluto o relativo de como máximo 10⁻⁶. El repositorio usa float:1e-6: separa la salida en tokens por espacios, exige igual cantidad y, para la respuesta numérica, valores finitos y |real−esperado| ≤ 10⁻⁶ max(1, |esperado|). Las cotas de redondeo se demuestran abajo.

Registros históricos de validación (conservados, sin repetir las ejecuciones en esta edición documental):

- `1984_geometry_optimized.cpp` (G++ 13.2 x64): 16 pruebas del repositorio.

- `1984_geometry_optimized.py` (PyPy 3.10 x64): 16 pruebas del repositorio; 10 comparaciones adicionales de fuente exacta.

## Ejemplos

Entrada:

```
2
```

Salida:

```
2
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

En el ejemplo `n=2`, los centros son opuestos en una circunferencia de
radio 1. Los discos unitarios se tocan y caben en una circunferencia de
radio 2, por lo que la respuesta es 2.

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

`1984_geometry_optimized.java`. Conserva radio 1 para N=1 y 1+1/sin(π/N) con el mismo Math.sin. Analiza el entero acotado y emite la representación double reversible, sin inicializar Formatter/Locale. No cambia geometría ni sustituye seno por aproximación. Trabajo/estado numérico O(1); conserva la fórmula sencilla.

Accepted de fuente exacto Java 1.8 #11326960: 0.078 s / 460 KB. Comparación guardada de Java actual, 2026-11-20: tiempo 1/53, memoria 2/53. Al usar menos de 1024 KB, la admisión estricta usa solo tiempo.

- `1984_geometry_optimized.java`: 0.078 s / 460 KB; base didáctica conservada `1984_geometry.java`: 0.125 s / 1796 KB; cambio de tiempo -37.6%; cambio de memoria -74.4%.

El radio sigue siendo 1 si N = 1, o 1 + 1/sin(pi/N). C++/Java reducen E/S manteniendo la fórmula de biblioteca. Python evalúa el seno hasta x^13 en forma Horner, con seis cocientes factoriales constantes, no una tabla de respuestas. Para 2 <= N <= 10, 0 < x<=pi/2 y el siguiente término alterno x^15/15!<7e-10; sin(pi/N)>=sin(pi/10)>0,3, así que el error del radio<10^-8. Seis decimales por salida entera añaden como máximo medio micro: sigue dentro de 10^-6 absoluto. Los diez N legales se contrastaron con seno de biblioteca independiente. Límites fijos: O(1) de tiempo y espacio, conservando N=1.

- `1984_geometry_optimized.cpp`: 0.015 s / 120 KB; base `1984_geometry.cpp`: 0.015 s / 444 KB; cambio respecto a la base: tiempo -0.0%, memoria -73.0%.

- `1984_geometry_optimized.py`: 0.109 s / 276 KB; base `1984_geometry.py`: 0.078 s / 396 KB; cambio respecto a la base: tiempo +39.7%, memoria -30.3%.

`1984_geometry_optimized.rs`. Conserva la fórmula del radio para colocar los círculos: un círculo requiere radio 1; en otro caso, 1+1/sin(PI/N). Calcula en f64 e imprime diez decimales directamente con estado numérico constante. Tiempo y espacio auxiliar O(1). Rust usa el entorno de C para entrada y salida, evitando cadenas String completas decodificadas y el formato de Rust. La fuente sencilla aceptada se conserva sin cambios.

Frente a `1984_geometry.rs`: tiempo 0.015 s → 0.031 s; memoria 256 KB → 88 KB.

## Notas por lenguaje

La instantánea del 18 de noviembre de 2026 pertenece a las comparaciones históricas anteriores. La admisión actual usa los [criterios comunes](../../RATING_CRITERIA.md) y la auditoría guardada, sin corte por identificador ni fecha. Se excluyen resultados ajenos inferiores a 0.015 s antes de seleccionar grupos; se mantiene exactamente 0.015 s y solo se aplica ese suelo a nuestro tiempo. Se comparan compiladores actuales de la misma familia de lenguaje y se recurre a versiones antiguas solo cuando no hay rivales actuales. Se conservan los pares históricos de tiempo y memoria.

`1984_geometry_optimized.rs`: la auditoría guardada no tiene resultados ajenos en Rust 1.75 y recurre a un envío válido de Rust 1.58 x64; se excluye otro resultado inferior a 0.015 s. Nuestro puesto compartido por tiempo es 2/2 y nuestra memoria es 88 KB: solo se exige tiempo y cumple la regla habitual de los diez primeros. La excepción de muestra pequeña del compilador exacto no se aplica porque no hay rivales en esa versión. Los pares 0.015 s → 0.031 s y 256 KB → 88 KB describen un compromiso de tiempo y memoria, no la base de admisión.

Todas las familias de lenguajes usan la misma política. La admisión habitual exige puestos compartidos entre los diez primeros o dentro del 15% superior en todas las métricas exigidas. Con memoria propia inferior a 1024 KB solo se exige tiempo; desde 1024 KB se exigen tiempo y memoria. Si hay 1–10 envíos ajenos en el compilador exacto, se sustituye la admisión por puesto por una referencia en posición min(3, número de rivales), ordenada por tiempo y luego memoria: se permite un 15% de regresión, con al menos un tick mostrado de margen temporal. Ni mejorar nuestra base un 30% ni una meta separada de primer puesto son reglas de admisión. Sin comparador, el resultado es desconocido y requiere evidencia cualitativa vinculada al fuente, no un puesto inventado. Se conservan los asteriscos existentes y los pares de Accepted.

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
| [1984_geometry_optimized.py](1984_geometry_optimized.py) | PyPy 3.10 x64 | geometry | O(1) | AC | 0.109 s | 276 KB | 11309752 |
| [1984_geometry_optimized.rs](1984_geometry_optimized.rs) | Rust 1.75 x64 | geometry | O(1) | AC | 0.031 s | 88 KB | 11325118 |

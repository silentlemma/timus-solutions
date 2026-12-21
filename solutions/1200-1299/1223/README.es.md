# 1223. El menor número de lanzamientos de huevos que halla el piso crítico

[Timus 1223](https://acm.timus.ru/problem.aspx?space=1&num=1223) · dificultad 292 · dp

Problema original del séptimo concurso universitario de programación de la Universidad Estatal de los Urales, de origen popular, propuesto por Alexander Klepinin con texto original de Nikita Shamgunov.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Hay `f` pisos, numerados del 1 al `f`, y `e` huevos iguales,
con `1 ≤ e, f ≤ 1000`. El valor desconocido `E` pertenece a `0..f`:
un huevo resiste desde cualquier piso no superior a `E` y se rompe por encima.
Si se rompe desde el primer piso, `E = 0`; si resiste desde el piso `f`, `E = f`.

Halla el mínimo número de lanzamientos que determina `E` en el peor caso.
Se pueden reutilizar los huevos intactos. Hay como máximo 1000 consultas;
el par `0 0` termina la entrada y no cuenta como consulta.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

Una consulta por línea: el número de huevos y el número de pisos.

## Salida

Para cada consulta imprima en una línea aparte el mínimo número de lanzamientos en el peor caso.

## Comprobación

`tests/tests.json` usa `tokens`: compara el texto exacto de cada respuesta decimal en orden, ignorando blancos/saltos de línea entre tokens. Es igualdad léxica, no de enteros interpretados: `03` difiere de `3`. Fallan tokens extra o ausentes; no se responde al `0 0`. El ejemplo propio cruza el límite de capacidad 6/7 con dos huevos. La validación histórica ligada al fuente también comprobó 21000 consultas del PyPy didáctico en lotes de hasta 1000: pisos 1..1000 con huevos 1..20 más 1000 aleatorias. Es un recuento histórico de consultas Python, no 21000 ejecuciones de cada fuente nativo; su oráculo usa `Σ C(d,i)` y búsqueda binaria, independiente de ambos DP.

## Ejemplos

### Ejemplo 1

Entrada:

```
2 6
2 7
3 7
1 1
1000 1000
0 0
```

Salida:

```
3
4
3
1
10
```

## Solución

Las nuevas fuentes didácticas usan el minimax literal. Sea D(e,f)
el mínimo peor caso con e huevos y f pisos. Cero pisos necesita cero
intentos, D(1,f)=f. Un primer lanzamiento desde x deja x−1 pisos y un
huevo menos si se rompe; si resiste, f−x pisos con los mismos huevos.
Así `D(e,f)=1+min₁≤ₓ≤f max(D(e−1,x−1),D(e,f−x))`. Toda estrategia debe
elegir un primer piso y afrontar ambos resultados, dando la cota inferior;
elegir el mejor y continuar óptimamente alcanza la cota.

Recorrer huevos y pisos crecientes deja disponibles la fila anterior y
los pisos menores. Hay F+1 umbrales y dos resultados por intento: hacen
falta al menos `ceil(log₂(F+1))` lanzamientos. Diez huevos alcanzan esa
cota por búsqueda binaria para F≤1000, con hasta diez intentos y como máximo
un huevo perdido por intento; más huevos no ayudan. El límite de diez filas está
demostrado. Con E=10,F=1000: `O(EF²)` preparación, `O(EF)` celdas, `O(1)`.

## Soluciones optimizadas

La DP inversa calcula cuántas plantas cubren d lanzamientos con e huevos. Un intento cubre la planta elegida, la parte inferior con un huevo menos y la superior con el mismo número. Así R(d,e)=1+R(d−1,e−1)+R(d−1,e), con valores de frontera nulos. El primer d suficiente es óptimo.

Estas diferencias se observan al comparar los registros de las tablas con las versiones básicas. Un solo intervalo del reloj no demuestra una aceleración reproducible.

- **PyPy 3.10 x64 → Python 3.12 x64** — menos tiempo, menos memoria.
- **Go** — menos tiempo, menos memoria.

## Notas por lenguaje

La tabla básica compara el minimax directo con la preparación inversa. Registrar el primer número suficiente de lanzamientos para cada par cuesta O(EF) tiempo y espacio, luego O(1) por consulta. Python rápido usa CPython y el método directo usa PyPy. Go compacto actualiza en orden decreciente de huevos por consulta con O(ed) tiempo y O(e) espacio para el número limitado de huevos e y la respuesta d.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1223_bruteforce_dp.cpp](1223_bruteforce_dp.cpp) | G++ 13.2 x64 | bruteforce, dp | O(EF^2 + Q) | AC | 0.015 s | 152 KB | 11308226 |
| [1223_bruteforce_dp.go](1223_bruteforce_dp.go) | Go 1.14 x64 | bruteforce, dp | O(EF^2 + Q) | AC | 0.031 s | 1208 KB | 11308230 |
| [1223_bruteforce_dp.java](1223_bruteforce_dp.java) | Java 1.8 | bruteforce, dp | O(EF^2 + Q) | AC | 0.109 s | 584 KB | 11308235 |
| [1223_bruteforce_dp.py](1223_bruteforce_dp.py) | PyPy 3.10 x64 | bruteforce, dp | O(EF^2 + Q) | AC | 0.265 s | 2916 KB | 11308219 |
| [1223_bruteforce_dp.rs](1223_bruteforce_dp.rs) | Rust 1.75 x64 | bruteforce, dp | O(EF^2 + Q) | AC | 0.015 s | 344 KB | 11308239 |
| [1223_dp.cpp](1223_dp.cpp) | G++ 13.2 x64 | dp | O(EF + Q) | AC | 0.015 s | 172 KB | 11283700 |
| [1223_dp.go](1223_dp.go) | Go 1.14 x64 | dp | O(EF + Q) | AC | 0.031 s | 1216 KB | 11283701 |
| [1223_dp.java](1223_dp.java) | Java 1.8 | dp | O(EF + Q) | AC | 0.078 s | 668 KB | 11283703 |
| [1223_dp.rs](1223_dp.rs) | Rust 1.75 x64 | dp | O(EF + Q) | AC | 0.015 s | 376 KB | 11283704 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1223_dp_optimized.py](1223_dp_optimized.py) | Python 3.12 x64 | dp | O(EF + Q) | AC | 0.078 s | 812 KB | 11283702 |
| [1223_dp_optimized.go](1223_dp_optimized.go) | Go 1.14 x64 | dp | O(Σ Kᵢ·Dᵢ) | AC | 0.015 s | 804 KB | 11328268 |

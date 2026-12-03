# 1290. Ordenar mediante doble conjugación

[Timus 1290](https://acm.timus.ru/problem.aspx?space=1&num=1290) · dificultad 80 · sorting

Problema original del folclore (preparado por Den Raskovalov), de la Novena Competición Abierta por Equipos de Programación para Escolares, 13 de marzo de 2004.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Accepted de la revisión actual de comentarios.** `1290_sorting_optimized.cpp` — #11335766, 0.015 s / 144 KB. Los algoritmos ejecutables no cambian. Cada par de tiempo y memoria procede de un único envío del código exacto; las comparaciones anteriores son históricas.

## Tarea

Una función lenta recibe N ≤ 25 000 enteros positivos, cada uno como
mucho 25 000. Imprime cuántos son al menos 1, luego cuántos son mayores
que 1, mayores que 2, etc., y se detiene antes del primer 0. Los números
impresos se vuelven a leer como un nuevo arreglo y se aplica el mismo
paso otra vez; la segunda lista es el resultado. Hay que obtenerlo
rápido.

Para 7 2 7 4 la primera lista es 4 4 3 3 2 2 2 y la segunda es 7 7 4 2.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

N y luego los N números, uno por línea. N puede ser 0.

## Salida

Los números del resultado, uno por línea.

## Evaluación

Las pruebas del repositorio comparan exactamente los tokens de salida; los espacios entre tokens no son significativos.

## Ejemplos

### Ejemplo 1

Entrada:

```
4
7
2
7
4
```

Salida:

```
7
7
4
2
```

## Solución

Dibujemos los números como filas de casillas: el número p es una fila
de p casillas, todas alineadas a la izquierda. El j-ésimo número impreso
cuenta las filas que llegan a la columna j, así que la primera lista son
las longitudes de las columnas: el dibujo girado (la partición
conjugada). Girarlo otra vez devuelve las filas, de la más larga a la
más corta.

Así que la función solo ordena el arreglo de mayor a menor. Los valores
son como mucho 25 000, de modo que basta un ordenamiento por conteo:
contar cada valor e imprimir los valores de 25 000 a 1, cada uno tantas
veces como apareció. Sean `M = 25000`, `I` y `Z` los bytes de
entrada/salida y `B` los búferes fijos de E/S. El tiempo es `O(N+M)`
para los valores acotados de cinco cifras, u `O(I+N+M+Z)` contando
bytes. C++ y Go sencillos ocupan `O(M+B)` sin guardar toda la entrada
ni salida. Java construye la salida: `O(M+Z+B)`. Python sencillo
conserva tokens y lista/cadena de respuesta: `O(M+I+N+Z+B)`. Rust
sencillo conserva entrada y emite en flujo: `O(M+I+B)`. En el formato
indicado, los últimos tres espacios equivalen a `O(M+N+B)`.

Detalles a tener en cuenta:

- con N = 0 la salida está vacía (prueba 02);
- los números iguales vuelven todos (pruebas 04 y 06).

Las pruebas del manifiesto comparan tokens de salida. Los casos guardados usan sus archivos `.out`; las respuestas generadas proceden de `1290_sorting.cpp`, la referencia declarada de ordenación por conteo. La identidad de la doble conjugación se justifica con el argumento matemático anterior.

## Soluciones optimizadas

C++ y Python optimizados usan contadores de 16 bits, seguros porque
la frecuencia no supera `N ≤ 25000`. C++ analiza bloques de 8 KB
en lugar de `scanf`, formatea una línea en un array de 8 bytes y la
escribe las veces necesarias: espacio `O(M+B)`. Python lee bloques
de 4 KB, retiene un token incompleto y contadores `array("H")`, y
escribe una cadena de líneas repetidas por valor. Ese temporal puede
contener `F` líneas, siendo `F` la frecuencia máxima: pico
`O(M+B+F)`, hasta `O(M+B+N)`. Construye un grupo de valores iguales cada vez; si todos son iguales,
ese temporal contiene la respuesta completa. Su tamaño no está limitado por el bloque de entrada.

**Mediciones históricas anteriores al reenvío de comentarios.** Los pares C++ registrados son base #11284563 `0.031 s / 280 KB` y
optimizado #11303588 `0.015 s / 156 KB`. Ambos usan la misma
ordenación por conteo `O(N+M)`. Los pares Python siguen siendo
`0.109 s / 4732 KB` y `0.078 s / 880 KB`.

`1290_sorting_optimized.rs`. Conserva la ordenación por conteo, usando un arreglo fijo de M+1 contadores u16, M=25000, en lugar de usize y un String de entrada retenido. La frecuencia no supera N<=25000, por lo que u16 basta. Recorre todos los M valores en orden descendente y emite sus repeticiones; con N=0 la salida es vacía. Tiempo O(N+M), almacenamiento explícito de 50002 bytes en contadores y estado constante. La versión Rust lee y escribe mediante el entorno de C, sin conservar un String de entrada decodificada ni construir un String de salida con formato. Se conserva la fuente sencilla con Accepted.

Frente a `1290_sorting.rs`: tiempo 0.015 s → 0.015 s; memoria 724 KB → 100 KB.

## Notas por lenguaje

Los [criterios compartidos](../../RATING_CRITERIA.md) rigen todos los lenguajes:
diez primeros o 15% superior para las métricas necesarias, reemplazados
por la referencia con 1–10 rivales válidos del mismo compilador. Por
debajo de 1024 KB solo se exige tiempo. Se excluyen rivales más rápidos
que `0.015 s`; solo nuestro tiempo se eleva a ese mínimo. No hay otro
requisito de primer puesto o mejora del 30%, ni corte por fecha o ID.

La auditoría guardada admite ambos Rust por ranking ordinario de tiempo,
incluido el optimizado #11324858 (`0.015 s / 100 KB`); la explicación
anterior de falta de referencia/mejora queda obsoleta. C++ y Python
optimizados también cumplen ranking ordinario de tiempo. Java cumple
ambas métricas por ranking ordinario; Go por referencia del grupo pequeño
del mismo compilador. C++ y Python base se conservan para enseñanza
aunque no cumplan sus comparaciones. La discusión del 18 de noviembre
de 2026 es histórica; fuentes exactos y medidas Accepted emparejadas
siguen intactos. Los contadores Rust `u16` fijos ocupan 50002 bytes
más E/S CRT y temporales numéricos acotados: espacio auxiliar `O(M+B)`.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1290_sorting.cpp](1290_sorting.cpp) | G++ 13.2 x64 | sorting | O(N + 25000) | AC | 0.031 s | 280 KB | 11284563 |
| [1290_sorting.go](1290_sorting.go) | Go 1.14 x64 | sorting | O(N + 25000) | AC | 0.031 s | 1384 KB | 11284564 |
| [1290_sorting.java](1290_sorting.java) | Java 1.8 | sorting | O(N + 25000) | AC | 0.125 s | 2056 KB | 11284571 |
| [1290_sorting.py](1290_sorting.py) | Python 3.12 x64 | sorting | O(N + 25000) | AC | 0.109 s | 4732 KB | 11284569 |
| [1290_sorting.rs](1290_sorting.rs) | Rust 1.75 x64 | sorting | O(N + 25000) | AC | 0.015 s | 724 KB | 11284575 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1290_sorting_optimized.cpp](1290_sorting_optimized.cpp) | G++ 13.2 x64 | sorting | O(N + 25000) | AC | 0.015 s | 144 KB | 11335766 |
| [1290_sorting_optimized.py](1290_sorting_optimized.py) | Python 3.12 x64 | sorting | O(N + 25000) | AC | 0.078 s | 880 KB | 11303589 |
| [1290_sorting_optimized.rs](1290_sorting_optimized.rs) | Rust 1.75 x64 | sorting | O(N+M), M=25000 | AC | 0.015 s | 100 KB | 11324858 |

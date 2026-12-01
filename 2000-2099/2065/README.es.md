# 2065. Pocas sumas distintas en segmentos

[Timus 2065](https://acm.timus.ru/problem.aspx?space=1&num=2065) · dificultad 318 · constructive

Problema original de Nikita Sivukhin, preparado por Alexey Danilyuk y Nikita Sivukhin, del Concurso Regional por Equipos de Programación de los Urales 2015.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Construir un arreglo de n enteros con al menos k valores distintos tal
que las sumas de sus segmentos contiguos tomen la menor cantidad posible
de valores distintos. Todos los valores deben tener valor absoluto a lo
sumo 10⁶. Los límites son 1 segundo y 64 MB.

## Entrada

Dos enteros n y k, 1 ≤ k ≤ n ≤ 500.

## Salida

Los n enteros en una línea. Se acepta cualquier arreglo óptimo. Se garantiza que existe un arreglo óptimo con todos los valores absolutos como máximo 10⁵. Es una garantía de existencia, no un límite de salida más estricto: se permiten aún valores absolutos hasta 10⁶.

## Evaluación

Un comprobador verifica los valores y la cantidad de valores distintos
y cuenta las sumas de segmentos distintas, que deben ser exactamente k.

## Ejemplos

### Ejemplo 1

Entrada:

```
2 1
```

Salida:

```
0 0
```

### Ejemplo 2

Entrada:

```
8 4
```

Salida:

```
6 -3 3 0 0 0 0 0
```

## Solución

Cada elemento por sí solo es un segmento, así que un arreglo con k
valores distintos tiene al menos k sumas de segmentos distintas. Esta
cota siempre se alcanza: tomar n − k + 1 ceros seguidos de 1, −1, 2, −2,
3, … hasta tener n números. Los ceros y los otros k − 1 números dan
exactamente k valores distintos.

La suma de un segmento es la diferencia de dos sumas prefijas. Las sumas
prefijas de este arreglo son 0, …, 0, 1, 0, 2, 0, 3, …: ceros que
alternan con 1, 2, …, m, donde m es el mayor número usado. Si el arreglo
termina en −m, las diferencias de una suma prefija anterior y otra
posterior cubren exactamente −m, …, m, es decir, 2m + 1 = k valores. Si
termina en m, la suma prefija m va al final, así que −m no aparece y las
sumas son −(m − 1), …, m, de nuevo 2m = k valores. Por tanto el arreglo
es óptimo y la respuesta se construye en O(n).

En los ejemplos propios, dos ceros tienen un valor y una suma. En el segundo arreglo, valores y sumas de segmentos no vacíos son exactamente{-3,0,3,6}. Es la construcción con prefijo cero invertida y escalada, también óptima.

## Soluciones optimizadas

`2065_constructive_optimized.java`. Java conserva n-k+1 ceros seguidos de 1,-1,2,-2,... . Hay exactamente k valores distintos y también k sumas distintas de segmentos no vacíos, alcanzando la cota inferior de los segmentos unitarios. Calcula cada elemento por índice, sin arreglo intermedio. Entrada de 1024 bytes y salida directa acotada de 1024 bytes sustituyen el análisis general y StringBuilder de toda la línea; vacía el búfer cuando se llena. Tiempo O(N), almacenamiento auxiliar fijo. Conserva la construcción didáctica y todos los demás lenguajes.

Accepted exacto Java 1.8 #11327446: 0.093 s / 364 KB. Comparación guardada del grupo de compiladores del 2026-11-20: tiempo 1/45, memoria 1/45. Bajo 1024 KB la admisión estricta solo usa tiempo: diez primeros o 15% superior, con empates compartidos y corte porcentual redondeado hacia arriba. No hay una meta separada del lenguaje: su puesto de tiempo satisface la regla común, sin marcador. El registro optimizado documentado antes #11324791 era 0.109 s / 476 KB; es un par histórico distinto, no la medición actual de este fuente. Las bases didácticas permanecen intactas.

- `2065_constructive_optimized.java`: 0.093 s / 364 KB; base didáctica conservada `2065_constructive.java`: 0.109 s / 1648 KB.

Go y Rust emiten la misma construcción con n−k+1 ceros seguidos de 1, −1, 2, −2 y así hasta completar n valores. Go formatea el resultado en un búfer fijo para n ≤ 500 y accede directamente a los descriptores de entrada y salida estándar. Rust usa un búfer de salida acotado. Ninguna versión construye un vector intermedio de enteros ni una lista de cadenas formateadas.

La base C++ basta: puesto guardado de tiempo 1/36 y 112 KB. Python base también cubre el conjunto rápido:456 KB excluyen memoria; seis rivales exactamente CPython 3.12 seleccionan el tercero #10944109 (0.078 s /716 KB), con límite 0.093 s; sus 0.078 s cumplen. Esta comparación obligatoria de grupo pequeño, no el puesto ordinario de la familia, es el fundamento. Java simple #11325630 (0.109 s /1648 KB) falla: tiempo 12/45 y memoria 32/45. Su variante distinta #11327446 (0.093 s /364 KB) cumple solo por tiempo 1/45. Se reutilizan bases adecuadas sin copias; Java básico permanece didáctico.

## Notas por lenguaje

La comparación del 18 de noviembre de 2026 es histórica. Se aplican los [criterios comunes](../../RATING_CRITERIA.md): diez primeros O 15% superior para todas las métricas exigidas/todas las familias; bajo 1024 KB solo tiempo. Con 1–10 rivales del compilador exacto se sustituyen puestos por referencia min(3,count), margen 15% y al menos un tick mostrado para tiempo; se toma el mayor límite, no la suma. Se excluyen resultados AJENOS inferiores a 0.015 s antes de seleccionar grupos; solo NUESTRO tiempo se limita inferiormente a 0.015 s. Compiladores actuales primero; sin rivales se registra recurso al mismo lenguaje histórico. No rigen metas separadas de primer puesto ni admisión por mejora 30%. Se conservan medidas históricas y bases didácticas.

Go carece de rivales actuales y recurre a dos envíos Go 1.3: ranking ordinario, no referencia exacta Go 1.14. La base 1056 KB cumple top 10 con tiempo 3/3 y memoria 1/3; optimizado 316 KB cumple solo por tiempo 3/3. Rust no tiene rivales ni tras recurrir a otras versiones. Su base tiene aprobación cualitativa explícita vinculada a las fuentes frente a C++ base; ningún Rust recibe puesto numérico. Se conserva el marcador desconocido del optimizado Rust. Java/Python simples permanecen didácticos, sin marcadores de objetivos de optimización.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2065_constructive.cpp](2065_constructive.cpp) | G++ 13.2 x64 | constructive | O(n) | AC | 0.015 s | 112 KB | 11325631 |
| [2065_constructive.go](2065_constructive.go) | Go 1.14 x64 | constructive | O(n) | AC | 0.031 s | 1056 KB | 11294350 |
| [2065_constructive.java](2065_constructive.java) | Java 1.8 | constructive | O(n) | AC | 0.109 s | 1648 KB | 11325630 |
| [2065_constructive.py](2065_constructive.py) | Python 3.12 x64 | constructive | O(n) | AC | 0.078 s | 456 KB | 11294354 |
| [2065_constructive.rs](2065_constructive.rs) | Rust 1.75 x64 | constructive | O(n) | AC | 0.015 s | 260 KB | 11325632 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2065_constructive_optimized.go](2065_constructive_optimized.go) | Go 1.14 x64 | constructive | O(n) | AC | 0.031 s | 316 KB | 11311234 |
| [2065_constructive_optimized.rs](2065_constructive_optimized.rs) \* | Rust 1.75 x64 | constructive | O(n) | AC | 0.031 s | 176 KB | 11311148 |
| [2065_constructive_optimized.java](2065_constructive_optimized.java) | Java 1.8 | constructive | O(N) time; O(1) auxiliary space | AC | 0.093 s | 364 KB | 11327446 |

\* Accepted. Rust optimizado tiene clasificación numérica desconocida: no hay rivales ni tras recurrir a otras versiones. Esto solo no añade ni elimina su marcador. Rust sencillo sin cambios cubre el lenguaje por revisión cualitativa explícita frente a C++, sin puesto numérico. Las bases didácticas no son objetivos de optimización.

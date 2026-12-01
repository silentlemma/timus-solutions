# 1788. Sobre la utilidad de los paraguas

[Timus 1788](https://acm.timus.ru/problem.aspx?space=1&num=1788) · dificultad 162 · greedy

Problema original de Sofia Tekhazheva (preparado por Denis Dublennykh), del Concurso Regional por Equipos de Programación de los Urales 2010.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

n chicas sin paraguas y m chicos con paraguas salen de una fiesta bajo
la lluvia. Cada chico puede acompañar a una chica bajo su paraguas. Una
chica que se moja se disgusta en gᵢ. Un chico que no acompaña a nadie
se disgusta en bⱼ·k, donde k es el número de chicos que sí acompañan a
una chica. Las chicas y chicos en pareja no se disgustan. Hallar el
menor disgusto total.

Límite de tiempo: 1.0 segundo. Memoria: 64 MB.

## Entrada

Primera línea: enteros n, m (1≤n, m≤100). Segunda: exactamente n enteros g₁..gₙ. Tercera: exactamente m enteros b₁..bₘ. Cada coeficiente es un entero positivo entre 1 y 1000.

## Salida

El menor disgusto total.

## Evaluación

Exactamente un token entero no negativo canónico: el mínimo total único. Se ignoran espacios; valores/escrituras incorrectos, fracciones y tokens extra o ausentes fallan. Sin tolerancia numérica.

## Ejemplos

### Ejemplo 1

Entrada:

```
3 5
2 80 1
10 8 12 9 11
```

Salida:

```
41
```

## Solución

Fijar k parejas, 0≤k≤min(n, m). Si se protege una chica de menor g mientras otra de mayor g se moja, intercambiarlas no aumenta coste. Igual conviene elegir un chico de mayor b, pues cada chico no emparejado paga k·b. Seleccionar los k mayores coeficientes de cada grupo. Con k=0 la selección de chicos no importa y su coste es cero. Cualquier biyección entre grupos elegidos cuesta igual; no se imprime el emparejamiento.

Ordenar ambos grupos. Para cada k sumar los n−k menores g y k veces la suma de los m−k menores b, minimizando. Las bases y C++/Java optimizados recorren de nuevo los prefijos: ordenación más O(min(n, m)·(n+m)) sumas, acotado por O((n+m)²). Arreglos retenidos O(n+m); Python añade segmentos temporales y enteros/tokens, Rust base retiene String completo, con O(I) entrada física adicional. No hay cantidad cuadrática de elementos vivos simultáneos.

Cada candidato es como máximo 1000·(100−k)·(k+1)≤2550000, alcanzado con n=m=100, coeficientes 1000 y k=49 o 50. El óptimo es como máximo 99000: con n≤99 elegir k=0; con n=100 elegir k=m y dejar como máximo 99 chicas. Se alcanza con 100 chicas de g=1000 y un chico. Ambos límites caben en 32 bits con signo; los tipos mayores C++/Rust también son seguros.

El ejemplo propio sin ordenar tiene costes 83, 41, 55, 51 para k=0, 1, 2, 3: una pareja es óptima, no el máximo. Las comprobaciones independientes enumeran emparejamientos parciales reales en grupos pequeños y usan programación dinámica de selección sin ordenar en grupos mayores, sin asumir la conclusión voraz.

## Soluciones optimizadas

Se conservan las cinco bases y comentarios. C++ mantiene ordenación y sumas repetidas con scanf/printf: Accepted #11307198, 0.015 s /172 KB, frente a #11304222, 0.015 s /404 KB (57.43% menos memoria). Java conserva las sumas y usa analizador recargable de 4096 bytes en vez de Scanner: #11307199, 0.093 s /396 KB, frente a #11304227, 0.125 s /1852 KB (25.60% menos tiempo, 78.62% menos memoria). Son descripciones de medidas, no condiciones de admisión.

Rust conserva grupos ordenados y mantiene ambas sumas sin pareja. Inicia k=0 y best=sum(g); para k=1..min(n, m), resta girls[n−k] y boys[m−k], evaluando left_girls+k·left_boys. Elimina exactamente el siguiente coeficiente mayor y cubre todo k con O(1) por candidato. Total O(n log n+m log m+n+m) tiempo y O(n+m) arreglos. getchar/putchar de C y temporal decimal de 20 bytes evitan String completo de entrada/salida formateada. Accepted exacto #11325110, 0.046 s /72 KB, frente a #11304233, 0.046 s /232 KB; igual tiempo mostrado no prueba aceleración. Se admite por puesto numérico, no por porcentaje de memoria.

## Notas por lenguaje

Aplicar los [criterios comunes](../../RATING_CRITERIA.md): diez primeros O 15% para toda familia, solo tiempo bajo 1024 KB; con 1–10 rivales exactos, referencia escasa y mayor tolerancia relativa/de un tick. Los tiempos ajenos bajo 0.015 s se EXCLUYEN, no se elevan a 0.015. No hay meta separada de primer puesto o mejora 30%.

Caché C++: 62 rivales, ambas tiempo 1/63 pasan. Java: 44, optimizada 2/45 pasa; base falla tiempo 31/45 y memoria 34/45. Python: 25 rivales actuales de familia(13 CPython, 12 PyPy), su única fuente legible 9/26 pasa los diez primeros, sin duplicado optimizado. Go tiene UN rival exacto #9221298, 0.031 s /1060 KB; límites efectivos 0.046 s /1219 KB admiten 0.031 s /1100 KB en AMBAS métricas, aunque memoria 2/2.

Rust no tiene rival actual, pero ampliar al mismo lenguaje da tres: Rust 1.25, 1.45, 1.58. Ambas fuentes actuales tiempo 4/4 pasan por puesto, ignorando memoria bajo 1024 KB. La referencia relativa exacta escasa no corresponde a esa ampliación histórica. Admisión numérica, no desconocida ni excepción manual; no exige porcentaje de memoria o primer puesto. Los puestos son de caché, conservando cada par de ID/tiempo/memoria Accepted.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1788_greedy.cpp](1788_greedy.cpp) | G++ 13.2 x64 | greedy | O((n + m)^2) | AC | 0.015 s | 404 KB | 11304222 |
| [1788_greedy.go](1788_greedy.go) | Go 1.14 x64 | greedy | O((n + m)^2) | AC | 0.031 s | 1100 KB | 11289825 |
| [1788_greedy.java](1788_greedy.java) | Java 1.8 | greedy | O((n + m)^2) | AC | 0.125 s | 1852 KB | 11304227 |
| [1788_greedy.py](1788_greedy.py) | Python 3.12 x64 | greedy | O((n + m)^2) | AC | 0.093 s | 448 KB | 11304230 |
| [1788_greedy.rs](1788_greedy.rs) | Rust 1.75 x64 | greedy | O((n + m)^2) | AC | 0.046 s | 232 KB | 11304233 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1788_greedy_optimized.cpp](1788_greedy_optimized.cpp) | G++ 13.2 x64 | greedy | O((n + m)^2) | AC | 0.015 s | 172 KB | 11307198 |
| [1788_greedy_optimized.java](1788_greedy_optimized.java) | Java 1.8 | greedy | O((n + m)^2) | AC | 0.093 s | 396 KB | 11307199 |
| [1788_greedy_optimized.rs](1788_greedy_optimized.rs) | Rust 1.75 x64 | greedy | O(n log n+m log m) | AC | 0.046 s | 72 KB | 11325110 |

# 2005. La ruta permitida más corta entre cinco paradas

[Timus 2005](https://acm.timus.ru/problem.aspx?space=1&num=2005) · dificultad 94 · bruteforce

Problema original de Mikhail Rubinchik, preparado por Oleg Merkurev; Concurso Regional por Equipos de Programación de los Urales 2013.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Visitar cinco lugares exactamente una vez, empezando en 1 y terminando
en 5. El lugar 3 no puede ser la penúltima parada. Dadas todas las
distancias, hallar una ruta permitida de distancia total mínima y su
longitud. Se admite cualquier óptimo.

## Entrada

Una matriz entera de distancias de 5 por 5. Sus valores están entre 0 y
10000, la diagonal es cero, la matriz es simétrica y satisface la
desigualdad triangular `d[i][j]≤d[i][k]+d[k][j]`. Tiempo 0,5 segundos,
memoria 64 MB.

## Salida

En la primera línea, la distancia total mínima. En la segunda, los cinco
números de lugar en orden de visita, separados por espacios. Los empates
pueden resolverse libremente.

## Evaluación

Un comprobador verifica que la ruta está permitida, que la longitud
impresa es la suya y que es óptima; se acepta cualquier ruta óptima. Además,
exige dos líneas: un entero para la longitud y cinco para la ruta. Se aceptan
espacios alrededor y saltos de línea LF o CRLF.

## Ejemplos

```
0 3 6 1 9
3 0 3 2 6
6 3 0 5 3
1 2 5 0 8
9 6 3 8 0
```

```
15
1 4 3 2 5
```

La matriz propia procede de coordenadas sobre una línea [0,3,6,1,9], garantizando simetría, diagonal cero y desigualdad triangular. La ruta monótona sin restricción 1 4 2 3 5 cuesta 9, pero está prohibida al tener 3 penúltimo. La ruta legal mostrada 1 4 3 2 5 cuesta 1+5+3+6=15; todas las demás legales cuestan 19 y el óptimo es único.

## Solución

El punto 1 va primero y el 5 al final, así que solo varía el orden de
los puntos 2, 3 y 4: seis órdenes, de los que los dos con el 3 justo
antes del 5 están prohibidos. Se prueban los otros cuatro, se suman las
cuatro distancias de cada ruta y se queda la más corta. `O(1)`.

Detalles a tener en cuenta:

- la regla se refiere a la parada justo antes de la última;
- una ruta cuesta de 0 a 40 000, así que el mínimo empieza en «todavía
  ninguno», no en 0 ni en 10 000.

## Soluciones optimizadas

Ambos Python enumeran seis permutaciones y rechazan los dos finales prohibidos. El optimizado usa25 enteros planos en lugar de copias de filas, estado local en main y un bloque binario mediante os.write antes de os._exit(0). No sustituye bucles anidados inexistentes en la base Python actual.

Java elige el penúltimo vértice c con índices desde cero entre {1,3}, elige un a restante y obtiene b=6−a−c: exactamente las cuatro rutas legales. Usa matriz plana, E/S de bytes y solo el mejor coste y tres índices durante la búsqueda. Rust deriva el vértice restante de dos elegidos, lee una matriz fija de25 i64 y escribe dígitos mediante E/S de C. Cualquier ruta óptima empatada es válida.

Para cinco puntos el trabajo de búsqueda y el estado numérico son O(1). Es enumeración exhaustiva, no respuestas precalculadas para matrices concretas. Los runtimes y las mediciones del código exacto están en las tablas; C++ y Go legibles ya cubren sus lenguajes sin copias.

## Notas por lenguaje

C++, Go, Java y Rust sencillos prueban triples de índices intermedios y rechazan repeticiones y finales prohibidos. Ambos Python ya enumeran permutaciones; sus cambios de matriz/estado/E/S se describen arriba. Java optimizado elige primero el penúltimo índice legal y deriva el tercero, y Rust optimizado obtiene el restante a partir de dos. Java usa arreglo int plano y E/S de bytes; Rust un arreglo i64 fijo y getchar/putchar nativos, en vez del vector de números leídos y cadenas formateadas de la base. El coste máximo es 40000 y ya cabe en 32 bits; el acumulador más ancho Rust es seguro. Búsqueda y matrices numéricas tienen tamaño constante. Leer aún cuesta O(I) bytes, y Python/Rust sencillo pueden retener I bytes si el relleno de espacios no está acotado.

Las cinco familias usan los [criterios compartidos](../../RATING_CRITERIA.md): diez primeros o 15% superior ordinario, referencia/tolerancia de ticks prescritas con 1–10 rivales del compilador exacto y tiempo solo bajo 1024 KB. Se excluyen rivales más rápidos que 0.015 s antes de contar/elegir el grupo; solo nuestros tiempos menores se normalizan a 0.015 s. Se conservan versiones sencillas significativas junto a optimizadas distintas.

Los pares Python registran menos tiempo y más memoria. Estas observaciones no demuestran una aceleración general reproducible.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [2005_bruteforce.cpp](2005_bruteforce.cpp) | G++ 13.2 x64 | bruteforce | O(1) | AC | 0.015 s | 124 KB | 11303437 |
| [2005_bruteforce.go](2005_bruteforce.go) | Go 1.14 x64 | bruteforce | O(1) | AC | 0.031 s | 1104 KB | 11303440 |
| [2005_bruteforce.java](2005_bruteforce.java) | Java 1.8 | bruteforce | O(1) | AC | 0.125 s | 1616 KB | 11303442 |
| [2005_bruteforce.py](2005_bruteforce.py) | Python 3.12 x64 | bruteforce | O(1) | AC | 0.093 s | 432 KB | 11303445 |
| [2005_bruteforce.rs](2005_bruteforce.rs) | Rust 1.75 x64 | bruteforce | O(1) | AC | 0.031 s | 236 KB | 11303446 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [2005_bruteforce_optimized.java](2005_bruteforce_optimized.java) | Java 1.8 | bruteforce | O(1) | AC | 0.078 s | 360 KB | 11327443 |
| [2005_bruteforce_optimized.py](2005_bruteforce_optimized.py) | Python 3.12 x64 | bruteforce | O(1), fixed five points | AC | 0.062 s | 764 KB | 11336034 |
| [2005_bruteforce_optimized.rs](2005_bruteforce_optimized.rs) | Rust 1.75 x64 | bruteforce | O(1), fixed five points | AC | 0.015 s | 48 KB | 11325508 |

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
impresa es la suya y que es óptima; se acepta cualquier ruta óptima.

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

`2005_bruteforce.py` y `2005_bruteforce_optimized.py` usan ambos itertools.permutations para los seis órdenes de los tres puntos intermedios, descartando los dos finales prohibidos. El optimizado no reemplaza bucles Python de enumeración: ese contraste no describe la base actual. Cambia a una lista plana de 25 enteros sin cinco copias de filas, entrada binaria y un bloque binario de salida, con estado de búsqueda local a main en vez de variables de módulo. Llama a os._exit(0) antes de retornar main. Ambos suman las mismas cuatro rutas; se acepta cualquier empate óptimo. La búsqueda y almacenamiento numérico son O(1) para cinco puntos fijos, sin tabla de respuestas por entrada. Se conserva la base.

Accepted exacto Python 3.12 x64 #11327537: 0.078 s / 732 KB. La comparación guardada el 20 de noviembre de 2026 da tiempo 7/50 y memoria 43/50. Bajo 1024 KB solo se exige tiempo: el puesto 7 cumple la regla compartida de los diez primeros o el 15% superior y la fila correctamente no tiene asterisco. El anterior #11325492 en PyPy 3.10 x64 (0.109 s / 212 KB) es un par histórico distinto, no la medición actual de este fuente. Se conservan las bases.

- `2005_bruteforce_optimized.py`: 0.078 s / 732 KB; base didáctica conservada `2005_bruteforce.py`: 0.093 s / 432 KB.

`2005_bruteforce_optimized.java`. Java sigue enumerando todas las rutas permitidas entre cinco puntos. Elige el penúltimo vértice c, con índices desde cero, en {1,3}, luego cualquiera de los otros dos como a; el vértice intermedio restante es b=6-a-c. Genera exactamente las cuatro rutas legales sin filtrar 27 ternas. Una matriz plana de 25 int sustituye los arreglos anidados; durante la búsqueda conserva solo el coste ganador y tres índices, y crea un único arreglo de resultado al final. Entrada y salida de bytes sustituyen el análisis y formato generales. Cualquier testigo óptimo empatado es válido. Tiempo y espacio O(1) para estos cinco puntos fijos.

Accepted exacto Java 1.8 #11327443: 0.078 s / 360 KB. La comparación guardada el 20 de noviembre de 2026 da tiempo 1/170 y memoria 3/170. Bajo 1024 KB solo se exige tiempo: el puesto 1 cumple la regla compartida y la fila correctamente no tiene asterisco, sin meta separada de primer puesto. El anterior #11324781 (0.125 s / 496 KB) es un par histórico distinto, no la medición actual de este fuente. Se conservan las bases.

- `2005_bruteforce_optimized.java`: 0.078 s / 360 KB; base didáctica conservada `2005_bruteforce.java`: 0.125 s / 1616 KB.

`2005_bruteforce_optimized.rs`. Mantiene rutas exhaustivas de cinco puntos, lee directamente a 25 i64 y deriva tercer vértice intermedio 6-a-b. Elimina tercer bucle redundante y vector de entrada. Emite los cinco vértices sin cadenas formateadas. Conserva cuatro rutas legales y orden de empates, con aritmética exacta más ancha. Tiempo y espacio constantes.

Frente a `2005_bruteforce.rs`: tiempo 0.031 s → 0.015 s; memoria 236 KB → 48 KB.

## Notas por lenguaje

C++, Go, Java y Rust sencillos prueban triples de índices intermedios y rechazan repeticiones y finales prohibidos. Ambos Python ya enumeran permutaciones; sus cambios de matriz/estado/E/S se describen arriba. Java optimizado elige primero el penúltimo índice legal y deriva el tercero, y Rust optimizado obtiene el restante a partir de dos. Java usa arreglo int plano y E/S de bytes; Rust un arreglo i64 fijo y getchar/putchar nativos, en vez del vector de números leídos y cadenas formateadas de la base. El coste máximo es 40000 y ya cabe en 32 bits; el acumulador más ancho Rust es seguro. Búsqueda y matrices numéricas tienen tamaño constante. Leer aún cuesta O(I) bytes, y Python/Rust sencillo pueden retener I bytes si el relleno de espacios no está acotado.

Rust #11325508 (0.015 s / 48 KB) tiene una aprobación numérica conocida: puesto temporal 1/3, sin comparar memoria bajo 1024 KB. Se registra expresamente la alternativa entre compiladores del mismo lenguaje: no hay rivales en compiladores actuales, dos elegibles usan Rust 1.25 y Rust 1.45 x64 y se excluye otro inferior a 0.015 s. Ningún rival del Rust 1.75 exacto activa la muestra pequeña; se usa puesto ordinario. El par sencillo 0.031 s / 236 KB describe una diferencia, no una regla independiente de admisión por mejora. Las bases C++ y Go también cubren el conjunto rápido sin copias.

Las discusiones anteriores citaron la instantánea del 18 de noviembre de 2026. Los puestos actuales Python/Java indicados arriba están ligados a sus propios Accepted identificados; los puestos adicionales antiguos sin soporte no describen esos archivos. Se conservan por separado los pares históricos identificados Java/PyPy.

Las cinco familias usan los [criterios compartidos](../../RATING_CRITERIA.md): diez primeros o 15% superior ordinario, referencia/tolerancia de ticks prescritas con 1–10 rivales del compilador exacto y tiempo solo bajo 1024 KB. No hay requisito separado de primer puesto ni regla de mejora del 30%. Se excluyen rivales más rápidos que 0.015 s antes de contar/elegir el grupo; solo nuestros tiempos menores se normalizan a 0.015 s. Se conservan versiones sencillas significativas junto a optimizadas distintas.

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
| [2005_bruteforce_optimized.py](2005_bruteforce_optimized.py) | Python 3.12 x64 | bruteforce | O(1), fixed five points | AC | 0.078 s | 732 KB | 11327537 |
| [2005_bruteforce_optimized.rs](2005_bruteforce_optimized.rs) | Rust 1.75 x64 | bruteforce | O(1), fixed five points | AC | 0.015 s | 48 KB | 11325508 |

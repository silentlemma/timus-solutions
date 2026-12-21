# 1588. Longitud total de las carreteras que unen ciudades alineadas

[Timus 1588](https://acm.timus.ru/problem.aspx?space=1&num=1588) · dificultad 327 · geometry

Problema original de Andrey Demidov, de la subregión oriental del NEERC del ACM ICPC 2007–2008, Ekaterimburgo, 27 de octubre de 2007.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Hay n ciudades distintas (1 ≤ n ≤ 300) en puntos enteros con
coordenadas de 0 a 10000. Cada dos ciudades se unen por una carretera
recta, y una carretera sirve a todas las ciudades de su recta. Hay que
hallar la longitud total de las carreteras, redondeada a un número
entero de millas.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

La primera línea contiene el entero n (1 ≤ n ≤ 300). Cada una de las n líneas siguientes contiene dos enteros xᵢ e yᵢ separados por un espacio (0 ≤ xᵢ, yᵢ ≤ 10000). Todos los pares de coordenadas son distintos.

## Salida

La longitud total, redondeada.

## Evaluación

Las pruebas comparan toda la salida quitando solo blancos finales. Emita un entero decimal, la longitud total redondeada al entero más cercano. Blancos iniciales, texto interno alterado y tokens extra siguen significativos. Sume carreteras completas antes de redondear; ciudades colineales definen una sola carretera entre extremos.

## Ejemplos

### Ejemplo 1

Entrada:

```
4
0 0
3 0
6 0
3 4
```

Salida:

```
20
```

## Solución

Cada recta con dos o más ciudades lleva una carretera, de su primera
ciudad a la última. Desde la ciudad i, cada otra ciudad está en alguna
dirección reducida (dx/g, dy/g), con g = mcd(dx, dy), a g pasos. La
ciudad i es un extremo de la carretera en una dirección exactamente
cuando no hay ninguna ciudad en la dirección opuesta, y entonces la
carretera mide g·|(dx/g, dy/g)| para la ciudad más lejana en esa
dirección. Al sumar sobre todas las ciudades cada carretera aparece dos
veces, una desde cada extremo, así que la suma se divide entre dos. Con
las direcciones en una tabla hash el trabajo esperado es `O(n²)`; C++ usa un mapa ordenado con trabajo `O(n² log n)`; Java ordena direcciones por ancla, con las condiciones indicadas abajo.

Los resultados se contrastaron con agrupar explícitamente las ciudades
de la recta de cada par.

Detalles a tener en cuenta:

- tres o más ciudades colineales forman una carretera, no una por par: en ejemplo 1 las horizontales (0,0), (3,0), (6,0) forman una de longitud 6;
- las direcciones deben reducirse por el mcd, o ciudades de una misma
  recta a distinto número de pasos parecen carreteras distintas;
- la suma se divide entre dos antes de redondear.
- las ciudades en varias rectas que pasan por un punto también crean
  carreteras entre esas rectas; hay que contarlas (prueba generada `gen3`).

Cada ancla guarda como máximo n−1 direcciones, que se descartan/reutilizan: puntos/direcciones ocupan O(n), no O(n²). Python y ambos Rust conservan además O(I) entrada, total O(n+I); otros leen tokens acotados en flujo. Para V=10000 fijo, gcd está acotado; explicitar V añade O(n² log V). Go/Python/Rust sencillos y Go optimizado usan hash: esperado O(n²), peor caso conservador O(n³) por colisiones. C++ ordenado cuesta O(n² log n); Rust optimizado ordena direcciones en O(n² log n). Java ordena long por ancla: usual O(n² log n), cota peor conservadora O(n³) para quicksort Java 8. La [documentación Arrays Java 8](https://docs.oracle.com/javase/8/docs/api/java/util/Arrays.html#sort-long:A-int-int-) describe dual-pivot quicksort, sin promesa universal de peor caso n log n. La tabla explicita estas condiciones.

**Límite de redondeo.** Las siete versiones usan binary64. Incluso la suma compensada puede confundir un total apenas inferior al umbral de media milla con el propio umbral. Tomemos (0, 1) y las trece ciudades (d, 0) con d en D = {6, 200, 1, 9621, 9465, 9469, 9623, 9471, 9617, 9466, 9619, 9467, 9622}. La carretera horizontal y las trece oblicuas suman 9622 + Σ√(d² + 1) ≈ 105269,499999999999577 millas. El entero más cercano es 105269, pero el cálculo en coma flotante puede imprimir 105270. Las soluciones conservan esta limitación de precisión. El verificador sigue exigiendo el entero correcto.

## Soluciones optimizadas

Se ordenan las ciudades lexicográficamente y cada carretera se cuenta solo desde su primera ciudad. Desde una ciudad, ambos sentidos de una dirección reducida comparten clave. Si el grupo contiene una ciudad anterior, se omite. En caso contrario la ciudad más lejana determina la longitud. Go reutiliza una tabla hash y Rust un vector que ordena. Ambas versiones usan suma compensada antes de redondear el total.

Estas diferencias se observan al comparar los registros de las tablas con las versiones básicas. Un solo intervalo del reloj no demuestra una aceleración reproducible.

- **Go** — menos tiempo, menos memoria.
- **Rust** — mismo tiempo, menos memoria.

## Notas por lenguaje

Go agrupa las direcciones con una tabla hash y cada consulta cuesta tiempo constante en promedio. Rust las ordena en O(n log n) por punto de origen. Ambos usan O(n) de espacio auxiliar.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1588_geometry.cpp](1588_geometry.cpp) | G++ 13.2 x64 | geometry | O(n² log n) | AC | 0.031 s | 240 KB | 11287971 |
| [1588_geometry.go](1588_geometry.go) | Go 1.14 x64 | geometry | O(n²) expected; O(n³) worst | AC | 0.046 s | 6288 KB | 11287972 |
| [1588_geometry.java](1588_geometry.java) | Java 1.8 | geometry | O(n² log n) usual; O(n³) worst | AC | 0.171 s | 1344 KB | 11287979 |
| [1588_geometry.py](1588_geometry.py) | Python 3.12 x64 | geometry | O(n²) expected; O(n³) worst | AC | 0.187 s | 572 KB | 11287976 |
| [1588_geometry.rs](1588_geometry.rs) | Rust 1.75 x64 | geometry | O(n²) expected; O(n³) worst | AC | 0.031 s | 452 KB | 11287980 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1588_geometry_optimized.go](1588_geometry_optimized.go) | Go 1.14 x64 | geometry | O(n²) expected; O(n³) worst | AC | 0.031 s | 1016 KB | 11344295 |
| [1588_geometry_optimized.rs](1588_geometry_optimized.rs) | Rust 1.75 x64 | geometry | O(n² log n) | AC | 0.031 s | 232 KB | 11344296 |

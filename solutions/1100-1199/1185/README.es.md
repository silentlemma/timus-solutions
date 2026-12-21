# 1185. La muralla más corta a una distancia dada de un castillo poligonal

[Timus 1185](https://acm.timus.ru/problem.aspx?space=1&num=1185) · dificultad 301 · geometry

Problema original de Sergey Volchenkov y Roman Elizarov, del concurso regional ACM ICPC del noreste de Europa 2001–2002.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un castillo es un polígono simple con `3 ≤ N ≤ 1000` vértices enteros
dados en sentido horario. Hay que hallar la longitud de la muralla cerrada
más corta a su alrededor que nunca se acerque al castillo a menos de `L`
pies, redondeada a pies enteros.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

La primera línea contiene dos enteros, el número de vértices N (3 ≤ N ≤ 1000) y la distancia mínima L en pies (1 ≤ L ≤ 1000). Cada una de las N líneas siguientes contiene dos coordenadas enteras x e y en pies separadas por un espacio (−10000 ≤ x, y ≤ 10000). Los vértices son distintos y se dan en sentido horario. Los lados solo se cortan en los extremos comunes de lados adyacentes.

## Salida

La longitud en pies, con un error de a lo sumo 8 pulgadas.

## Evaluación

El verificador exige un entero a no más de 8 pulgadas (2/3 de pie) del perímetro de la envolvente más 2πL sin redondear. Acota la longitud con raíces cuadradas enteras a escala y la fórmula de Machin para π, refinando cuando hace falta. En el ejemplo la longitud es 28 + 4π ≈ 40,566 pies. Se admiten tanto 40 como 41. Los programas dan el entero más cercano.

## Ejemplos

### Ejemplo 1

Entrada:

```
5 2
0 0
0 6
8 6
4 3
8 0
```

Salida:

```
41
```

## Solución

Toda muralla válida encierra el disco de radio L alrededor de cada punto del castillo. De lo contrario, el segmento hasta un punto exterior situado a menos de L cruzaría la muralla demasiado cerca del castillo. Por clausura se incluye también la circunferencia. La envolvente convexa de los discos es la del castillo expandida por el mismo disco. Una combinación convexa de desplazamientos sigue en el disco y, a la inversa, se puede aplicar el mismo desplazamiento a todos los puntos.

Tomar la envolvente convexa de una muralla cerrada no aumenta su longitud. En cada dirección su proyección recorre al menos dos veces la anchura, mientras que la frontera convexa recorre exactamente el doble. Integrar entre 0 y π da el doble de la longitud porque cada unidad de arco aporta la integral del valor absoluto del coseno, que vale 2. Esto también demuestra la monotonía del perímetro por inclusión entre conjuntos convexos. El perímetro de la envolvente expandida es por tanto una cota inferior. Su frontera cumple la separación y alcanza la cota. Los tramos rectos miden lo mismo que los lados de la envolvente y los arcos de radio L giran los ángulos exteriores, una vuelta completa en total. El resultado es el perímetro de la envolvente más `2πL`.

La envolvente sale de la cadena monótona de Andrew: se ordenan los
puntos, se construyen la cadena inferior y la superior y se descartan los
puntos que no giran a la izquierda, incluidos los colineales. Redondear
al pie más cercano deja un error de a lo sumo 6 pulgadas. `O(N log N)`.

Los puntos y la envolvente ocupan O(N), más O(I) al retener I bytes de entrada. La lectura y la ordenación por comparación tardan O(I + N log N) con estas salvedades. Python construye primero un conjunto de tuplas en tiempo esperado O(N), hasta O(N²) ante colisiones patológicas. En Java optimizado se sustituye N log N por el coste S(N) de ordenar el arreglo de primitivos.

Detalles a tener en cuenta:

- el castillo no tiene por qué ser convexo, así que su propio perímetro es
  demasiado largo; las entrantes quedan cubiertas por lados de la
  envolvente, como en el ejemplo;
- los vértices en medio de un lado recto no deben romper la envolvente,
  por eso se descartan los puntos colineales;
- la respuesta se redondea, no se trunca.

Las respuestas se compararon con una solución escrita aparte en 200
castillos aleatorios y en todas las pruebas.

## Soluciones optimizadas

La cadena monótona requiere puntos en orden lexicográfico. Go suma 10000 a cada coordenada y usa dos campos de 15 bits con x en el superior. Java guarda x con signo en la parte alta de un long e invierte el bit de signo de y en la baja para ordenar bien los empates. Las claves compactas evitan objetos por punto. La ordenación primitiva de Java 8 suele costar O(N log N), con cota conservadora O(N²).

Estas diferencias se observan al comparar los registros de las tablas con las versiones básicas. Un solo intervalo del reloj no demuestra una aceleración reproducible.

- **Go** — mismo tiempo, menos memoria.
- **Java** — menos tiempo, menos memoria.
- **Rust** — menos tiempo, menos memoria.

## Notas por lenguaje

Rust básico lee toda la entrada en una cadena, ordena de forma estable y construye las cadenas por separado. Rust optimizado usa lectura nativa en bloques de 4096 bytes, sort_unstable y un solo vector con capacidad reservada para ambas cadenas. Go optimizado también lee bloques de 4096 bytes. Se calculan productos cruzados enteros y se redondea solo tras añadir 2πL al perímetro.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1185_geometry.cpp](1185_geometry.cpp) | G++ 13.2 x64 | geometry | O(N log N) | AC | 0.015 s | 236 KB | 11283368 |
| [1185_geometry.go](1185_geometry.go) | Go 1.14 x64 | geometry | O(N log N) | AC | 0.031 s | 1204 KB | 11283369 |
| [1185_geometry.java](1185_geometry.java) | Java 1.8 | geometry | O(N log N) | AC | 0.140 s | 3144 KB | 11283377 |
| [1185_geometry.py](1185_geometry.py) | Python 3.12 x64 | geometry | O(N log N) expected, O(N²) worst | AC | 0.078 s | 752 KB | 11283372 |
| [1185_geometry.rs](1185_geometry.rs) | Rust 1.75 x64 | geometry | O(N log N) | AC | 0.031 s | 264 KB | 11283379 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1185_geometry_optimized.go](1185_geometry_optimized.go) | Go 1.14 x64 | geometry | O(N log N) | AC | 0.031 s | 804 KB | 11344007 |
| [1185_geometry_optimized.java](1185_geometry_optimized.java) | Java 1.8 | geometry | O(N+S(N)) | AC | 0.109 s | 556 KB | 11325011 |
| [1185_geometry_implementation_parsing_optimized.rs](1185_geometry_implementation_parsing_optimized.rs) | Rust 1.75 x64 | geometry, implementation, parsing | O(N log N) | AC | 0.015 s | 124 KB | 11329170 |

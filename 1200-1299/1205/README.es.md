# 1205. La forma más rápida de cruzar la ciudad a pie y en metro

[Timus 1205](https://acm.timus.ru/problem.aspx?space=1&num=1205) · dificultad 234 · graphs

Problema original de Alexander Klepinin, del Concurso por Equipos de la Universidad Estatal de los Urales, marzo de 2002.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Se puede caminar a cualquier sitio a una velocidad o ir en metro a una
velocidad no menor, entre `2 ≤ N ≤ 200` estaciones unidas por hasta 400
tramos rectos de doble sentido; solo se sube, se baja y se cambia de
tren en las estaciones, sin coste de tiempo. Hay que hallar el camino
más rápido del punto A al punto B y las estaciones por las que pasa.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

Las velocidades reales cumplen 0.5 ≤ velocidad andando ≤ velocidad de metro ≤ 10000. Sigue el entero N, 2 ≤ N ≤ 200, y N pares de coordenadas para estaciones 1..N. Cada conexión no dirigida se enumera una vez como dos números; hay hasta 400, terminadas por 0 0. Los dos pares finales son A y B.

## Salida

El menor tiempo, con precisión `10⁻⁶`, y luego el número de estaciones
de la ruta seguido de las estaciones en el orden en que se visitan.

## Evaluación

El comprobador lee tokens, valida cantidad e índices de estaciones, recalcula el tiempo de ruta y compara el tiempo impreso y el óptimo de referencia con tolerancia 10⁻⁶·max(1, tiempo de referencia). Usa metro entre estaciones enlazadas y marcha en otros segmentos. Admite otra ruta óptima; el óptimo procede de la salida de referencia, no de igualdad literal de rutas.

- `1205_graphs_optimized.java` (Java 1.8): 13 pruebas del repositorio; 77 comparaciones adicionales de fuente exacta.

- `1205_graphs_optimized.py` (PyPy 3.10 x64): 13 pruebas del repositorio.

- `1205_graphs_optimized.rs` (Rust 1.75 x64): 13 pruebas del repositorio; 77 comparaciones adicionales de fuente exacta.

## Ejemplos

### Ejemplo 1

Entrada:

```
2 8
4
0 0
4 0
6 0
14 0
1 2
3 4
0 0
-1 0
15 0
```

Salida:

```
3.5000000
4 1 2 3 4
```

## Solución

Se forma un grafo completo sobre las estaciones, A y B: entre dos puntos
cualesquiera el coste es el tiempo a pie, salvo entre estaciones unidas,
donde es el tiempo en tren; por la misma recta el tren nunca es más
lento. El algoritmo de Dijkstra sobre este grafo denso de `N + 2` nodos,
eligiendo el siguiente nodo con un recorrido lineal, da el menor tiempo,
y los predecesores dan la ruta; sus estaciones son la ruta sin A ni B.
`O(N²)`.

Detalles a tener en cuenta:

- la ruta puede estar vacía: con velocidades iguales, o cuando el metro
  no ayuda, la respuesta es ir a pie en línea recta e imprimir `0`
  estaciones;
- caminar entre dos estaciones está permitido y puede formar parte de la
  mejor ruta, por ejemplo para cambiar a una línea cercana;
- la lista de tramos puede estar vacía, con `0 0` justo después de las
  estaciones.

Las rutas se compararon con una solución escrita aparte en 200 ciudades
aleatorias y en todas las pruebas, con el verificador en ambos sentidos.

## Soluciones optimizadas

Todas las bases guardan pertenencia booleana a enlaces de metro, no una matriz real de tiempos, y calculan hypot al relajar. C++ ya empaqueta filas vector<bool>; Go/Java/Rust usan arreglos booleanos y Python listas de referencias booleanas. Dijkstra denso tarda O(N²) y ocupa O(N²) de adyacencia; Python/Rust guardan además O(I) de entrada para I bytes. Las alternativas compactas conservan el grafo geométrico implícito y predecesores, empaquetando enlaces en palabras o enteros. Por desigualdad triangular se omiten estaciones sin aristas de metro. Los costes no negativos justifican Dijkstra; con velocidades iguales, sin enlaces o extremos iguales se puede caminar directo.

Sea K el número de vértices activos incluidos A/B. Java asigna e inicializa (N+2)·ceil((N+2)/64) palabras antes de retornos tempranos. Con W = ceil((N+2)/64), tiempo O(N+M+NW+K²), espacio O(NW+N), no solo O(N+M+K²) con pocas estaciones activas. Rust reserva C = 202 puntos y C·ceil(C/64) palabras: trabajo O(N+M+C·ceil(C/64)+K²) y estado de capacidad máxima. Los desplazamientos/OR de enteros largos Python no son constantes para N creciente; con Wp palabras por fila, tiempo acotado O(N+(M+K²)Wp) y espacio O(NWp+N). N ≤ 200 implica pocas palabras. Analizar tokens numéricos añade trabajo según bytes de entrada; estas cotas describen grafo y recorridos.

- `1205_graphs_optimized.java`: 0.093 s / 712 KB; base `1205_graphs.java`: 0.125 s / 1416 KB; cambio respecto a la base: tiempo -25.6%, memoria -49.7%.
- `1205_graphs_optimized.py`: 0.265 s / 636 KB; base `1205_graphs.py`: 0.062 s / 1012 KB; cambio respecto a la base: tiempo +327.4%, memoria -37.2%.
- `1205_graphs_optimized.rs`: 0.015 s / 208 KB; base `1205_graphs.rs`: 0.046 s / 344 KB; cambio respecto a la base: tiempo -67.4%, memoria -39.5%.

## Notas por lenguaje

Rigen los [criterios compartidos](../../RATING_CRITERIA.md) y la caché de fuentes exactas. Cumplen las cinco bases y Java/Rust optimizados. La cobertura rápida Python procede de CPython sencillo #11283591, 0.062 s / 1012 KB, no de PyPy optimizado #11309737, 0.265 s / 636 KB. Este se conserva como alternativa histórica distinta de ahorro de memoria, fallando tiempo y con marca. Bajo 1024 KB solo cuenta tiempo; Go y Java base necesitan ambas métricas. Go/Rust usan referencias exactas de muestras pequeñas aplicables. No hay primer puesto, mejora del 30%, corte por ID o admisión por muestra vacía separados. Todos los archivos y pares Accepted permanecen.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1205_graphs.cpp](1205_graphs.cpp) | G++ 13.2 x64 | graphs | O(N²) | AC | 0.015 s | 256 KB | 11283587 |
| [1205_graphs.go](1205_graphs.go) | Go 1.14 x64 | graphs | O(N²) | AC | 0.031 s | 1208 KB | 11283588 |
| [1205_graphs.java](1205_graphs.java) | Java 1.8 | graphs | O(N²) | AC | 0.125 s | 1416 KB | 11283593 |
| [1205_graphs.py](1205_graphs.py) | Python 3.12 x64 | graphs | O(N²) | AC | 0.062 s | 1012 KB | 11283591 |
| [1205_graphs.rs](1205_graphs.rs) | Rust 1.75 x64 | graphs | O(N²) | AC | 0.046 s | 344 KB | 11283594 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1205_graphs_optimized.java](1205_graphs_optimized.java) | Java 1.8 | graphs | O(N+M+NW+K²); W=ceil((N+2)/64) | AC | 0.093 s | 712 KB | 11309389 |
| [1205_graphs_optimized.py](1205_graphs_optimized.py) \* | PyPy 3.10 x64 | graphs | O(N+(M+K²)Wp); Wp=bigint limbs per row | AC | 0.265 s | 636 KB | 11309737 |
| [1205_graphs_optimized.rs](1205_graphs_optimized.rs) | Rust 1.75 x64 | graphs | O(N+M+C·ceil(C/64)+K²); C=202 | AC | 0.015 s | 208 KB | 11309390 |

\* PyPy alternativo con 0.265 s falla el umbral temporal actual; CPython sencillo con 0.062 s aporta cobertura rápida Python.

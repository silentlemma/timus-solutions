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

La primera línea contiene dos velocidades reales, 0,5 ≤ velocidad a pie ≤ velocidad del metro ≤ 10000. La segunda contiene el entero N (2 ≤ N ≤ 200). Cada una de las N líneas siguientes da un par de coordenadas reales de las estaciones 1 a N en orden. Siguen hasta 400 conexiones bidireccionales distintas como pares de números de estación, terminadas por 0 0. Las dos últimas líneas dan los pares de coordenadas reales de A y B respectivamente.

## Salida

En la primera línea imprime el tiempo mínimo con precisión de 10⁻⁶. En la segunda imprime el número de estaciones seguido de sus identificadores en orden de visita.

## Evaluación

El comprobador lee tokens, valida cantidad e índices de estaciones, recalcula el tiempo de ruta y compara el tiempo impreso y el óptimo de referencia con tolerancia 10⁻⁶·max(1, tiempo de referencia). Usa metro entre estaciones enlazadas y marcha en otros segmentos. Admite otra ruta óptima; el óptimo procede de la salida de referencia, no de igualdad literal de rutas.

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

Nos detenemos al elegir B como el vértice pendiente más cercano. Los pesos no negativos hacen que su tiempo ya sea definitivo. Así evitamos calcular sumas innecesarias entre estaciones lejanas después de llegar a B.

## Soluciones optimizadas

Todas las bases guardan pertenencia booleana a enlaces de metro, no una matriz real de tiempos, y calculan hypot al relajar. C++ ya empaqueta filas vector<bool>; Go/Java/Rust usan arreglos booleanos y Python listas de referencias booleanas. Dijkstra denso tarda O(N²) y ocupa O(N²) de adyacencia; Python/Rust guardan además O(I) de entrada para I bytes. Las alternativas compactas conservan el grafo geométrico implícito y predecesores, empaquetando enlaces en palabras o enteros. Por desigualdad triangular se omiten estaciones sin aristas de metro. Los costes no negativos justifican Dijkstra; con velocidades iguales, sin enlaces o extremos iguales se puede caminar directo.

Con N estaciones, M enlaces, K vértices activos y W = ceil((N+2)/64), Java requiere O(N+M+NW+K²) tiempo y O(NW+N) palabras. Para C = 202, Rust necesita O(N+M+C·ceil(C/64)+K²) tiempo y O(C·ceil(C/64)+C) palabras. Se añade el coste de lectura.

## Notas por lenguaje

Java reserva el grafo compacto antes de las salidas anticipadas. Rust reserva 202 posiciones, incluidos los extremos, incluso para redes pequeñas. Ambos reconstruyen la ruta siguiendo los predecesores desde el destino.

Limitación de precisión aceptada. Los siete programas almacenan las coordenadas en binary64. El enunciado no acota las coordenadas. Para x = 2^53, x y x + 1 se redondean al mismo valor. Un trayecto en metro de longitud uno a velocidad 2 entre esos puntos puede dar un tiempo de cero en lugar de 0,5. Conservamos double y aceptamos esta limitación para coordenadas muy grandes. No se garantiza la precisión solicitada en todo el dominio matemático. El verificador local resta las coordenadas racionales antes de calcular cada longitud. Las pruebas incluyen el paso unitario aún representable de 2^53 − 1 a 2^53.

Dividimos las coordenadas entre ocho sin cambiar las velocidades. Todos los tiempos se dividen entre ocho y los caminos mínimos se conservan en aritmética exacta. Si F es el máximo valor finito de binary64, incluso la diagonal entre extremos opuestos a velocidad 0,5 tarda a lo sumo F√2/2 en estas unidades. Así Dijkstra tiene margen para acumular un óptimo representable. Antes de multiplicar el resultado por ocho lo limitamos a F/8 por si el redondeo lo elevó. El verificador aplica la escala a las componentes racionales exactas del tiempo antes de calcular la norma y usa la misma escala para comparar el tiempo de la ruta y la tolerancia.

Java y Rust igualaron los tiempos de sus respectivas versiones básicas y usaron menos memoria. Reducir el grafo activo ayuda especialmente cuando pocas estaciones tienen enlaces.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1205_graphs.cpp](1205_graphs.cpp) | G++ 13.2 x64 | graphs | O(N²) | AC | 0.015 s | 240 KB | 11342340 |
| [1205_graphs.go](1205_graphs.go) | Go 1.14 x64 | graphs | O(N²) | AC | 0.031 s | 1188 KB | 11342343 |
| [1205_graphs.java](1205_graphs.java) | Java 1.8 | graphs | O(N²) | AC | 0.093 s | 1444 KB | 11342349 |
| [1205_graphs.py](1205_graphs.py) | Python 3.12 x64 | graphs | O(N²) | AC | 0.078 s | 1108 KB | 11342341 |
| [1205_graphs.rs](1205_graphs.rs) | Rust 1.75 x64 | graphs | O(N²) | AC | 0.015 s | 332 KB | 11342346 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1205_graphs_optimized.java](1205_graphs_optimized.java) | Java 1.8 | graphs | O(N+M+NW+K²); W=ceil((N+2)/64) | AC | 0.093 s | 744 KB | 11342356 |
| [1205_graphs_optimized.rs](1205_graphs_optimized.rs) | Rust 1.75 x64 | graphs | O(N+M+C·ceil(C/64)+K²); C=202 | AC | 0.015 s | 228 KB | 11342333 |

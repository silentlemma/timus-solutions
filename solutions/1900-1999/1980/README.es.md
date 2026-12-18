# 1980. Exceso de velocidad mínimo y una ruta

[Timus 1980](https://acm.timus.ru/problem.aspx?space=1&num=1980) · dificultad 638 · binary_search, dijkstra

Problema original de Denis Dublennykh, del Campeonato de Programación Deportiva de los Urales 2013.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Cada carretera no dirigida tiene longitud `l` kilómetros y límite de
velocidad `s` kilómetros por hora. Un exceso común no negativo `S`
permite circular hasta `s+S` en cualquier carretera. Halle el menor
exceso que permita llegar del vértice 1 al `n` en como máximo `T` horas
y escriba los índices originales de una ruta correspondiente.

Límites: `2≤n≤10000`, `1≤m≤10000`, `1≤s≤300`, `1≤l≤1000` y entero
`1≤T≤10⁶`. Los extremos cumplen `1≤a<b≤n`. Se garantiza que el destino
es alcanzable; se manejan carreteras paralelas y componentes
irrelevantes. Tiempo: 1 segundo; memoria: 64 MB.

## Entrada

Todos los valores de entrada son enteros. Lea `n m`, luego `m` líneas `a
b s l` y finalmente `T`. Las carreteras se numeran de 1 a `m` por orden
de entrada.

## Salida

Escriba `S k` en la primera línea y los `k` índices de carretera por
orden de recorrido en la segunda. Se permite cualquier ruta óptima
válida.

## Evaluación

Un comprobador verifica que las carreteras impresas forman un camino de
1 a n y comprueba la optimalidad con error absoluto o relativo 10⁻⁶. Para
verificar el plazo, aumenta el exceso impreso según la tolerancia
numérica permitida; se acepta cualquier ruta así.

## Ejemplos

Entrada:

```
3 3
1 3 50 150
1 2 80 100
2 3 80 100
2
```

Salida:

```
20.000000 2
2 3
```

Entrada:

```
2 1
1 2 60 60
1
```

Salida:

```
0.000000 1
1
```

## Solución

Para un `S` fijo, el menor tiempo de una carretera es `l/(s+S)`. Todos
los pesos son positivos, por lo que Dijkstra decide si el destino puede
alcanzarse dentro de `T`. Ignore las entradas obsoletas del montículo y
termine al extraer el destino con su distancia actual. Descarte tiempos
candidatos mayores que `T`, pues las carreteras posteriores solo añaden
tiempo.

Al aumentar `S`, todos los tiempos disminuyen: la factibilidad es
monótona. Compruebe primero `S=0`; si es factible, el óptimo es cero. En
otro caso, busque entre el cero no factible y la cota factible `U=Σl/T`.
Cualquier ruta simple tiene longitud total como máximo `Σl`, y con
exceso `U` tarda estrictamente menos que `Σl/U=T`.

Mantenga factible el extremo superior y haga como máximo 60 bisecciones.
Python también termina cuando el ancho es como máximo `10⁻⁹
max(1,upper)`. Repita Dijkstra en la cota superior final. El predecesor
guarda el índice original de carretera, distinguiendo aristas paralelas.
Desde `n`, pase al otro extremo de cada carretera predecesora y luego
invierta la lista.

Cada prueba es correcta por el invariante de Dijkstra con pesos
positivos. La monotonía mantiene el óptimo dentro del intervalo. La
cadena final de predecesores certifica la factibilidad del extremo
superior, demostrando tanto el valor numérico como la ruta.

Antes de imprimir, añada `10⁻⁸ max(1,upper)` como pequeño margen
ascendente. Compensa errores de suma y formato y sigue muy por debajo
del error permitido. Un óptimo cero puede aparecer como un número
positivo muy pequeño. Una ruta simple contiene como máximo `n−1`
términos positivos, cuyo error acumulado en binary64 es mucho menor que
este margen. El error de parada de Python también es menor. Incluyendo
divisiones, el error relativo de hasta 9999 términos positivos es
inferior a `1,2·10⁻¹²`. Como `s≤300`, el margen reduce cada tiempo al
menos `3,3·10⁻¹¹` relativamente, superando el error de suma y de
formato.

Con `B≤62` ejecuciones de Dijkstra, incluidas la inicial y la
reconstrucción final, y entradas obsoletas en el montículo, el tiempo es
`O(B(n+m) log(n+m))` y la memoria `O(n+m)`. Las carreteras paralelas
pueden producir más de `n` entradas en la cola.

En el primer ejemplo, las carreteras 2 y 3 tardan `200/(80+20)=2`,
mientras que la carretera directa necesita `150/(50+20)>2`; el mínimo
exceso es 20. En el segundo, el límite original basta para llegar en una
hora y el óptimo es cero.

Trampas:

- El tiempo es longitud entre velocidad; aumentar la velocidad no resta
  un tiempo fijo.
- Compruebe el exceso cero antes de buscar.
- Conserve los índices de carretera, incluidas las paralelas, y
  escríbalos desde el inicio hasta el destino.
- El último punto medio puede no ser factible: repita la prueba del
  extremo superior.
- Use la cota factible y suficientes decimales; redondear hacia abajo
  puede invalidar una ruta ajustada.
- Con plazos exactos como el del test `case_010`, distinga la factibilidad
  exacta de una ruta de su aceptación: el comprobador aplica la tolerancia
  del exceso también a la ruta. Para un valor impreso `P`, usa `P+ε` si
  `P≤1−ε` y `P/(1−ε)` en otro caso, con `ε=10⁻⁶`.

## Notas por lenguaje

C++, Python y Rust usan montículos binarios de la biblioteca estándar.
Go sencillo usa container/heap; Go optimizado implementa sus propias
operaciones de subida y bajada sobre un slice de estados y reutiliza su
almacenamiento entre comprobaciones. Java almacena
la adyacencia y el montículo en arreglos primitivos reutilizados entre
pruebas. Cada coste de carretera se calcula una vez por prueba. Python
detiene bisecciones innecesarias según el ancho del intervalo. Todas las
versiones guardan los índices predecesores y añaden el pequeño margen
numérico ascendente.

## Soluciones optimizadas

La ruta de menor distancia y los límites de velocidad acotan el intervalo de búsqueda del incremento. Se reutilizan los recíprocos de las velocidades al calcular los tiempos y se descartan las rutas parciales que no pueden cumplir el plazo. Python usa A* en la prueba de viabilidad. La distancia mínima restante desde cada vértice, dividida por la mayor velocidad posible, da una cota inferior del tiempo restante. Si todos los límites de velocidad coinciden o la red es un árbol, basta con una ruta.

El envío 11318067 en Python tardó 0.14 s y usó 8452 KB. La versión sencilla tardó 0.359 s y usó 8004 KB.

El envío 11318076 en Go tardó 0.046 s y usó 2940 KB. La versión sencilla tardó 0.109 s y usó 8272 KB.

El envío 11318086 en Rust tardó 0.015 s y usó 756 KB. La versión sencilla tardó 0.046 s y usó 1940 KB.

Rust guarda los extremos, las longitudes y los enlaces de adyacencia en enteros de 16 bits. El grafo, las distancias y el montículo se reutilizan entre pruebas de viabilidad.

**Envíos de las versiones sencillas en Timus**

G++ 13.2 x64 №11322395 · Go 1.14 x64 №11322476 · Java 1.8 №11322462 · Python 3.12 x64 №11322482 · Rust 1.75 x64 №11322487.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1980_binary_search_dijkstra.cpp](1980_binary_search_dijkstra.cpp) | G++ 13.2 x64 | binary_search, dijkstra | O(B(n+m)log(n+m)) | AC | 0.031 s | 1052 KB | 11322395 |
| [1980_binary_search_dijkstra.go](1980_binary_search_dijkstra.go) | Go 1.14 x64 | binary_search, dijkstra | O(B(n+m)log(n+m)) | AC | 0.109 s | 8272 KB | 11322476 |
| [1980_binary_search_dijkstra.java](1980_binary_search_dijkstra.java) | Java 1.8 | binary_search, dijkstra | O(B(n+m)log(n+m)) | AC | 0.14 s | 2052 KB | 11322462 |
| [1980_binary_search_dijkstra.py](1980_binary_search_dijkstra.py) | Python 3.12 x64 | binary_search, dijkstra | O(B(n+m)log(n+m)) | AC | 0.359 s | 8004 KB | 11322482 |
| [1980_binary_search_dijkstra.rs](1980_binary_search_dijkstra.rs) | Rust 1.75 x64 | binary_search, dijkstra | O(B(n+m)log(n+m)) | AC | 0.046 s | 1940 KB | 11322487 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1980_binary_search_astar.py](1980_binary_search_astar.py) | Python 3.12 x64 | binary_search, astar | O(B(n+m)log(n+m)) | AC | 0.14 s | 8452 KB | 11318067 |
| [1980_binary_search_dijkstra_optimized.go](1980_binary_search_dijkstra_optimized.go) | Go 1.14 x64 | binary_search, dijkstra | O(B(n+m)log(n+m)) | AC | 0.046 s | 2940 KB | 11318076 |
| [1980_binary_search_dijkstra_optimized.rs](1980_binary_search_dijkstra_optimized.rs) | Rust 1.75 x64 | binary_search, dijkstra | O(B(n+m)log(n+m)) | AC | 0.015 s | 756 KB | 11318086 |

# 1982. Bosque mínimo que alcanza vértices abastecidos

[Timus 1982](https://acm.timus.ru/problem.aspx?space=1&num=1982) · dificultad 128 · graphs, greedy

Problema original de Mikhail Rubinchik, del Campeonato Abierto de la UrFU 2013.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un grafo completo no dirigido tiene `n` vértices y un conjunto no vacío
de `k` vértices ya abastecidos. Elija aristas de coste total mínimo para
que cada vértice pueda alcanzar al menos uno abastecido. Los propios
vértices abastecidos pueden permanecer en componentes distintas.

Todos los datos son enteros, `1≤k≤n≤100`. La matriz de costes es
simétrica, su diagonal es cero y sus demás entradas están entre 1 y
`10⁵`. Tiempo: 0,5 segundos; memoria: 64 MB.

## Entrada

Lea `n k`, después `k` números distintos de vértices abastecidos entre 1
y `n`, y la matriz de costes `n×n`.

## Salida

Un entero: el coste total mínimo.

## Evaluación

Las salidas se comparan token a token.

## Ejemplos

Entrada:

```
5 2
2 5
0 4 1 9 8
4 0 7 8 10
1 7 0 2 9
9 8 2 0 3
8 10 9 3 0
```

Salida:

```
6
```

## Solución

Añada un vértice imaginario unido mediante aristas de coste cero a todos
los abastecidos. Un árbol de expansión mínima del grafo aumentado
resuelve el problema. Cualquier red original factible se vuelve conexa
al añadir esas aristas gratuitas, así que un árbol aumentado no cuesta
más. A la inversa, quitar el vértice imaginario de un árbol aumentado
deja componentes que contienen cada una un vértice abastecido,
conservando el coste de las aristas pagadas. Los dos óptimos son
iguales.

Use Prim denso sin almacenar explícitamente el vértice adicional.
Inicialice a cero las claves de todos los vértices abastecidos y a
infinito las restantes. Es el estado después de procesar el vértice
imaginario. Seleccione repetidamente el vértice sin usar de menor clave,
añada esta al resultado y actualice los demás vértices sin usar con su
fila de la matriz.

Una clave representa la arista más barata hacia la parte procesada del
árbol aumentado. La propiedad del corte garantiza que cada elección de
Prim es segura. La inicialización incluye todos los vértices
abastecidos. Al terminar, la suma es el coste del árbol mínimo aumentado
y, por tanto, el óptimo buscado.

También puede verse como un bosque con raíces. Los ciclos de coste
positivo se pueden eliminar. Si un árbol contiene varios vértices
abastecidos, corte una arista entre ellos para conservar abastecimiento
en ambos lados. Así, un óptimo puede tener exactamente `k` componentes y
`n−k` aristas pagadas. Para `k=n`, el coste es cero.

En el ejemplo propio, las aristas 1–3, 3–4 y 4–5 cuestan 1, 2 y 3. Forman un componente abastecido por el vértice 5; el otro vértice abastecido, 2, queda aislado. El total es 6. Cualquier bosque válido necesita al menos n−k=3 aristas, y ninguna terna de aristas distintas cuesta menos de 1+2+3; por tanto es óptimo.

Hay `n` búsquedas de clave mínima y `n` actualizaciones de fila, cada
una `O(n)`. Tiempo total `O(n²)`; memoria `O(n²)` para la matriz y
`O(n)` adicional para claves y marcas. El resultado no supera
`(n−k)·10⁵≤9 900 000`.

Trampas:

- Inicialice a cero todos los vértices abastecidos, independientemente
  del orden de entrada.
- Un vértice no abastecido no debe obtener una clave cero inicial.
- Conectar vértices no abastecidos entre sí puede reducir el coste.
- El cero diagonal no es una conexión gratuita entre vértices distintos.
- Si todos los vértices están abastecidos, no se necesita ninguna arista pagada.

## Soluciones optimizadas

`1982_greedy_optimized.py` conserva el invariante de Prim denso y O(n²) tiempo. El sencillo selecciona de un generador de tuplas (clave, vértice) sobre todos los vértices y conserva un arreglo used; el optimizado usa min(remaining, key=best.__getitem__), elimina el elegido y relaja solo los restantes. Eliminar de la lista aún cuesta O(n): cambian constantes, no la complejidad asintótica. Además lee tokens por líneas en vez de conservar todos los bytes de entrada divididos, y guarda filas de la matriz como array("I") de enteros sin signo de 32 bits en vez de listas de enteros Python. Los costes de hasta 100000 caben. Los envíos de código exacto 11326676 y 11292338 registraron ambos 0.078 s, con 536 KB y 1492 KB respectivamente: ese par respalda menor memoria medida, no una aceleración medida. La mención anterior de 520 KB no identifica tiempo ni código correspondientes y no se usa como prueba comparativa. Se conserva la versión didáctica.

Accepted exacto CPython 3.12 #11326676: 0.078 s / 536 KB. Comparación guardada 2026-11-20 con compiladores actuales de la familia: tiempo 3/134, memoria 1/134. Por debajo de 1024 KB, admisión estricta solo por tiempo.

- `1982_greedy_optimized.py`: 0.078 s / 536 KB; base didáctica conservada `1982_greedy.py` (Python 3.12 x64): 0.078 s / 1492 KB; cambio de tiempo +0.0%; cambio de memoria -64.1%.

La solución optimizada en C++ analiza los números a mano desde un búfer
de 4 KB que rellena con `fread`, en lugar de `iostream`, y guarda los
costes en una matriz fija de 100 × 100 `int` en lugar de un vector de
filas de `long long`. Como `n≤100` y cada coste no pasa de `10⁵`, las
claves y la respuesta, como mucho 9 900 000, también caben en `int`, y
`10⁵ + 1` sirve de infinito: {1982_greedy_optimized.cpp}.

La solución optimizada en Rust analiza los números desde un `BufReader`
de 4 KB que se rellena solo, en lugar de leer toda la entrada en una
cadena, y guarda los costes en un único vector plano de `u32` en lugar
de un vector de filas de `u64`. Como `n≤100` y cada coste no pasa de
`10⁵`, las claves y la respuesta, como mucho 9 900 000, también caben en
`u32`, y `10⁵ + 1` sirve de infinito: {1982_greedy_optimized.rs}.

### Mejora medida

Las mediciones Accepted emparejadas siguientes describen compromisos de tiempo y memoria, no otra regla de admisión. Se conservan los códigos sencillos. Una reducción negativa indica mayor coste medido. La admisión actual sigue los [criterios compartidos](../../RATING_CRITERIA.md); reducir un 30% no sustituye dichos criterios.

- `1982_greedy_optimized.cpp`: reducción de tiempo +0.00%; reducción de
  memoria +76.61%; base: `1982_greedy.cpp`.



- `1982_greedy_optimized.rs`: reducción de tiempo -106.67%; reducción de
  memoria +46.36%; base: `1982_greedy.rs`.

## Notas por lenguaje

El Go sencillo conservado cumple la comparación en caché del Go 1.14 exacto: cinco envíos ajenos seleccionan el tercero, 9596857 (0.031 s, 1500 KB). Los límites son 0.046 s y 1725 KB. Nuestros 0.031 s / 1260 KB cumplen ambos; se compara memoria porque el consumo propio es al menos 1024 KB. No hace falta duplicar el archivo como Go optimizado.

- [1982_greedy.go](1982_greedy.go).

Los ocho códigos usan Prim denso con costes enteros y conservan la matriz. Entre las cinco versiones sencillas, C++, Go y Java usan claves y totales con signo de 64 bits, Rust usa u64 y Python enteros exactos. Los tipos estrechos de C++/Rust optimizados y las filas array de Python optimizado se explican arriba.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1982_greedy.cpp](1982_greedy.cpp) | G++ 13.2 x64 | greedy | O(n^2) | AC | 0.015 s | 496 KB | 11292336 |
| [1982_greedy.go](1982_greedy.go) | Go 1.14 x64 | greedy | O(n^2) | AC | 0.031 s | 1260 KB | 11292337 |
| [1982_greedy.java](1982_greedy.java) | Java 1.8 | greedy | O(n^2) | AC | 0.093 s | 552 KB | 11304431 |
| [1982_greedy.py](1982_greedy.py) | Python 3.12 x64 | greedy | O(n^2) | AC | 0.078 s | 1492 KB | 11292338 |
| [1982_greedy.rs](1982_greedy.rs) | Rust 1.75 x64 | greedy | O(n^2) | AC | 0.015 s | 440 KB | 11292340 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1982_greedy_optimized.cpp](1982_greedy_optimized.cpp) | G++ 13.2 x64 | greedy | O(n^2) | AC | 0.015 s | 116 KB | 11304427 |
| [1982_greedy_optimized.py](1982_greedy_optimized.py) | Python 3.12 x64 | greedy | O(n^2) | AC | 0.078 s | 536 KB | 11326676 |
| [1982_greedy_optimized.rs](1982_greedy_optimized.rs) | Rust 1.75 x64 | greedy | O(n^2) | AC | 0.031 s | 236 KB | 11304428 |

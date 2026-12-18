# 1901. Ascensores espaciales

[Timus 1901](https://acm.timus.ru/problem.aspx?space=1&num=1901) · dificultad 524 · greedy

Problema original de Alex Samsonov, del Ural Championship 2012.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Ordenar n pesos positivos en una cola. Un ascensor de dos plazas la
procesa así: si los dos primeros pesos suman como máximo s, comparten
viaje. En otro caso sale el primero solo y el segundo queda al frente.
Un último peso viaja solo.

Maximizar el número de viajes y construir una cola que lo alcance.
Cada peso cabe individualmente. Los límites son 1 segundo y 64 MB.

## Entrada

La primera línea contiene n y s, con 1 ≤ n ≤ 100 000 y 1 ≤ s ≤ 10⁹.
La segunda contiene n pesos vᵢ, con 1 ≤ vᵢ ≤ s.

## Salida

Primera línea con máximo de viajes, segunda con los n pesos en una cola que lo produzca. Conservar multiconjunto y repeticiones; cualquier cola óptima es válida.

## Evaluación

El comprobador convierte tokens a enteros, exige exactamente n+1, verifica multiconjunto con repeticiones y simula embarque. El valor declarado coincide con simulación y PRIMER token de referencia. No calcula el óptimo por sí mismo: objetivo esperado requiere validación independiente. Admite otras colas óptimas, blancos y escrituras enteras con ceros iniciales; presentación solicitada: viajes en primera línea, cola en segunda.

## Ejemplos

### Ejemplo 1

Entrada:

```
9 10
1 1 2 2 3 4 7 8 9
```

Salida:

```
7
1 1 2 2 3 9 4 8 7
```

## Solución

Ordenar los pesos y mantener dos extremos. Si mínimo + máximo > s,
añadir mínimo, máximo, eliminarlos y contar dos viajes. El máximo
tampoco cabe con el siguiente mínimo, así que ambos salen solos.
En otro caso, añadir los dos menores como un viaje. Un último peso
impar aporta un viaje.

Probamos el intercambio de los dos menores y la cota óptima de la
otra rama. Una pareja es incompatible si su suma supera s. Si hay
q viajes compartidos, el total es n − q.

Existe una cola óptima canónica: los 2q menores van emparejados al
principio y los restantes forman un camino de vecinos incompatibles.
Además, esos 2q pesos son compatibles entre sí. Para demostrarlo,
marcar al segundo miembro de cada viaje compartido. Dos posiciones
no marcadas adyacentes son incompatibles. Intercambiar pesos para que
los q menores ocupen las marcas; los no marcados solo aumentan y sus
cadenas incompatibles se conservan. Así, los n − q mayores se cubren
con como máximo q + 1 caminos incompatibles.

Todo vecino del mínimo en este grafo es incompatible con cualquier
otro vértice. Al borrar el mínimo, su vecino universal puede unir otro
camino, o sus dos vecinos universales insertar otro camino en su lugar,
reduciendo en uno la cantidad si hay varios. Si solo hay un camino,
se omite el mínimo enlazando sus vecinos. Borrando los q menores no
marcados, los n − 2q mayores forman un camino, quizá vacío.

Los 2r menores, r ≤ q, admiten r parejas compatibles: elegir r parejas
originales y sustituir sus participantes ordenados por pesos globalmente
menores. Si los dos mayores entre los primeros 2q fueran incompatibles,
se podrían anteponer al camino final y emparejar los primeros 2q − 2.
Habría solo q − 1 viajes compartidos, contradicción. Por tanto, el
prefijo pequeño es mutuamente compatible y la forma canónica existe.

Si mínimo + máximo ≤ s, el mínimo cabe con cualquiera. Con al menos
dos pesos no pueden ser todos viajes individuales, así que q ≥ 1.
El óptimo canónico empieza con los dos menores juntos. Quitar ese
viaje completo deja un subproblema óptimo.

Si la suma de extremos supera s, anteponerlos da dos viajes solos.
Para la cota inversa, tomar un óptimo canónico. Si q > 0, borrar el
mínimo del prefijo y el máximo del camino final. Mantener q − 1
parejas pequeñas y poner el peso liberado entre los como máximo dos
caminos restantes. En esas fronteras aparece como máximo una pareja:
al emparejarse por un lado, ese peso se consume. La cola restante
usa como máximo q parejas y pierde como máximo dos viajes.

Si q = 0, borrar los extremos del camino incompatible deja hasta tres
fragmentos. Los vecinos supervivientes del mínimo son extremos
universales que permiten unirlos. Si los vértices borrados eran
adyacentes, basta uno; los casos de extremo o cola vacía son inmediatos.
Los restantes todavía viajan solos. Ambas elecciones voraces preservan
por tanto un óptimo.

Con ordenación por comparaciones O(n log n), el algoritmo tarda O(n log n), recorrido posterior O(n), y valores/cola recuperada ocupan O(n). La precisión sobre biblioteca Java 8 y almacenamiento de toda entrada está en las notas.

El ejemplo propio da [1,1], [2,2], [3], [9], [4], [8], [7]: siete viajes. El criterio independiente de cota inferior de abajo descarta como máximo un compartido: con q=1, i=2 se tiene x[4]+x[8]=2+8=10, que no es incompatible. La cola mostrada usa dos compartidos y alcanza 9−2=7.

Trampas:

- igualdad con s significa compartir viaje;
- tras emitir los dos extremos incompatibles, ambos deben salir solos;
- se maximiza el número de viajes, no se minimiza;
- conservar las multiplicidades de todos los pesos repetidos.

La verificación pequeña usa DP de subconjunto y pasajero pendiente, eligiendo cada posible siguiente persona. Para entradas grandes usa otro certificado de camino en grafo umbral: tras quitar los 2q menores de x ordenado, la cola restante admite camino de vecinos incompatibles si y solo si x[2q+i]+x[n−i+1]>s para todos los i hasta mitad de cola (índices desde uno). El menor q viable da n−q viajes; desigualdad fallida para q−1 prueba cota inferior de compartidos. No repite elecciones voraces del fuente. Se verifica además cola por simulación directa y multiconjunto.

## Soluciones optimizadas

Rust conserva la ordenación, dos punteros y el argumento original de intercambio. Si mínimo y máximo no caben juntos, emitir ambos y contar dos viajes; de otro modo emitir los dos mínimos y contar uno. El último va solo. Una pasada sin salida cuenta viajes y otra repite las decisiones imprimiendo la cola. Cuesta una pasada lineal adicional y elimina la segunda cola de n valores. Los búferes fijos de entrada y salida ocupan 4096 y 8192 bytes. Los números se leen y escriben por dígitos decimales. Valores y capacidad≤10⁹ dan una suma≤2·10⁹ segura en u32. El único arreglo grande contiene los valores ordenados. Tiempo O(n log n), memoria O(n). Se conservan bases; las otras cuatro familias reutilizan las admitidas.

Las bases existentes C++, Go, Java y Python ya cubren versiones rápidas sin copias idénticas. C++/Java pasan ranking ordinario, Python comparación familiar de distintos intérpretes explícita, Go el test obligatorio de un rival exacto siguiente. No todas usan top diez/top 15% ordinario. Se quitan estrellas Java/Python por evaluaciones verificadas favorables, no solo por ser bases.

## Notas por lenguaje

Las cinco bases ordenan una vez y guardan otra cola recuperada. Go/Python/Rust retienen además entrada completa bytes/tokens/String: con L bytes, espacio total conservador O(L+n), no solo O(n) de cola. C++/Java leen por flujo con O(n) trabajo/salida; Java usa 65536 bytes de búfer y construye texto final. Rust compacto lee bloques de 4096, descarta envoltorio de entrada y ordena un Vec<u32>; una pasada sin salida cuenta viajes y otra transmite cola mediante 8192 bytes. No guarda otra cola n y ocupa O(n). Ambos Accepted Rust tardan 0.031 s: 2108→588 KB es ahorro observado de memoria, no mejora temporal medida.

Valores/capacidad≤10⁹, sumas≤2·10⁹ y viajes≤100000 caben en enteros de 32 bits con signo/u32 usados. La salida compacta reserva 12 bytes antes de un número: separador, hasta diez dígitos y posterior salto. Vaciar a mitad de línea conserva el siguiente separador; salto reinicia estado del primer token, y salida final se vacía explícitamente. Acumulador numérico cruza límites de 4096 bytes y EOF con ceros decimales iniciales. Las pruebas grandes cruzan límites de búfer.

[Java 8 Arrays.sort(int[])](https://docs.oracle.com/javase/8/docs/api/java/util/Arrays.html#sort-int:A-) describe dual-pivot quicksort y buen rendimiento en muchos datos, no promesa incondicional O(n log n) en peor caso. La fila Java etiqueta ese tiempo típico y da cota conservadora O(n²). Se precisa dependencia de biblioteca; voraz posterior sigue lineal. Otras ordenaciones conservan O(n log n), lectura suma O(L).

La [política común](../../RATING_CRITERIA.md) usa top diez/top 15% para todas; 1–10 rivales exactos sustituyen ranking por referencia. Excluye tiempos ajenos bajo 0.015 s antes del recuento. Memoria propia estrictamente bajo 1024 KB compara solo tiempo; si no, ambas. Sin primer puesto aparte del lenguaje ni exención por mejora del 30%.

C++ tiene 26 actuales en caché completa: tiempo 1/27, memoria 3/27 pasan. Java tiene 21: 1/22 y 3/22 pasan. Python no tiene CPython 3.12 exactos, sí cinco PyPy 3.10 actuales: puestos familiares ordinarios 6/6 tiempo, 1/6 memoria pasan top diez. Es comparación explícita entre intérpretes, no grupo exacto escaso. Todas estas bases superan 1024 KB y comparan ambas. Go tiene UN exacto #10802823 a 0.093 s / 11260 KB: límites 0.109 s (mayor que 15%) y 12949 KB; nuestro 0.046 s / 5640 KB pasa ambas. Los 1/2 descriptivos no sustituyen ese test. Rust sin actuales recurre explícitamente a uno Rust 1.58: ambos tiempos 1/2 pasan top diez ordinario. Base 2108 KB compara ambas, compacto 588 KB solo tiempo. Sin excepción cualitativa. Son puestos guardados, bytes de seis fuentes y pares Accepted compilador/ID/tiempo/memoria intactos.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1901_greedy.cpp](1901_greedy.cpp) | G++ 13.2 x64 | greedy | O(L + n log n) time; O(n) space | AC | 0.031 s | 1200 KB | 11328318 |
| [1901_greedy.go](1901_greedy.go) | Go 1.14 x64 | greedy | O(L + n log n) time; O(L + n) total space | AC | 0.046 s | 5640 KB | 11291215 |
| [1901_greedy.java](1901_greedy.java) | Java 1.8 | greedy | O(L + n log n) typical; O(L + n^2) conservative upper; O(n) space | AC | 0.125 s | 6444 KB | 11291218 |
| [1901_greedy.py](1901_greedy.py) | Python 3.12 x64 | greedy | O(L + n log n) time; O(L + n) total space | AC | 0.281 s | 11644 KB | 11291216 |
| [1901_greedy.rs](1901_greedy.rs) | Rust 1.75 x64 | greedy | O(L + n log n) time; O(L + n) total space | AC | 0.031 s | 2108 KB | 11291219 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1901_greedy_optimized.rs](1901_greedy_optimized.rs) | Rust 1.75 x64 | greedy | O(L + n log n) time; O(n) space | AC | 0.031 s | 588 KB | 11315515 |

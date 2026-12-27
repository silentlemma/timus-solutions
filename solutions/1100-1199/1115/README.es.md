# 1115. Repartir longitudes en filas de longitud total dada

[Timus 1115](https://acm.timus.ru/problem.aspx?space=1&num=1115) · dificultad 409 · backtracking

Problema original de la primera competición de selección del equipo búlgaro para la IOI.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Hay `N < 100` objetos con longitudes enteras de 1 a 100 y `M` filas
(`1 < M < 10`) de longitudes dadas. Reparte todos los objetos en las filas
de modo que las longitudes de cada fila sumen exactamente la longitud de
la fila; cada fila recibe al menos un objeto. Se sabe que existe un
reparto. Imprime uno.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

`N M`, luego `N` líneas con las longitudes de los objetos y luego `M`
líneas con las longitudes de las filas.

## Salida

Para cada fila, en el orden de la entrada, dos líneas: el número de
objetos que tiene y sus longitudes.

## Evaluación

Los enteros de salida usan dígitos decimales ASCII con signo opcional. El comprobador rechaza guiones bajos y dígitos no ASCII antes de convertirlos; `python tests/test_checker.py` cubre estos casos y acepta la respuesta válida guardada. Se comprueban las líneas tras normalizar los saltos de línea. Se rechazan una primera línea vacía y un separador de registros en lugar de un salto de línea. Se ignora el espacio en blanco final.

Se acepta cualquier reparto válido. El comprobador verifica que cada fila
suma su longitud y que los objetos usados son exactamente los dados.

## Ejemplos

### Ejemplo 1

Entrada:

```
6 3
2
3
4
5
6
7
7
9
11
```

Salida:

```
2
2 5
2
3 6
2
4 7
```

## Solución

Es una partición exacta en varios grupos, por lo que la búsqueda completa usa condiciones necesarias de poda. Inicialmente llena antes las filas cortas y prueba primero elementos largos. Es una heurística: con longitudes [1,1,2,5], el objetivo 2 tiene dos rellenos y el 5 solo uno. Las versiones legibles prueban las longitudes iguales intercambiables una vez por posición. La última fila toma todo lo restante.

Antes de llenar una fila se construyen bitsets de sumas alcanzables por sufijo: `reach[k] = reach[k+1] | (reach[k+1] << length)`. Cada fila pendiente debe ser alcanzable individualmente y un elemento elegido debe dejar un resto alcanzable desde el sufijo posterior.

Las dos comprobaciones de presupuesto siguientes se aplican a las ocho implementaciones distintas de Python optimizado. Las nueve usan la prueba de residuos escalados descrita después de la política de reinicios.

La viabilidad individual no basta. Para cualquier divisor d, una fila de longitud restante r necesita al menos `r % d` unidades de elementos no divisibles por d; los demás contribuyen cero módulo d. Se suma esta cota para el resto de la fila actual y todas las futuras. Se poda si supera la longitud total disponible de esos elementos libres. Salvo en Python optimizado, las contribuciones se precalculan por longitud: asignar resta y retroceder restaura. Salvo en Python optimizado, tras cada reinicio se reconstruyen los sufijos de residuos de las filas futuras porque cambia su orden, dando una comprobación O(1) por llamada. Es una condición necesaria para todo d y no elimina ninguna partición válida. El módulo de longitud se elige independientemente del módulo de cantidad descrito abajo. Se omiten candidatos sin barcos no divisibles: un divisor común no poda ninguna rama factible. Entre los restantes módulos de 2 a 100 se minimiza la holgura inicial de longitud; los empates prefieren el módulo menor.

El módulo de cantidad se elige independientemente. Para cada d admisible se crean estados de 0 a d-1 y una arista unitaria `u -> (u+r)%d` para cada residuo no nulo r de las longitudes originales, con reutilización ilimitada. Un BFS desde cero obtiene `minimum_items[r]`, cota inferior del número de barcos no divisibles necesario para el residuo r. Sigue siendo una relajación al agotarse un tipo: toda terminación real describe un camino en el grafo original. Se minimiza la holgura inicial de cantidad: barcos no divisibles menos la suma de mínimos de todas las filas. Los empates prefieren un conjunto inicial mayor y después el módulo menor. El mínimo del resto actual más los de filas futuras no puede superar el conjunto restante. Asignación y retroceso actualizan este contador mediante el módulo de cantidad, independientemente del presupuesto de longitud. En las versiones con arreglos de sufijos, cada sufijo usa su propio módulo y se reconstruye al permutar filas; las comprobaciones recursivas siguen siendo O(1). Ambos módulos elegidos pueden coincidir.

La regresión 09 tiene 98 barcos y nueve objetivos 303. Módulo 5, los únicos tipos no nulos son nueve unos y nueve sietes. Cada objetivo tiene residuo 3 y necesita al menos dos barcos de esos tipos; solo hay dieciocho, así que cada fila debe usar exactamente un uno y un siete. La cota de longitud tiene holgura, mientras la de cantidad rechaza inmediatamente el gasto adicional de unos o sietes. Una partición concreta guardada demuestra la factibilidad.

La regresión 08 tiene nueve objetivos 263 y 288 unidades de elementos no divisibles por 33. Cada fila necesita al menos 32 de esas unidades, así que cada una debe usar exactamente 32. La cota global detecta exceso de consumo del recurso compartido aunque cada fila aún sea alcanzable por separado. El caso guarda una partición concreta válida y se comprueba estructuralmente.

La regresión 10 contiene 99 barcos y nueve objetivos 229: nueve longitudes 51, dieciocho longitudes 5 y doce de cada múltiplo de seis desde 6 hasta 36. Módulo 3 el único residuo no nulo es 2. Obtener residuo 1 exige al menos dos barcos de ese tipo, no uno, por lo que las dieciocho longitudes 5 quedan estrictamente reservadas. Se rechaza gastar cinco en una fila porque las otras ocho necesitan dieciséis. Una partición válida guardada demuestra la factibilidad. Aquí la regla de cantidad elige el módulo 6. Con residuos 3 y 5 hacen falta al menos tres barcos para obtener 1, de modo que también se reservan exactamente los 27 barcos de longitud no múltiplo de seis.

La regresión 11 tiene 93 barcos de longitudes pares y nueve objetivos 306. Elegir el divisor común 2 solo por holgura de longitud vuelve vacuas ambas cotas anteriores. La regresión 12 añade un barco de longitud 1 y eleva el primer objetivo a 307: el módulo 2 ya es admisible, pero su cota de cantidad sigue siendo débil. La selección independiente encuentra el conjunto ajustado módulo 10: la primera fila exige tres barcos no divisibles y las demás dos, agotando los diecinueve disponibles. Ambos casos guardan particiones válidas explícitas y ejercitan las implementaciones completas. Con 93 barcos los módulos de longitud y cantidad son 10 y 5 respectivamente. Con 94 barcos son 2 y 10.

Los primeros 128 intentos de la búsqueda principal permiten 256 llamadas de búsqueda cada uno. Al fallar, deshacen asignaciones y capacidad antes de permutar filas y orden de longitudes de forma determinista. El último intento sin límite conserva la completitud: agotar el presupuesto no significa que no haya solución. Se imprime por índices originales. Las nueve implementaciones actuales se comprueban con trece casos guardados y cinco generados.

Tras el primer intento limitado fallido (el preliminar en Python optimizado), la búsqueda también comprueba residuos escalados. Para cada longitud d presente y cada 1 ≤ k < d se define f(x) = (k·x) mod d. Al separar una longitud en dos, la suma de f se conserva o aumenta en d. Si la suma de f para los barcos coincide con la de los objetivos y es positiva, toda separación válida debe conservarla. Se suman esas funciones en una sola tabla S. Al tomar x de un resto t se exige S(t) = S(x) + S(t−x), pues los incrementos no pueden compensarse. Con objetivo máximo L y D=100, la preparación única cuesta O(D²(N+M+L)) tiempo y O(L+D) espacio adicional.

El caso 13 reparte 99 barcos en nueve filas de 257. Para (k,d) = (1,65), dos barcos de 97 ya aportan 64 frente al residuo 62 de la fila. Cada fila lleva exactamente uno de los nueve barcos de 97. Para (3,97), el residuo de la fila es 92 y cada barco de 65 aporta 1. Tres de 65 no caben junto a uno de 97, así que cada fila lleva dos de los 18 barcos de 65 y 30 unidades de barcos pequeños. Las dos sumas son ajustadas y el caso incluye un reparto válido.

Sea B la capacidad de bits utilizada y W el ancho de palabra. Una cota conservadora es O(M^N*N²*ceil(B/W)) tiempo y O(M*N*ceil(B/W)) palabras más el estado de búsqueda. Las bases C++, Go, Java y Rust reservan B=10000; Python usa enteros dinámicos y las optimizadas pueden reducir la capacidad según las consultas. Con D=100, recorrer todos los módulos y ejecutar sus BFS añade O(D*(N+M)+D³) trabajo inicial y O(D+M) estado en las versiones con cola. Solo se conservan las tablas del candidato actual y del mejor resultado. El peor caso sigue siendo exponencial. Python y Rust conservan además O(I) entrada completa; los búferes de lectura y salida se cuentan aparte.

## Soluciones optimizadas

Python optimizado guarda una fila por barco y empareja cada objetivo con su índice original. Un intento preliminar permite 256 llamadas de búsqueda de subconjuntos antes de reservar la tabla de puntuaciones. Si falla, restaura las asignaciones e inicia los 128 intentos limitados con residuos escalados. Usar solo esta tabla para la poda global evita los presupuestos de longitud y cantidad y la BFS, aunque puede explorar más ramas. Los bitsets enteros de sufijos comprueban todos los objetivos pendientes y cada resto elegido. Tras cada intento principal fallido se rotan las filas y se reordenan los barcos de forma determinista con una máscara de 16 bits para la reducción modular. Las longitudes iguales permanecen juntas. La última búsqueda sin límite de llamadas garantiza la completitud.

C++ optimizado guarda solo las palabras de 64 bits necesarias para las consultas actuales. Un objetivo futuro t permite probar el complemento total-t; la fila actual conserva su objetivo completo para reconstruirla. Java optimizado usa también tablas long planas y reutiliza almacenamiento e índices libres separados por profundidad, limpiando las celdas reutilizadas. La inserción primitiva y la entrada/salida de 1024 bytes evitan ordenaciones con objetos y Scanner.

Go optimizado coloca todos los bitsets de sufijos en una asignación contigua y elige su ancho por el mayor objetivo restante. Las longitudes positivas permiten descartar sumas superiores a las consultas. La inserción especializada, lectura acotada de tokens y salida numérica evitan reflexión y listas temporales de cadenas. Todas las versiones conservan la cota necesaria por residuos, los reinicios deterministas acotados y la búsqueda final completa.

El envío optimizado de C++ seleccionado iguala el tiempo normalizado de su base legible y usa menos memoria. El envío optimizado de Go seleccionado registra menor tiempo y memoria que su base legible. El envío optimizado de Java seleccionado registra menor tiempo y memoria que su base legible. El envío optimizado de Python seleccionado registra menor tiempo y memoria que su base legible. Son mediciones emparejadas de fuentes exactas, sujetas al ruido del juez; no aíslan el efecto de un único cambio de implementación.

## Notas por lenguaje

Se conservan versiones legibles en los cinco lenguajes. Python usa bitsets enteros; las demás bases mantienen bitsets explícitos de capacidad fija. C++ y Java optimizados pueden consultar complementos, y Go usa el mayor objetivo restante. Las mediciones emparejadas de fuentes exactas en las tablas siguen los [criterios compartidos](../../../docs/RATING_CRITERIA.md). Solo las tablas contienen identificadores actuales y mediciones de tiempo y memoria.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1115_backtracking.cpp](1115_backtracking.cpp) | G++ 13.2 x64 | backtracking | O(M^N * N^2 * ceil(B/W)) worst case | AC | 0.015 s | 432 KB | 11346099 |
| [1115_backtracking.go](1115_backtracking.go) | Go 1.14 x64 | backtracking | O(M^N * N^2 * ceil(B/W)) worst case | AC | 0.031 s | 1840 KB | 11346101 |
| [1115_backtracking.java](1115_backtracking.java) | Java 1.8 | backtracking | O(M^N * N^2 * ceil(B/W)) worst case | AC | 0.156 s | 4624 KB | 11346102 |
| [1115_backtracking.py](1115_backtracking.py) | Python 3.12 x64 | backtracking | O(M^N * N^2 * ceil(B/W)) worst case | AC | 0.109 s | 1136 KB | 11346105 |
| [1115_backtracking.rs](1115_backtracking.rs) | Rust 1.75 x64 | backtracking | O(M^N * N^2 * ceil(B/W)) worst case | AC | 0.015 s | 792 KB | 11346098 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1115_backtracking_optimized.cpp](1115_backtracking_optimized.cpp) | G++ 13.2 x64 | backtracking | O(M^N * N^2 * ceil(B/W)) worst case | AC | 0.015 s | 248 KB | 11346100 |
| [1115_backtracking_optimized.java](1115_backtracking_optimized.java) | Java 1.8 | backtracking | O(M^N*N^2*ceil(B/64)) worst case; exponential | AC | 0.109 s | 532 KB | 11346111 |
| [1115_backtracking_optimized.go](1115_backtracking_optimized.go) | Go 1.14 x64 | backtracking | O(M^N * N^2 * ceil(B/W)) worst case | AC | 0.015 s | 896 KB | 11346097 |
| [1115_backtracking_optimized.py](1115_backtracking_optimized.py) | Python 3.12 x64 | backtracking | O(M^N * N^2 * ceil(B/W)) worst case | AC | 0.093 s | 916 KB | 11346109 |

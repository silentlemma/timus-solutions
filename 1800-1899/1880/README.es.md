# 1880. Números comunes a tres listas

[Timus 1880](https://acm.timus.ru/problem.aspx?space=1&num=1880) · dificultad 30 · two_pointers, hashing

Problema original de Denis Mukhametianov, del Concurso Regional por Equipos de Programación de los Urales 2011.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Accepted actuales con fuentes cotejadas.** `1880_hashing_optimized.py` — #11335167, 0.078 s / 1376 KB. Cada recibo coincide con los bytes actuales. Las tablas usan tiempo y memoria de una misma entrega. Las comparaciones históricas inferiores describen sus fuentes anteriores; se conservan las bases legibles.

**Comprobación actual de ranking con tablas guardadas.** Las cinco familias disponibles tienen cobertura admitida con fuentes verificadas: C++, Go, Java, Python y Rust. Bajo 1024 KB se omite memoria; desde 1024 KB se comparan tiempo y memoria. Las bases significativas se conservan aunque otra implementación cubra el rendimiento. Las comparaciones históricas describen sus fuentes y métricas pareadas.

## Tarea

Cada uno de los tres jugadores de un equipo tiene una lista de números
"propios". Un número es propio del equipo si está en las tres listas.
¿Cuántos hay?

Límite de tiempo: 0.5 segundos. Memoria: 64 MB.

## Entrada

Tres bloques de dos líneas: una longitud entera n (1 ≤ n ≤ 4000), seguida de exactamente n enteros positivos distintos, no mayores que 10⁹, en orden estrictamente creciente. Las tres longitudes pueden diferir.

## Salida

La cantidad de números que están en las tres listas.

## Comprobación

El manifiesto usa tokens: el ejecutor compara literalmente las secuencias
separadas por blancos. Se imprime un entero; se permiten blancos exteriores,
pero se rechazan tokens adicionales u otra escritura del token esperado.
Los casos fijos usan los archivos `.out`; los generados obtienen la salida
esperada de `1880_two_pointers.cpp`, que avanza las cabeceras mínimas de
las tres listas ordenadas. Las comprobaciones independientes por búsqueda
binaria descritas abajo son una validación aparte, no la referencia del manifiesto.

## Ejemplos

### Ejemplo 1

Entrada:

```
5
2 5 8 17 30
5
1 2 8 20 30
5
2 3 8 17 25
```

Salida:

```
2
```

## Solución

C++, Go, Java y Rust básicos guardan las tres listas ordenadas y las recorren con tres punteros. Si los valores actuales coinciden, cuentan uno. Avanzan todos los punteros situados en el mínimo y terminan al agotarse cualquier lista. Un valor menor no puede reaparecer después en una lista que ya lo superó; una terna igual se cuenta una vez. Cada iteración mueve al menos un puntero, de modo que el recorrido es lineal en la suma de longitudes.

Sean N = n₁ + n₂ + n₃ e I los bytes de entrada. Los punteros tardan O(I + N); los tres arreglos ocupan O(N). Rust básico conserva también todo el String de entrada, para O(I + N) espacio. C++/Go/Java usan lectura de biblioteca: O(I + N) es una cota conservadora total que incluye búferes de entrada/tokens.

Python básico lee y divide toda la entrada, construye cada uno de los tres conjuntos e intersecta. Tiempo esperado O(I + N), sin garantía hash del peor caso; espacio O(I + N) para tokens y conjuntos vivos. Lee las tres listas incluso si una intersección previa quedó vacía.

En nuestro ejemplo solo 2 y 8 aparecen en las tres listas. 17 y 30 están en dos listas y no cuentan. Tras una coincidencia avanzan los tres punteros; de lo contrario, todos los del mínimo. Son válidas longitudes distintas y una lista unitaria agotada inmediatamente.

Las comprobaciones independientes enumeran todas las ternas ordenadas de subconjuntos no vacíos de {1,2,3,4,5}, además de listas aleatorias, longitudes máximas, 10⁹, EOF/CRLF y fronteras de búfer. El resultado se obtiene por búsquedas binarias, no por otra intersección.

## Soluciones optimizadas

C++ y Rust conservan la primera lista e intersectan su prefijo vivo con cada lista posterior mientras la leen. Un puntero salta candidatos menores que el nuevo valor; las coincidencias se copian al prefijo conservado. La posición de escritura nunca supera la de lectura, por lo que no destruye candidatos pendientes. Se consumen completas las dos listas restantes incluso con intersección vacía.

C++ usa getchar y un arreglo fijo de 4000 int: asigna siempre 16000 bytes, sin reducirse con la intersección. Rust asigna n₁ valores u32 y un búfer de 1024 bytes; la asignación sigue siendo n₁ aunque se acorte el prefijo. Ambos tardan O(I + N); espacio O(4000) para la capacidad fija de C++ y O(n₁ + 1024) para Rust.

Python optimizado construye el primer conjunto y llama intersection_update con iteradores islice. La intersección con la segunda lista puede terminar al encontrar todos los candidatos: debe agotar explícitamente ese segundo iterador antes de leer la tercera longitud. Si queda vacío, no analiza lógicamente la tercera lista, aunque el lector de 8192 bytes puede haber anticipado algunos bytes. La intersección con la tercera lista también puede terminar antes porque ya no se necesitan campos posteriores. os.write emite directamente antes de os._exit(0); no hay print con búfer que vaciar.

Con tokens decimales ordinarios de longitud acotada, el tiempo esperado de Python está acotado por O(I + N), y el espacio por O(n₁ + B + T), B = 8192 y T la longitud máxima del token arrastrado entre lecturas. No es garantía hash del peor caso. Escrituras numéricas arbitrariamente alargadas pueden hacer superlineal la concatenación repetida del resto; la cota lineal presupone longitud de token acotada. Búfer, resto y primer conjunto no desaparecen con la reducción del resultado.

Pares Accepted exactos: C++ básico 0.015 s / 240 KB y compacto 0.015 s / 108 KB; Rust básico 0.046 s / 500 KB y compacto 0.031 s / 228 KB. Solo C++ empata en tiempo mostrado. Un tick de diferencia es un registro, no prueba de aceleración causal estable.

**Mediciones históricas.** Python #11327481: 0.078 s / 1164 KB; base #11291026: 0.078 s / 1860 KB. La optimizada anterior #11301859, 0.093 s / 1400 KB, es un par histórico independiente, no la medición del archivo Python optimizado actualmente archivado.

## Notas de lenguaje

C++/Go/Java/Rust básicos usan punteros ordenados; Python, conjuntos. Go usa bufio con fmt.Fscan; Java BufferedReader con StreamTokenizer, no Scanner. Los valores hasta 10⁹ caben en los enteros de 32 bits usados y se representan exactamente en el double de StreamTokenizer antes de convertir. La respuesta no supera 4000. Se preservan fuentes claros y compactos distintos; no se duplican bases ya suficientes para crear nombres optimizados.

La [política común](../../RATING_CRITERIA.md) rige todas las familias, sin meta separada de primer lugar. Estrictamente bajo 1024 KB se compara solo tiempo; desde ese valor, ambas métricas. Se excluyen rivales más rápidos que 0.015 s; el grupo disperso exacto usa al menos un tick mostrado, y cualquier fallback antiguo se registra explícitamente.

**Mediciones históricas.** El caché contiene 442 rivales de entonces C++: ambos tiempos 1/443 pasan bajo 1024 KB. Java tiene 577 rivales y tiempo 2/578 a 536 KB. Go tiene cinco rivales exactos: tercero #9064507 a 0.109 s / 2892 KB permite 0.12535 s / 3325.80 KB; nuestros 0.046 s / 1364 KB cumplen ambos. Rust tiene tres exactos: tercero #11255298 a 0.031 s / 860 KB permite 0.046 s, por lo que ambas versiones pasan solo por tiempo.

**Mediciones históricas.** Python tiene 444 CPython exactos entre 498 rivales familiares de entonces. El compacto ocupa tiempo 4/499 y memoria 3/499, cumpliendo ambos a 1164 KB. La base empata tiempo pero queda memoria 250/499 y se conserva didáctica. La fila compacta sin asterisco es correcta. Son comparaciones guardadas, no descargas nuevas; cada ID Accepted conserva su propio par de tiempo/memoria.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1880_hashing.py](1880_hashing.py) | Python 3.12 x64 | hashing | O(I + N) expected time; O(I + N) space | AC | 0.078 s | 1860 KB | 11291026 |
| [1880_two_pointers.cpp](1880_two_pointers.cpp) | G++ 13.2 x64 | two_pointers | O(I + N) time; O(I + N) total space | AC | 0.015 s | 240 KB | 11303522 |
| [1880_two_pointers.go](1880_two_pointers.go) | Go 1.14 x64 | two_pointers | O(I + N) time; O(I + N) total space | AC | 0.046 s | 1364 KB | 11291024 |
| [1880_two_pointers.java](1880_two_pointers.java) | Java 1.8 | two_pointers | O(I + N) time; O(I + N) total space | AC | 0.093 s | 536 KB | 11303524 |
| [1880_two_pointers.rs](1880_two_pointers.rs) | Rust 1.75 x64 | two_pointers | O(I + N) time; O(I + N) total space | AC | 0.046 s | 500 KB | 11303525 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1880_two_pointers_optimized.cpp](1880_two_pointers_optimized.cpp) | G++ 13.2 x64 | two_pointers | O(I + N) time; O(4000) space | AC | 0.015 s | 108 KB | 11303644 |
| [1880_two_pointers_optimized.rs](1880_two_pointers_optimized.rs) | Rust 1.75 x64 | two_pointers | O(I + N) time; O(n1 + 1024) space | AC | 0.031 s | 228 KB | 11303645 |
| [1880_hashing_optimized.py](1880_hashing_optimized.py) | Python 3.12 x64 | hashing | O(I + N) expected time for bounded tokens; O(n1 + B + T) space | AC | 0.078 s | 1376 KB | 11335167 |

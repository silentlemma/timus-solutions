# 1884. Camino a la universidad

[Timus 1884](https://acm.timus.ru/problem.aspx?space=1&num=1884) · dificultad 675 · sorting

Problema original de Egor Shchelkonogov, del Concurso Regional por Equipos de Programación de los Urales 2011.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Verificación actual del código fuente.** Las tablas actuales vinculan los archivos revisados con envíos Accepted cuyo código está verificado. Las notas anteriores sobre envíos pendientes o filas históricas describen el estado previo al reenvío; sus afirmaciones de espera de Accepted quedan sustituidas por esta verificación. El tiempo y la memoria de cada fila actual proceden de su único envío indicado. Las versiones sencillas separadas se conservan por claridad y no son objetivos de optimización.

## Tarea

Egor quiere cruzar una calle de dos carriles de 2 metros, andando en
perpendicular a 5 km/h sin pararse. Se circula por la derecha, así que
los n coches que vienen por la izquierda usan el carril cercano y los m
de la derecha el lejano. Cada coche mide 2 m de ancho y 5 m de largo y
va a 20 km/h; se dan las distancias hasta ellos. ¿Cuánto tiempo mínimo
debe esperar Egor antes de empezar?

Tiempo: 0.5 segundos. Memoria: 64 MB. Se garantiza que el cruce termine antes de aparecer coches nuevos: solo importan los enumerados. El punto de partida es fijo y se mantiene dirección perpendicular y velocidad constante.

## Entrada

Cuatro líneas: entero n (1≤n≤300), n distancias enteras de coches desde la izquierda; entero m (1≤m≤300), m distancias enteras desde la derecha. Cada distancia está en 1..10000 metros y las consecutivas crecen al menos 5 metros en cada lista.

## Salida

El menor tiempo de espera en segundos, con al menos seis cifras tras el
punto decimal.

## Comprobación

El manifiesto local usa float:1 e-6. El ejecutor exige igual número de tokens, números finitos y abs(actual − expected) ≤ 10⁻⁶ · max(1, abs(expected)) por token. No comprueba por sí mismo las cifras decimales. El contrato pide además al menos seis cifras fraccionarias; la validación independiente verifica un token así y su valor racional exacto s/50. Se prueban ocupaciones físicas en los eventos de despeje de coches, sin ordenar intervalos de inicios prohibidos.

## Ejemplos

### Ejemplo 1

Entrada:

```
2
3 16
2
12 30
```

Salida:

```
4.860000
```

## Solución

Se mide el tiempo en unidades de 1/50 s para que todo sea entero: un
coche a 20 km/h recorre un metro en 9 unidades, y Egor cruza un carril
en 72. Un coche a distancia d está en el camino de Egor de 9 d a
9(d + 5). Empezando en s, Egor está en el carril cercano de s a s + 72 y
en el lejano de s + 72 a s + 144. Un coche hace malo s cuando estos
tiempos se solapan en más de un punto. Es un intervalo abierto de
salidas malas: (9 d − 72, 9(d + 5)) para un coche de la izquierda y
(9 d − 144, 9(d + 5) − 72) para uno de la derecha. Se ordenan los
intervalos por su extremo izquierdo y se recorre desde s = 0: mientras
el siguiente intervalo empiece antes de s, s pasa a su extremo derecho
si es posterior. El primer intervalo que empieza en s o después acaba el
recorrido. Se escribe s/50. `O((n + m) log(n + m))`.

Nuestro primer coche cercano obliga a esperar 72 unidades. Entonces se evitaría justo el segundo cercano, pero el primer lejano retrasa hasta 81; el segundo cercano, hasta 189; el segundo lejano, hasta 243. En ese inicio el coche lejano despeja exactamente al entrar el peatón en su carril. Respuesta 243/50=4.86 segundos.

Trampas:

- rozar un coche solo en un instante está permitido, así que los
  intervalos son abiertos: un coche a 8 m por la izquierda deja salir
  enseguida;
- los coches de la derecha solo importan mientras Egor está en el
  carril lejano, 72 unidades más tarde;
- las unidades enteras evitan errores de redondeo cuando el hueco entre
  coches es justo el necesario.

Un oráculo independiente comprueba los tiempos originales de ocupación de coche y peatón, no intervalos de inicios prohibidos. El inicio mínimo es cero o un evento de despeje de coche relativo a la entrada en su carril. Probar todos esos eventos da un oráculo cuadrático; casos pequeños exhaustivos también lo comparan con cada inicio entero en pasos de 1/50 segundo. Se incluyen extremos abiertos, hueco de un solo instante, colas máximas y fronteras de búfer.

Sean K=n+m e I los bytes de entrada. La base ordena en O(I + K log K) y almacena K pares, O(K) espacio auxiliar. Python básico conserva todos los tokens y Rust el String completo: total O(I + K). C++/Go/Java usan lectores de biblioteca; O(I + K) es cota conservadora con búferes de entrada/tokens. No hace falta guardar todos los posibles inicios. T denota el token numérico más largo al contabilizar el lector Go.

## Soluciones optimizadas

Los dos punteros mezclan los inicios ya ordenados de ambos carriles, sin ordenar K intervalos. Cada prohibición mide 117 unidades; un inicio no anterior al candidato indica hueco, y un intervalo que lo cubre puede desplazarlo a su extremo derecho. El orden mantiene el menor candidato posible. Tiempo con lectura O(I + K).

C++ y Go asignan arreglos fijos para 2×300 inicios, no un tamaño decreciente con el número real. Espacio de arreglos O(MAX_CARS), MAX_CARS=300; el lector formateado Go puede conservar además un token de cabecera. Java de mezcla asigna n+m enteros y usa BufferedInputStream: O(K). Python lee/divide toda la entrada y construye ambas listas: O(I + K).

Rust solo guarda n distancias cercanas `u16` en un arreglo fijo de 300 elementos(600 bytes), no intervalos transformados. Usa 512 bytes de entrada cruda y mezcla los cercanos transformados con los lejanos al leer. Un hueco probado permite retorno temprano sin analizar restantes tokens lejanos, aunque pueden estar anticipados en el búfer. Espacio O(MAX_CARS + 512), salida 16 bytes. Valores≤10000 caben en `u16` y espera≤90045 unidades cabe con seis decimales. FFI Unix/Windows recibe punteros vivos y longitudes acotadas; escritura corta/fallida devuelve error.

La otra optimización Java empaqueta un intervalo por long: extremo izquierdo con signo en 32 bits altos, `right & 0xffffffffL` conserva los bajos incluso si el derecho es negativo. Orden alto con signo es el orden requerido; `(int)b` recupera el derecho. Ordena/recorre y formatea 20000·s no negativo con seis decimales en 40 bytes; entrada 4096 bytes, arreglo O(K). Java 8 describe [primitive Arrays.sort](https://docs.oracle.com/javase/8/docs/api/java/util/Arrays.html#sort-long:A-) como quicksort de doble pivote con O(K log K) usual; una cota general conservadora del peor caso es O(K²), sin afirmar garantía logarítmica.

Pares exactos: C++ mezcla #11317001 0.001 s/124 KB frente a base #11321924 0.015 s/196 KB; Go histórico #11317133 0.015 s/1136 KB frente a base histórica #11322075 0.046 s/1192 KB; Python #11317139 0.062 s/552 KB frente a #11322076 0.078 s/472 KB; Rust #11323323 0.046 s/56 KB frente a #11321926 0.015 s/268 KB. Menor memoria no implica menor tiempo registrado.

Java mezcla #11317148:0.234 s/392 KB; empaquetado #11329022:0.109 s/432 KB; base actual #11321925:0.140 s/3228 KB. Los anteriores 0.171 s/3200 KB de la prosa no son la medición de esa base actual y no se usan como tal.

## Notas de lenguaje

Java empaquetado solo cambia un punto y coma por punto en un comentario para satisfacer la heurística existente de código comentado. Todas las palabras del comentario y los tokens ejecutables se conservan. Necesita también Accepted de bytes exactos. #11329022 a 0.109 s/432 KB, incluida la fila, es evidencia HISTÓRICA de los bytes anteriores, no de esta revisión.

Ambos archivos Go leen ahora tokens numéricos como cadenas y usan `strconv.Atoi` para conversión decimal explícita. En Go 1.14 el antiguo `fmt.Fscan` entero interpretaba ceros iniciales como octal: el mismo ejemplo propio daba 3.78 en vez de 4.86 segundos. Se preservan ambos algoritmos y comentarios, pero los bytes revisados necesitan nuevo Accepted exacto. Go #11322075(0.046 s/1192 KB) y #11317133(0.015 s/1136 KB) en las tablas son pares HISTÓRICOS de los bytes anteriores, no métricas confirmadas de los archivos actuales.

Las cinco bases ordenan pares; otros cuatro lenguajes y una variante Java aprovechan orden de carriles. Java básico usa BufferedReader+StreamTokenizer, no Scanner. Los valores y extremos caben en 32 bits con signo: izquierdos−135..89928, derechos−18..90045. Java empaquetado conserva negativos. Unidades enteras dan múltiplos exactos de 0.02 segundos; salidas flotantes imprimen seis cifras, Java mezcla construye fracción textual y Java empaquetado/Rust usan enteros escalados. Se conservan algoritmos claros y comentarios sustantivos; los dos lectores Go tienen la revisión correctiva descrita.

Los [criterios comunes](../../RATING_CRITERIA.md) usan solo tiempo estrictamente bajo 1024 KB, ambas métricas en otro caso; excluyen rivales inferiores a 0.015 s, aplican referencia exacta escasa con mínimo un tick mostrado e identifican fallback antiguo. C++ tiene 18 rivales actuales tras exclusiones, ambos tiempos 1/19 (nuestro 0.001 s histórico se eleva al piso). Go tiene uno exacto #10518472 a 0.031 s/1088 KB: límites 0.046 s/1251.20 KB, ambas versiones anteriores cumplían ambas métricas. Los archivos revisados esperan Accepted propio.

Java tiene ocho exactos: tercero #6863143 a 0.109 s/912 KB permite 0.12535 s y 1048.80 KB si se exige memoria. El empaquetado previo a 0.109 s/432 KB pasaba por tiempo; la revisión del comentario espera Accepted propio; mezcla 0.234 s/392 KB falla y conserva estrella; base 0.140 s/3228 KB queda didáctica. CPython tiene dos exactos entre cinco familiares actuales: segundo #11176791 a 0.093 s/1692 KB permite 0.109 s, ambos Python pasan bajo 1024 KB. Rust no tiene rivales actuales: fallback explícito a uno Rust 1.45 x64. Base tiempo 1/2 y mezcla 2/2 cumplen top 10 ordinario, comparación numérica antigua y no revisión sin rivales. Caché no se presenta como descarga reciente.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1884_sorting.cpp](1884_sorting.cpp) | G++ 13.2 x64 | sorting | O(I + K log K) time; O(I + K) total space | AC | 0.015 s | 196 KB | 11321924 |
| [1884_sorting.go](1884_sorting.go) | Go 1.14 x64 | sorting | O(I + K log K) time; O(I + K) total space | AC | 0.046 s | 1188 KB | 11333452 |
| [1884_sorting.java](1884_sorting.java) | Java 1.8 | sorting | O(I + K log K) time; O(I + K) total space | AC | 0.14 s | 3228 KB | 11321925 |
| [1884_sorting.py](1884_sorting.py) | Python 3.12 x64 | sorting | O(I + K log K) time; O(I + K) total space | AC | 0.078 s | 472 KB | 11322076 |
| [1884_sorting.rs](1884_sorting.rs) | Rust 1.75 x64 | sorting | O(I + K log K) time; O(I + K) total space | AC | 0.015 s | 268 KB | 11321926 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1884_two_pointers.cpp](1884_two_pointers.cpp) | G++ 13.2 x64 | two_pointers | O(I + K) time; O(MAX_CARS) space | AC | 0.001 s | 124 KB | 11317001 |
| [1884_two_pointers.go](1884_two_pointers.go) | Go 1.14 x64 | two_pointers | O(I + K) time; O(MAX_CARS + T) space | AC | 0.015 s | 1100 KB | 11333458 |
| [1884_two_pointers.py](1884_two_pointers.py) | Python 3.12 x64 | two_pointers | O(I + K) time; O(I + K) space | AC | 0.062 s | 552 KB | 11317139 |
| [1884_two_pointers.rs](1884_two_pointers.rs) | Rust 1.75 x64 | two_pointers | O(I + K) time; O(MAX_CARS + 512) space | AC | 0.046 s | 56 KB | 11323323 |
| [1884_two_pointers.java](1884_two_pointers.java) \* | Java 1.8 | two_pointers | O(I + K) time; O(K) space | AC | 0.234 s | 392 KB | 11317148 |
| [1884_sorting_implementation_optimized.java](1884_sorting_implementation_optimized.java) | Java 1.8 | sorting, implementation | O(I + K log K) usual; O(I + K^2) conservative worst; O(K) space | AC | 0.109 s | 408 KB | 11333939 |

\* Accepted; aún no se alcanza el objetivo de [RATING_CRITERIA.md](../../RATING_CRITERIA.md). Esta versión puede optimizarse más.

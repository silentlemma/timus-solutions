# 1871. Ondas sísmicas

[Timus 1871](https://acm.timus.ru/problem.aspx?space=1&num=1871) · dificultad 623 · dijkstra

Problema original de Dmitry Ivankov, del Campeonato Abierto de la Universidad Federal de los Urales, 2011.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Cada usuario de Twitter tiene una lista de seguidores, que ven todos
sus tuits. Un seguidor puede retuitear: delante del mensaje se pone la
cadena "RT @nick: ", donde nick es el usuario cuyo tuit o retuit se
repite. Un mensaje de más de 140 caracteres nunca se envía. El primer
usuario tuitea sobre un terremoto; ¿quién se entera?

Límite de tiempo: 1,0 segundo. Límite de memoria: 64 MB.

## Entrada

La primera línea contiene el entero n (2≤n≤100). Cada una de las n líneas siguientes da un nombre, un entero no negativo k (0≤k≤n−1) y k nombres distintos de otros usuarios seleccionados que siguen a ese usuario. Los n nombres son distintos, distinguen mayúsculas y contienen 1–30 letras latinas mayúsculas o minúsculas. La última línea es el tuit original del primer usuario descrito: no vacía, de hasta 140 caracteres, con códigos ASCII de 32 a 127 inclusive. Los espacios iniciales y finales forman parte del tuit y cuentan en su longitud.

## Salida

El número de usuarios que se enteran del terremoto y luego sus nombres
en cualquier orden, uno por línea.

## Comprobación

El manifiesto usa checker.py. Divide las respuestas esperada y candidata por blancos, exige que la cantidad declarada coincida con los nombres suministrados, rechaza duplicados y compara conjuntos de nombres distinguiendo mayúsculas, sin exigir orden. El token de cantidad también debe coincidir literalmente con el esperado: un cero inicial adicional se rechaza. El comprobador confía en el conjunto esperado; no calcula la propagación desde la entrada. Una exploración independiente de estados de longitud valida aparte las respuestas guardadas y las salidas generadas de referencia.

## Ejemplos

### Ejemplo 1

Entrada:

```
6
Ada 2 Bo Cy
Bo 1 Dee
Cy 1 Bo
Dee 0
Eve 1 Fox
Fox 1 Eve
Stay outside.
```

Salida:

```
4
Ada
Bo
Cy
Dee
```

## Solución

Quien publica un mensaje de longitud como mucho H=140 se lo muestra a todos sus seguidores. Un seguidor solo puede publicar su retuit si añadir 6+|nombre del remitente| caracteres no supera H. Ver y reenviar son condiciones diferentes: puede enterarse aunque su propio retuit sea demasiado largo.

d[u] es el mensaje más corto que u puede publicar. El origen empieza con la longitud inicial; toda arista u→v pesa 6+|name(u)|. Un mensaje más corto deja al menos tanto espacio para cualquier prefijo posterior. Dijkstra con búsqueda lineal del mínimo pendiente, O(n) por remitente, encuentra a quienes pueden publicar; no se procesan longitudes mayores que 140. La respuesta une esos remitentes y todos sus seguidores, incluso quienes no pueden retuitear. Los ciclos no mejoran la longitud: cada arista suma al menos siete caracteres.

En el ejemplo propio el tuit tiene 13 caracteres. Bo y Cy retuitean a Ada con longitud 22; Bo llega a Dee con 30. Dee no tiene seguidores. Eve y Fox forman un ciclo desconectado; se enteran exactamente Ada, Bo, Cy y Dee.

E es el total de entradas de seguidores, I los bytes de entrada y B la línea más larga. Las cinco bases guardan listas de adyacencia y examinan hasta n distancias por remitente. C++ consulta map ordenado al relajar y formar la respuesta: O(I+n²+(n+E) log n). Go/Java/Rust usan tablas hash: tiempo esperado O(I+n²+E); Python convierte antes los nombres a listas de índices y tiene la misma cota esperada. Los nombres tienen hasta 30 letras. Las cotas hash suponen consultas habituales, sin garantizar ausencia de colisiones adversas. Como E≤n(n−1), omitiendo lectura se resume en O(n² log n) para C++ y O(n²) esperado para los demás.

Las bases C++/Java retienen O(n+E) nombres acotados y entradas, más la línea actual: pico O(n+E+B). Go conserva porciones de cadena respaldadas por las líneas; Python conserva toda la entrada dividida y listas de nombres e índices; Rust conserva la String de entrada y listas prestadas. Para esos tres una cota segura es O(I+n+E). Salen como mucho 100 nombres de 30 letras. No se reserva una matriz n×n de distancias. Hay que conservar espacios del tuit y tratar longitud exactamente 140, rutas repetidas y rutas con más saltos pero nombres más cortos.

## Soluciones optimizadas

Las tres versiones compactas recorren longitudes enteras crecientes hasta H=140. Un cubo contiene usuarios que podrían publicar con esa longitud; la máscara sent elimina apariciones tardías obsoletas. Los costes positivos garantizan que la primera aparición procesada sea mínima. Primero se marcan informados todos los seguidores y luego se programan sus retuits solo si la nueva longitud no supera H. Rust y Python terminan al estar todos informados; Go completa el bucle de cubos. El retorno anticipado es correcto: se pide el conjunto informado.

Go lee toda la entrada, guarda posiciones de listas y vuelve a analizarlas como máscaras de dos palabras. Hay una máscara por usuario y cubo. Con W=ceil(n/64) palabras generalizadas, el tiempo esperado es O(I+(n+H)W); I incluye leer las E entradas. El código reserva M=100 usuarios y W_M=2: pico O(I+(M+H)W_M+M), incluyendo bytes raw y cadena de entrada. No guarda una lista de E índices de aristas.

Rust lee mediante un búfer de 1024 bytes, interna nombres en una tabla abierta de 256 posiciones y usa u128 para audiencias y cubos. Como mucho 100 nombres no llenan la tabla; resuelve colisiones comparando nombres completos y sondeando linealmente, sin confiar solo en el hash. Un nombre puede aparecer como seguidor antes de su descripción, pero el primer descrito recibe id 0 y las filas posteriores encuentran su mismo id. El parser de longitud salta solo el resto de la última descripción y cuenta todo byte del tuit salvo el fin de línea. Con n≤100 y nombres≤30, máscaras y sondeos acotados cuestan constante; tiempo esperado O(I+n+H). Generalizar el dominio permitiría un factor n por colisiones adversas al internar, así que no se garantiza peor caso lineal. Todas las matrices y búferes de entrada/salida son fijos: espacio auxiliar O(1) para este problema, independiente de I y E. OUTPUT_SIZE=100·31+3+1=3104 cubre nombres, separadores y cantidad.

Python lee cada descripción y guarda su cola cruda de seguidores; solo cuando ese usuario puede enviar la divide y convierte los nombres a máscaras. No evita leer las otras líneas. set elimina potencias repetidas antes de que sum construya su unión (la entrada ya garantiza seguidores distintos). Las máscaras de hasta 100 bits ocupan como mucho cuatro limbs de 30 bits de CPython: coste acotado aquí. Tiempo esperado O(I+E+n+H), espacio O(I+n+H), contando las colas guardadas. Para n sin límite habría que contar el coste de limbs de enteros grandes. La función retorna al estar todos informados.

Se conservan pares de una misma ejecución: Go 0.031s/1524KB → 0.031s/1024KB; Rust 0.031s/552KB → 0.031s/204KB; Python 0.093s/1096KB → 0.078s/628KB. Go y Rust empatan en tiempo en estas ejecuciones; sobre todo reducen memoria. Se conservan las versiones sencillas y los comentarios sustanciales.

## Notas por lenguaje

Todos los puertos cuentan bytes ASCII como caracteres y conservan los espacios extremos del tuit. Dijkstra con arrays queda para claridad; cubos y máscaras explotan el límite fijo de 140. El parser incremental y u128 de Rust difieren de la entrada completa de Go y las colas crudas de Python. El generador ordena el conjunto de nombres antes de barajarlo con seed: mismo seed/modo da bytes idénticos con distintas semillas hash de Python.

Rigen los [criterios comunes](../../RATING_CRITERIA.md): solo tiempo estrictamente por debajo de 1024KB, referencias dispersas del compilador exacto, al menos un tick mostrado y fallback antiguo explícito. C++ tiene 29 rivales actuales: tiempo 1/30 a 672KB pasa. Java tiene 12: tiempo 3/13 y memoria 6/13 a 1600KB pasan top10. Go no tiene rival actual, pero sí uno Go 1.3. El fallback ordinario entre versiones da a la base tiempo 1/2 y memoria 2/2; a la compacta 1/2 en ambas. Ambas pasan top10; exactamente 1024KB de la compacta exige comparar memoria. La afirmación antigua de ausencia de rivales Go era incorrecta.

CPython tiene tres rivales exactos: el tercero, envío 10762869, usa 0.109s/944KB; límites 0.12535s y 1085.60KB cuando corresponde memoria. Base 0.093s/1096KB falla memoria y queda didáctica; compacta 0.078s/628KB pasa solo tiempo. Rust no tiene resultados ajenos elegibles en ninguna versión: rango numérico desconocido. Se conserva el asterisco compacto histórico; una revisión individual ligada a los fuentes contra el C++ Accepted sin cambios aporta cobertura cualitativa, sin inventar puesto. Las correcciones de documentación/pruebas no cambian métricas Accepted ni envíos.

**Envíos de las versiones sencillas en Timus**

G++ 13.2 x64 №11321936 · Go 1.14 x64 №11322073 · Java 1.8 №11321776 · Python 3.12 x64 №11321779 · Rust 1.75 x64 №11322074.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1871_dijkstra.cpp](1871_dijkstra.cpp) | G++ 13.2 x64 | dijkstra | O(I + n^2 + (n + E) log n) | AC | 0.015 s | 672 KB | 11321936 |
| [1871_dijkstra.go](1871_dijkstra.go) | Go 1.14 x64 | dijkstra | O(I + n^2 + E), expected | AC | 0.031 s | 1524 KB | 11322073 |
| [1871_dijkstra.java](1871_dijkstra.java) | Java 1.8 | dijkstra | O(I + n^2 + E), expected | AC | 0.109 s | 1600 KB | 11321776 |
| [1871_dijkstra.py](1871_dijkstra.py) | Python 3.12 x64 | dijkstra | O(I + n^2 + E), expected | AC | 0.093 s | 1096 KB | 11321779 |
| [1871_dijkstra.rs](1871_dijkstra.rs) | Rust 1.75 x64 | dijkstra | O(I + n^2 + E), expected | AC | 0.031 s | 552 KB | 11322074 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1871_dijkstra_optimized.go](1871_dijkstra_optimized.go) | Go 1.14 x64 | dijkstra | O(I + (n + H)W), expected | AC | 0.031 s | 1024 KB | 11317173 |
| [1871_dijkstra_optimized.rs](1871_dijkstra_optimized.rs) \* | Rust 1.75 x64 | dijkstra | O(I + n + H), expected | AC | 0.031 s | 204 KB | 11323125 |
| [1871_dijkstra_optimized.py](1871_dijkstra_optimized.py) | Python 3.12 x64 | dijkstra | O(I + E + n + H), expected | AC | 0.078 s | 628 KB | 11322813 |

\* Rust no tiene resultados ajenos elegibles en ninguna versión del compilador; su rango numérico es desconocido. Se conserva el marcador histórico y una revisión manual ligada a hashes aporta cobertura cualitativa.

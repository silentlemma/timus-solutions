# 1888. Experiencia de los pilotos

[Timus 1888](https://acm.timus.ru/problem.aspx?space=1&num=1888) · dificultad 463 · bfs

Problema original de Magaz Asanov, de la subregión oriental del NEERC 2011.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Verificación actual del código fuente.** Las tablas actuales vinculan los archivos revisados con envíos Accepted cuyo código está verificado. Las notas anteriores sobre envíos pendientes o filas históricas describen el estado previo al reenvío; sus afirmaciones de espera de Accepted quedan sustituidas por esta verificación. El tiempo y la memoria de cada fila actual proceden de su único envío indicado. Las versiones sencillas separadas se conservan por claridad y no son objetivos de optimización.

## Tarea

Cada uno de n vuelos llevó a dos de p pilotos, y la experiencia de uno
era exactamente un año mayor que la del otro; no se sabe cuál. Cada
experiencia es un número entero de años de 1 a 50. Hay que hallar la
mayor diferencia posible entre el piloto más y el menos experimentado y
unas experiencias que la den, o escribir −1 si los datos se
contradicen.

Tiempo:1 segundo. Memoria:64 MB. Identidades fijas y experiencia constante de cada piloto durante todos los vuelos.

## Entrada

Primera línea con enteros n,p (2≤n≤1000,2≤p≤50). Pilotos numerados 1..p. Cada una de las n líneas siguientes tiene dos IDs enteros distintos en ese rango. Una pareja puede repetirse; todos los p IDs participan, incluso posibles vértices sin aristas.

## Salida

Si hay contradicción, solo −1. Si no, primera línea con la máxima diferencia y segunda con p experiencias enteras en orden de IDs 1..p. Cada una en 1..50, cada vuelo difiere exactamente 1 y la asignación alcanza el máximo declarado. Cualquier asignación óptima así es válida.

## Comprobación

El manifiesto usa comprobador propio: divide por blancos, compara literalmente el primer token objetivo con la referencia y comprueba exactamente p enteros, rango 1..50, diferencia 1 por vuelo y max−min igual al objetivo. Si la referencia dice −1, acepta solo ese token. No impone dos líneas ni deduce optimalidad/inviabilidad: dependen del primer token de referencia. La validación independiente prueba referencias y salidas con unión-paridad y Floyd–Warshall, además de enumerar experiencias relativas en grafos pequeños.

## Ejemplos

### Ejemplo 1

Entrada:

```
5 5
1 2
2 3
3 4
4 5
1 2
```

Salida:

```
4
1 2 3 4 5
```

### Ejemplo 2

Entrada:

```
5 5
1 2
2 3
3 4
4 5
5 1
```

Salida:

```
-1
```

## Solución

Los pilotos de un vuelo difieren en uno, así que sus experiencias
tienen distinta paridad. Por tanto un grupo conexo de pilotos debe ser
bipartito; un ciclo impar significa −1.

Dentro de un grupo, dos pilotos a distancia k difieren como mucho en k,
así que la diferencia es como mucho el diámetro. Y se alcanza: la
experiencia 1 + (distancia a un extremo de un diámetro) cambia
exactamente en uno a lo largo de cada vuelo, porque en un grafo
bipartito las distancias de vecinos difieren en uno. Con p ≤ 50 el
diámetro es como mucho 49, así que los valores quedan en 1 … 50.

Grupos distintos se desplazan por separado, así que con dos o más la
respuesta es el 49 completo: un grupo alterna 1 y 2 según la paridad y
los demás alternan 49 y 50. Un BFS desde cada piloto cuesta
`O(p·(p + n))`.

El primer ejemplo propio es camino de cinco pilotos con vuelo 1–2 repetido. Diámetro 4 alcanzado con 1,2,3,4,5 años. El segundo es ciclo de longitud 5: alternar paridad no puede volver coherentemente al inicio, por eso −1.

Trampas:

- varios grupos dan 49 enseguida, por pequeños que sean;
- un grupo no puede superar su diámetro, aunque sea largo y estrecho;
- la misma pareja puede volar varias veces, lo que no cambia nada.

La verificación independiente usa unión-paridad para contradicciones y Floyd–Warshall para diámetro conexo. Para todos los grafos no vacíos de 2..5 pilotos, otra enumeración exhaustiva de ±1 sobre un bosque generador verifica directamente todos los vuelos y el óptimo. Incluye repeticiones, aislados, componente impar posterior, ciclos pares, densidad máxima y fallo de la heurística de dos BFS.

Sea I los bytes de entrada. Las bases tardan O(I+p·(p+n)) y guardan O(p+n) para grafo/BFS: cada vuelo aporta dos entradas incluso repetido. Coexisten solo un número constante de arreglos/colas, no una matriz p×p de todas las búsquedas. Python conserva tokens/enteros y porción de lista de aristas; Rust todo String/vector, para total O(I+p+n). Lectores C++/Go/Java tienen cota conservadora O(I+p+n) incluyendo tokens.

## Soluciones optimizadas

Go y Rust de máscaras guardan cada vecindad en un `uint64`/`u64` porque p≤50. BFS procesa capas completas: OR de vecindades menos vistos da la siguiente. Una arista dentro de la capa detecta ciclo impar; vecinos distan como mucho 1, así que igual paridad implica misma capa. Se verifican todas las componentes antes del resultado.

En una componente, BFS desde cada vértice conserva máxima excentricidad y distancias. Dos barridos no dan diámetro en grafos bipartitos generales. Varias componentes desplazan paridades a 1/2 y 50/49 para alcanzar 49. Vuelos duplicados se fusionan por OR.

Cada BFS visita hasta p palabras: modelo fijo 64 bits da O(I+n+p²). Ambos usan arreglos fijos MAX_PILOTS=50 y trabajo fijo, no asignaciones decrecientes con p. Espacio O(MAX_PILOTS) palabras, una de 64 bits por fila; no supone bitsets arbitrarios constantes.

Go lee 256 bytes syscall y escribe en 512; reintenta EINTR y avanza tras escrituras parciales. Acumula tokens decimales. Rust usa getchar/putchar C con `no_main` y retorno por runtime C, sin bloque crudo propio; declaraciones de carácter sin punteros. Bits<50, profundidad≤49 y experiencias≤50 en byte/`u8`; salida≤153 bytes cabe en 512 Go y 20 bytes de dígitos temporales.

C++/Java/Python reutilizan bases existentes, sin copias optimizadas idénticas. Los tres consumen menos 1024 KB: se compara solo tiempo. C++/Java pasan ranking ordinario, Python la comparación exacta escasa de abajo. Se quita estrella errónea Python; Go conserva marca histórica por clasificación numérica desconocida.

## Notas de lenguaje

Bases C++/Go/Java/Rust usan listas y arreglos completos de distancias; Python deque/diccionario alcanzable. Java BufferedReader+StreamTokenizer, no Scanner. max de Python conserva solo diccionarios actual/mejor, no todos. Java/Rust ensamblan O(p) texto, C++/Go/Python imprimen directamente. Syscall frente a E/S C de máscaras se detalla arriba. Go básico ahora lee cadenas y usa `strconv.Atoi` decimal; algoritmos/comentarios se conservan. Accepted anterior #11291114 a 0.062 s/1196 KB es HISTÓRICO de bytes anteriores; revisión necesita nuevo Accepted exacto.

La [política común](../../RATING_CRITERIA.md) compara solo tiempo estrictamente bajo 1024 KB, ambas métricas en otro caso; excluye rivales bajo 0.015 s; grupos exactos 1..10 usan referencia seleccionada y al menos un tick mostrado; fallback antiguo explícito. Sin primer puesto separado ni mejora 30%de admisión.

C++:31 actuales tras excluir 7 sub 0.015 s, tiempo 1/32 a 184 KB pasa. Java 18 rivales, tiempo 5/19 a 640 KB pasa. Python siete CPython exactos entre ocho familiares actuales: tercero #11131256 a 0.078 s/1180 KB permite 0.093 s; nuestros 0.078 s/712 KB pasan solo tiempo, sin sustituir comparación escasa por ranking ordinario. Rust sin actuales, fallback explícito a uno Rust 1.45 x64; ambos tiempo 1/2 bajo 1024 KB pasan top 10 habitual.

Go no tiene rivales elegibles en familia completa. No se inventa puesto ni fallo numérico. La máscara sin cambios y referencia C++ Accepted sin cambios apoyan revisión individual en el libro privado; el antiguo análisis de lote asistido por modelo se conserva como procedencia previa. Aprobación cualitativa no es ranking medido; la marca Go histórica queda por estado numérico desconocido. Go claro revisado espera por separado su propio Accepted.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1888_bfs.cpp](1888_bfs.cpp) | G++ 13.2 x64 | bfs | O(I + p (p + n)) time; O(I + p + n) total space | AC | 0.015 s | 184 KB | 11328316 |
| [1888_bfs.go](1888_bfs.go) | Go 1.14 x64 | bfs | O(I + p (p + n)) time; O(I + p + n) total space | AC | 0.031 s | 1188 KB | 11333360 |
| [1888_bfs.java](1888_bfs.java) | Java 1.8 | bfs | O(I + p (p + n)) time; O(I + p + n) total space | AC | 0.109 s | 640 KB | 11328380 |
| [1888_bfs.py](1888_bfs.py) | Python 3.12 x64 | bfs | O(I + p (p + n)) time; O(I + p + n) total space | AC | 0.078 s | 712 KB | 11328319 |
| [1888_bfs.rs](1888_bfs.rs) | Rust 1.75 x64 | bfs | O(I + p (p + n)) time; O(I + p + n) total space | AC | 0.031 s | 248 KB | 11328320 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1888_bfs_bitmask.go](1888_bfs_bitmask.go) \* | Go 1.14 x64 | bfs, bitmask | O(I + n + p^2) time; O(MAX_PILOTS) words | AC | 0.031 s | 312 KB | 11315257 |
| [1888_bfs_bitmask.rs](1888_bfs_bitmask.rs) | Rust 1.75 x64 | bfs, bitmask | O(I + n + p^2) time; O(MAX_PILOTS) words | AC | 0.015 s | 68 KB | 11315673 |

\* Go: Accepted, pero sin rivales elegibles no hay ranking numérico. Se conserva la marca previa de estado desconocido; revisión cualitativa explícita cubre la máscara sin inventar puesto.

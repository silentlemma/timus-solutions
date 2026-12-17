# 1684. Descomponer una palabra en prefijos de otra

[Timus 1684](https://acm.timus.ru/problem.aspx?space=1&num=1684) · dificultad 266 · strings

Problema original de Dmitry Ivankov, del X Campeonato Abierto Individual de la Universidad Estatal de los Urales, 28 de febrero de 2009.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Dadas una palabra y una segunda palabra, partir la segunda en trozos
que sean cada uno un prefijo no vacío de la primera, o informar de que
no se puede.

Límite de tiempo: 0,5 segundos. Límite de memoria: 64 MB.

## Entrada

Las dos palabras, una por línea, no vacías, de letras latinas
minúsculas, cada una de longitud a lo sumo 75000.

## Salida

No y, en la línea siguiente, los trozos separados por espacios, si
existe una partición; si no, Yes. Se acepta cualquier partición válida.

## Evaluación

El repositorio usa `judging: checker`. El runner proporciona salida guardada para casos estáticos y la del C++ de referencia configurado para generados. El comprobador no ejecuta un Accepted independiente ni decide factibilidad: exige que el primer token coincida exactamente, incluidas mayúsculas, con el primero de referencia. Para Yes acepta solo ese token, confiando en la referencia. Para No comprueba prefijos no vacíos y concatenación exacta al texto, sin exigir piezas de referencia ni mínimo de piezas. Ignora blancos, incluso las dos líneas del formato. Rechaza piezas ausentes, letras cambiadas, caso del veredicto y extras tras Yes.

## Ejemplos

### Ejemplo 1

Entrada:

```
bba
bbba
```

Salida:

```
No
b bba
```

### Ejemplo 2

Entrada:

```
cab
caba
```

Salida:

```
Yes
```

## Solución

Sea z[p] la longitud del prefijo más largo de la primera palabra que
empieza en la posición p de la segunda: la función Z de
word + "#" + last los da todos en tiempo lineal. Desde un corte en p el
siguiente trozo puede acabar en cualquiera de p + 1, …, p + z[p], pues
todo prefijo más corto también encaja. Así, los cortes alcanzables
forman siempre un rango entero 0, …, reach: se recorre p desde 0
mientras p ≤ reach y se extiende reach hasta p + z[p]. Cada corte q
recién cubierto recuerda el p que lo cubrió, y seguir esos enlaces
desde el final da los trozos.

Espacio auxiliar: Z didáctico guarda m+n+1 valores Z y n+1 predecesores, O(m+n) enteros más entrada, cadena combinada y salida. Hasta n piezas contienen n caracteres en total; cabeceras y respuesta espaciada también O(n). C++/Java/Python copian contenido; slices Go y &str Rust toman prestado texto retenido. Java guarda texto completo/StringBuilder, Python cadenas separadas y listas de int boxed, Go slices int nativos, Rust vectores usize. Todos O(m+n) con alfabeto/límites dados, distintas constantes. Cada corte recibe predecesor una vez, así que el rango interno no vuelve cuadrático el algoritmo.

Si el recorrido se detiene antes del final de la segunda palabra, la
respuesta es Yes. `O(m + n)` para palabras de longitudes m y n.

Trampas:

- tomar siempre el prefijo más largo puede fallar: para aab y aaab el
  voraz aa deja ab, mientras que a + aab funciona (test 06);
- las palabras de la respuesta están invertidas: No significa que hay
  partición;
- la respuesta puede tener 75000 piezas: reunirla o usar segmentos con búfer; no todas las versiones guardan toda la salida.

Aquí z[p] se indexa respecto al texto. En el arreglo Z de la cadena combinada ocupa la posición m + 1 + p, tras las m letras del patrón y el separador.

## Soluciones optimizadas

El nuevo algoritmo usa función prefijo y elección voraz de la última pieza más larga, en lugar de Z y cortes alcanzables hacia delante. El diccionario contiene prefijos: extender la última pieza hacia la izquierda solo puede acortar un prefijo anterior válido, por lo que la elección es segura. Se guarda la longitud coincidente en cada extremo, se reconstruyen cortes hacia atrás y se emiten segmentos originales. Enlaces y longitudes compactos reemplazan el búfer Z combinado y las copias de salida.

Salida/memoria: el matcher de prefijos registra el sufijo más largo que es prefijo del patrón para cada extremo. Al reconstruir hacia atrás marca bit 31 en matched[end]; longitud positiva≤75000 ocupa 17 bits y no toca la marca. El siguiente extremo es menor y aún sin marcar, sin lista aparte de cortes. C++/Go/Java/Rust escriben segmentos originales mediante stdio/búferes. Python crea bytearray, lo extiende copiando slices y escribe todo una vez: no streaming. Con p piezas mide n+p+3 bytes≤2 n+3, además de un slice temporal posible.

Go/Rust guardan entrada completa, prefix[m]/matched[n+1] de 32 bits y búfer de salida 4096. Python usa array("I") de cuatro bytes y entradas bytes, más salida O(n). C++ reserva MAX_LENGTH=75000 incluso para casos pequeños: dos cadenas 75001 bytes,75000 prefijos y 75001 matches,750006 bytes de elementos antes de stdio/escalares. Java reserva dos buffers 75000 bytes, arrays int de longitud real y entrada/salida 4096. Son reservas fijas distintas de arrays dinámicos O(m+n). Todas las alternativas tardan O(m+n); salida reunida o por bloques.

## Notas por lenguaje

Comparación de las versiones optimizadas con sus respectivas versiones básicas según las mediciones de las tablas.

- C++, Java, Python — menos tiempo y memoria.
- Go, Rust — menos memoria con el mismo tiempo.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1684_strings.cpp](1684_strings.cpp) | G++ 13.2 x64 | strings | O(m + n) | AC | 0.031 s | 6088 KB | 11342512 |
| [1684_strings.go](1684_strings.go) | Go 1.14 x64 | strings | O(m + n) | AC | 0.031 s | 7016 KB | 11342513 |
| [1684_strings.java](1684_strings.java) | Java 1.8 | strings | O(m + n) | AC | 0.14 s | 8564 KB | 11342515 |
| [1684_strings.py](1684_strings.py) | Python 3.12 x64 | strings | O(m + n) | AC | 0.25 s | 7060 KB | 11342517 |
| [1684_strings.rs](1684_strings.rs) | Rust 1.75 x64 | strings | O(m + n) | AC | 0.015 s | 4176 KB | 11342519 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1684_greedy_strings_optimized.cpp](1684_greedy_strings_optimized.cpp) | G++ 13.2 x64 | greedy, strings | O(pattern length + text length) | AC | 0.015 s | 840 KB | 11342600 |
| [1684_greedy_strings_optimized.go](1684_greedy_strings_optimized.go) | Go 1.14 x64 | greedy, strings | O(pattern length + text length) | AC | 0.031 s | 2080 KB | 11342601 |
| [1684_greedy_strings_optimized.java](1684_greedy_strings_optimized.java) | Java 1.8 | greedy, strings | O(pattern length + text length) | AC | 0.109 s | 1260 KB | 11342663 |
| [1684_greedy_strings_optimized.py](1684_greedy_strings_optimized.py) | Python 3.12 x64 | greedy, strings | O(pattern length + text length) | AC | 0.14 s | 1432 KB | 11342605 |
| [1684_greedy_strings_optimized.rs](1684_greedy_strings_optimized.rs) | Rust 1.75 x64 | greedy, strings | O(pattern length + text length) | AC | 0.015 s | 1300 KB | 11342650 |

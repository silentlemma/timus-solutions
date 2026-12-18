# 1160. Conectar todos los concentradores con el cable más largo lo más corto posible

[Timus 1160](https://acm.timus.ru/problem.aspx?space=1&num=1160) · dificultad 140 · dsu

Problema original de Andrew Stankevich, de la subregión norte del concurso regional ACM ICPC del noreste de Europa 2001.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

`2 ≤ N ≤ 1000` concentradores pueden unirse con `1 ≤ M ≤ 15000` cables
posibles de longitudes dadas. Elige cables que conecten cada
concentrador con todos los demás, directamente o a través de otros, de
modo que el cable más largo elegido sea lo más corto posible. Imprime
esa longitud, luego el número de cables y los cables.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

`N` y `M`, y luego `M` líneas con dos concentradores, numerados de 1 a
`N`, y una longitud, un entero de 1 a 10⁶.

Las conexiones forman un grafo no dirigido sin bucles y con como
mucho un cable por pareja no ordenada. Está garantizada la conexión
de los N concentradores, por lo que existe un árbol generador.

## Salida

Imprime la menor longitud máxima posible, después el número P de cables elegidos y luego P pares de extremos. Separa los números con espacios y/o saltos de línea. El ejemplo usa una línea por número de cabecera y una por cable, pero esa disposición es opcional. Se admite cualquier plan con la longitud máxima óptima.

## Evaluación

El verificador semántico compara tokens enteros e ignora la distribución de espacios. Comprueba el número declarado de pares, la disponibilidad de cada cable y la ausencia de repeticiones de un mismo cable no dirigido, la conectividad de todos los concentradores y que la longitud máxima declarada coincida con los cables elegidos. Obtiene el cuello de botella óptimo independientemente mediante búsqueda binaria sobre longitudes y pruebas de conectividad. El plan válido no tiene que ser un árbol; los programas enviados usan la disposición opcional de líneas del ejemplo.

La salida candidata usa enteros decimales ASCII con signo opcional, separados por espacios en blanco; se rechazan los guiones bajos internos.

## Ejemplos

### Ejemplo 1

Entrada:

```
5 7
1 2 4
2 3 2
3 4 4
4 5 1
1 5 9
2 5 6
1 3 4
```

Salida:

```
4
4
4 5
2 3
1 2
3 4
```

## Solución

El algoritmo de Kruskal construye un árbol generador desde los cables más
cortos, saltando un cable cuyos extremos ya están conectados, lo que dice
una unión de conjuntos disjuntos. El árbol que construye es un árbol
generador mínimo, y un árbol generador mínimo también minimiza su arista
más larga: cuando Kruskal añade su última arista, la más larga `e`, los
cables más cortos que `e` dejan los concentradores en al menos dos grupos
separados, así que todo plan conectado necesita un cable al menos tan
largo como `e`. La respuesta es la longitud de la última arista tomada, y
los `N − 1` cables del árbol son un plan válido. `O(M log M)` (`O(M log² M)` en Go).

M aristas, N padres DSU y hasta N-1 aristas elegidas ocupan
O(M+N) palabras, incluido O(M) temporal de ordenación cuando se
usa. C++ optimizado reserva MAX_EDGES=15000 y MAX_HUBS=1000
independientemente de M,N reales. Python/Rust simples y Go
optimizado añaden I bytes de entrada; los lectores acotados de
los otros optimizados evitan ese búfer completo. Salidas retenidas
usan O(N) registros de ancho limitado. DSU reduce caminos sin
unión por rango: cota amortizada conservadora O((M+N) log N),
no la inversa de Ackermann del caso con rangos. La ordenación
domina en el grafo conexo. Java optimizado usa Arrays.sort(long[])
de Java 8: típico O(M log M), peor caso conservador O(M²) para
la ruta dual-pivot quicksort. La base ordena objetos en O(M log M)
peor caso. Su tabla optimizada indica peor caso, no garantía logarítmica.

Detalles a tener en cuenta:

- el plan no tiene que ser un árbol, y se acepta cualquier plan con el
  menor cable más largo;
- hay que llegar a todos los concentradores, así que la respuesta la da la
  última arista que toma Kruskal, no la última considerada;
- las longitudes iguales no necesitan nada especial.

Los casos guardados y generados usan el verificador semántico, que calcula el cuello de botella óptimo de forma independiente. Cubren empates, árboles y redes conectadas mayores.

## Soluciones optimizadas

La variante C++ lee con un búfer de 4 KB y representa cada cable con 8 bytes: una longitud de 32 bits y dos concentradores de 16 bits. Las cotas permiten estos tipos. Un arreglo fijo reserva los 15000 registros, std::sort evita la copia de ordenación estable y Kruskal termina tras N−1 aristas elegidas. La salida numérica evita construir la cadena completa de la versión didáctica. La pareja seleccionada registra menor tiempo y memoria.

Java empaqueta cada cable en un long: longitud en los bits altos y diez bits por extremo. Con estas cotas la clave máxima cabe en cuarenta bits. Ordenar un arreglo primitivo evita objetos por arista y el analizador usa 4 KB. Se mantiene la distinción anterior entre trabajo típico O(M log M) y cota conservadora O(M²) en el peor caso. La pareja seleccionada registra menor tiempo y memoria.

Python compacto también empaqueta cada cable en un entero, en lugar de conservar una terna y todos los tokens de entrada. Convierte bloques acotados de 8192 bytes y solo mantiene el token incompleto entre lecturas. La ordenación sigue siendo O(M log M); aristas, padres y salida seleccionada requieren O(M+N) registros de anchura acotada. Disminuye la memoria del proceso sin cambiar el algoritmo de grafos.

Go conserva el bucle completo de Kruskal y la ordenación estable. La conversión tipada directa sustituye fmt.Fscan, manteniendo I bytes de entrada. Ambas versiones ya escriben con bufio.Writer y strconv.Itoa; no es una nueva optimización del búfer de salida. El tiempo seleccionado es menor, pero la memoria registrada es mayor que en Go básico.

Rust compacto lee mediante 4096 bytes, guarda cada cable como longitud u32 y dos extremos u16, ordena in situ con sort_unstable, termina tras N−1 cables y escribe incrementalmente mediante BufWriter. Se conserva Rust básico legible. La variante sustituida de entrada nativa no aporta otro algoritmo de grafos y queda en el archivo privado.

## Notas por lenguaje

Las cinco familias tienen evidencia Accepted del código exacto. La admisión numérica sigue los [criterios compartidos](../../RATING_CRITERIA.md); la excepción de memoria inferior a 1024 KB pertenece a esa prueba, no a la selección independiente del papel optimizado. Cada fila conserva tiempo y memoria de un mismo envío real.

Las parejas compactas de Python y Rust empatan en tiempo con sus respectivas bases legibles y usan menos memoria. Se conservan las bases por claridad. Se comparan las medidas seleccionadas del programa completo; no se garantiza una aceleración estable en cada ejecución.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1160_dsu.cpp](1160_dsu.cpp) | G++ 13.2 x64 | dsu | O(M log M) | AC | 0.031 s | 436 KB | 11281720 |
| [1160_dsu.go](1160_dsu.go) | Go 1.14 x64 | dsu | O(M log² M) | AC | 0.062 s | 1808 KB | 11304467 |
| [1160_dsu.java](1160_dsu.java) | Java 1.8 | dsu | O(M log M) | AC | 0.171 s | 3500 KB | 11281766 |
| [1160_dsu.py](1160_dsu.py) | Python 3.12 x64 | dsu | O(M log M) | AC | 0.078 s | 5864 KB | 11281753 |
| [1160_dsu.rs](1160_dsu.rs) | Rust 1.75 x64 | dsu | O(M log M) | AC | 0.015 s | 1104 KB | 11281779 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1160_dsu_optimized.cpp](1160_dsu_optimized.cpp) | G++ 13.2 x64 | dsu | O(M log M) | AC | 0.015 s | 208 KB | 11304463 |
| [1160_dsu_optimized.java](1160_dsu_optimized.java) | Java 1.8 | dsu | O(M²) worst case | AC | 0.078 s | 752 KB | 11304464 |
| [1160_dsu_optimized.py](1160_dsu_optimized.py) | Python 3.12 x64 | dsu | O(M log M) | AC | 0.078 s | 1448 KB | 11340915 |
| [1160_dsu_optimized.rs](1160_dsu_optimized.rs) | Rust 1.75 x64 | dsu | O(M log M) | AC | 0.015 s | 344 KB | 11341072 |
| [1160_dsu_optimized.go](1160_dsu_optimized.go) | Go 1.14 x64 | dsu | O(M log² M) | AC | 0.031 s | 2232 KB | 11331003 |

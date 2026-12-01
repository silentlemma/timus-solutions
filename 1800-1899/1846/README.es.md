# 1846. MCD 2010

[Timus 1846](https://acm.timus.ru/problem.aspx?space=1&num=1846) · dificultad 155 · segment_tree

Problema original de Alexey Samsonov, del Ural SU Contest en la sesión de verano de Petrozavodsk, agosto de 2010.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un multiconjunto de enteros positivos empieza vacío. Cada operación
añade un número o quita una copia de un número que está. Tras cada
operación imprimir el máximo común divisor de todo el multiconjunto; el
mcd del multiconjunto vacío se declara igual a 1.

Tiempo límite: 0.5 segundos. Memoria límite: 64 MB.

## Entrada

q (1 ≤ q ≤ 10⁵), luego q líneas "+ x" o "- x" con 1 ≤ x ≤ 10⁹. Solo se
quitan números presentes.

## Salida

El mcd tras cada operación, uno por línea.

## Evaluación

Se comparan exactamente los tokens separados por blancos, en orden: q respuestas enteras. Sobran, faltan o difieren tokens y falla; 6.0 difiere de 6. Pueden variar saltos de línea localmente, aunque se solicita una respuesta por operación en cada línea.

## Ejemplos

### Ejemplo 1

Entrada:

```
8
+ 12
+ 18
+ 12
- 12
+ 25
- 25
- 12
- 18
```

Salida:

```
12
6
6
6
1
6
18
1
```

## Solución

El MCD solo no deshace una eliminación. Cada inserción recibe una hoja por número de operación; cada valor guarda una pila de hojas ocupadas. Insertar escribe x, quitar legalmente extrae una hoja de x y escribe cero. Cero significa ausencia porque gcd(a,0)=a; quitar puede aumentar el MCD resultante y exige recalcular. Cada padre es el MCD de hijos: la raíz representa exactamente el multiconjunto activo. Valores positivos implican raíz cero solo al vaciarse; entonces imprime 1. Si un padre recalculado no cambia, tampoco cambia nada por encima y se puede parar.

Sea X≤10⁹ el valor máximo. Cada actualización visita O(log(q+1)) ancestros y cada MCD requiere O(log(X+1)) pasos de aritmética de palabra fija. Con búsquedas hash constantes esperadas, total esperado O(q log(q+1) log(X+1)); colisiones patológicas pueden añadir O(q²). Parar pronto ayuda casos concretos pero no sustituye la cota del peor recorrido. Árbol, pilas/mapas y entrada/salida retenida ocupan O(q), más pico O(I) de entrada completa Python/Rust para I bytes. Leer O(I), tokens ordinarios acotados I=O(q).

En el ejemplo propio coexisten dos 12 con 18. Quitar un 12 conserva 6, añadir 25 da 1, quitarlo restaura 6, quitar el último 12 eleva el MCD a 18 y quitar 18 deja vacío, respuesta 1.

Se conservan versiones claras de una hoja por inserción en todos los lenguajes. Duplicados se eliminan de uno en uno; un conjunto no basta. Validación actual: plegado directo del multiconjunto en historias pequeñas y oracle offline de intervalos activos en archivos grandes, no otro árbol de actualizaciones puntuales online.

## Soluciones optimizadas

C++, Go y Rust leen operaciones firmadas ±x, ordenan y deduplican valores, asignan hoja y multiplicidad a cada distinto. La hoja vale x si la cuenta es positiva, cero si no; copias adicionales solo cambian la cuenta. Búsqueda binaria encuentra ID. El MCD es asociativo y conmutativo: árbol iterativo de 2D para D valores no requiere rellenar a potencia de dos. Búsquedas ordenadas reemplazan el hash de pilas. C++ usa búfer fread rellenable de 4096 bytes, Go bufio; ±x cabe en 32 bits. Rust libera String tras analizar, guarda operaciones i32/árbol y cuentas u32, y escribe con BufWriter.

Java también lee todas las operaciones con parser de 65536 bytes en lugar de StreamTokenizer, pero mantiene una hoja por inserción y pilas enlazadas top/below primitivas en lugar de HashMap/ArrayDeque con enteros envueltos. La copia ordenada conserva duplicados; binarySearch sobre el mismo arreglo intacto elige índice consistente por valor. No usa las cuentas de multiplicidad de otros compactos.

Ambos Python suministrados leen todo de una vez y usan un árbol lista. El didáctico divide en tokens blancos, mantiene hoja por inserción/pilas por valor, reúne respuestas numéricas y escribe una vez. El compacto divide en líneas, asigna ID con diccionario, usa hoja por valor activo más cuenta, y escribe cadenas en bloques de 1024 y un resto final. Árbol y cuentas también son listas. No hay array("I") ni base por streaming en esta pareja; intentos viejos CPython no describen los archivos actuales. Ambos Accepted son PyPy 3.10.

Pares: C++ 0.203 s/8612 KB→0.078 s/2104 KB; Go 0.078 s/14000 KB→0.093 s/3420 KB; Java 0.234 s/20164 KB→0.125 s/10048 KB; Python 0.250 s/37060 KB→0.265 s/22284 KB; Rust 0.046 s/12328 KB→0.078 s/3148 KB. Go, Python y Rust cambian tiempo mostrado por memoria. Son parejas históricas, no un criterio de admisión independiente por porcentaje; se conservan sencillos.

## Notas por lenguaje

Valores y MCD≤10⁹, cuentas≤q≤100000, capacidad O(q), ±x nunca alcanza el mínimo firmado. Búfer rellenable pequeño no limita entrada total. El escáner de palabras Go sencillo solo necesita tokens cortos de signo/dígitos; StreamTokenizer Java representa estos enteros exactamente. Java y Rust sencillo acumulan O(q) de salida, Rust/Go/C++ compactos escriben por flujo. Ambos Python retienen O(I) de entrada dividida; Rust compacto libera String antes del proceso pero el pico de análisis sigue O(q+I).

Preprocesar C++/Go/Rust compactos cuesta O(q log(q+1)), luego búsquedas y actualizaciones, sin hipótesis hash. Para Java compacto S(q) es el coste de Arrays.sort(int[]): total O(S(q)+q log(q+1) log(X+1)). [Java 8 documenta](https://docs.oracle.com/javase/8/docs/api/java/util/Arrays.html#sort-int:A-) Dual-Pivot Quicksort con O(q log q) en muchos datos, no garantía universal de peor caso. Python compacto aún usa diccionario y tiene cota esperada. Estructuras O(q) en todos, con pico completo de entrada aparte.

Rigen [criterios comunes](../../RATING_CRITERIA.md). C++ tiene 174 rivales actuales: compacto tiempo/memoria 6/175 y 2/175 pasa. Java tiene 61: compacto 1/62 y 4/62 pasa, didáctico memoria 31/62 falla meta rápida pero se conserva.

Go tiene dos exactos, segundo 9784752 de 0.390 s/15896 KB da 0.4485 s y 18280.40 KB. PyPy seis exactos, tercero 11145845 de 0.312 s/39356 KB da 0.35880 s y 45259.40 KB. Rust seis exactos, tercero 11163530 de 0.140 s/14764 KB da 0.1610 s y 16978.60 KB. Ambas versiones de cada uno pasan ambas métricas del referente. Todos exceden 1024 KB, por lo que cuenta memoria. Se conservan bytes, mediciones e ID Accepted.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1846_segment_tree.cpp](1846_segment_tree.cpp) | G++ 13.2 x64 | segment_tree | Expected O(q log(q+1) log(X+1)); O(q) space | AC | 0.203 s | 8612 KB | 11304079 |
| [1846_segment_tree.go](1846_segment_tree.go) | Go 1.14 x64 | segment_tree | Expected O(q log(q+1) log(X+1)); O(q) space | AC | 0.078 s | 14000 KB | 11290662 |
| [1846_segment_tree.java](1846_segment_tree.java) | Java 1.8 | segment_tree | Expected O(q log(q+1) log(X+1)); O(q) space | AC | 0.234 s | 20164 KB | 11305869 |
| [1846_segment_tree.py](1846_segment_tree.py) | PyPy 3.10 x64 | segment_tree | Expected O(q log(q+1) log(X+1)); O(q+I) space | AC | 0.250 s | 37060 KB | 11290667 |
| [1846_segment_tree.rs](1846_segment_tree.rs) | Rust 1.75 x64 | segment_tree | Expected O(q log(q+1) log(X+1)); O(q+I) space | AC | 0.046 s | 12328 KB | 11290670 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1846_segment_tree_optimized.cpp](1846_segment_tree_optimized.cpp) | G++ 13.2 x64 | segment_tree | O(q log(q+1) log(X+1)); O(q) space | AC | 0.078 s | 2104 KB | 11305870 |
| [1846_segment_tree_optimized.go](1846_segment_tree_optimized.go) | Go 1.14 x64 | segment_tree | O(q log(q+1) log(X+1)); O(q) space | AC | 0.093 s | 3420 KB | 11305877 |
| [1846_segment_tree_optimized.java](1846_segment_tree_optimized.java) | Java 1.8 | segment_tree | O(S(q)+q log(q+1) log(X+1)); O(q) space | AC | 0.125 s | 10048 KB | 11307314 |
| [1846_segment_tree_optimized.py](1846_segment_tree_optimized.py) | PyPy 3.10 x64 | segment_tree | Expected O(q log(q+1) log(X+1)); O(q+I) space | AC | 0.265 s | 22284 KB | 11307371 |
| [1846_segment_tree_optimized.rs](1846_segment_tree_optimized.rs) | Rust 1.75 x64 | segment_tree | O(q log(q+1) log(X+1)); O(q+I) space | AC | 0.078 s | 3148 KB | 11305885 |

# 1846. Mantener el mcd de un multiconjunto cambiante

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

Se conservan versiones claras de una hoja por inserción en todos los lenguajes. Duplicados se eliminan de uno en uno; un conjunto no basta. Las pruebas independientes de `tests/test_oracle.py` verifican respuestas guardadas e historias pequeñas con semilla fija mediante plegado directo del multiconjunto y un oráculo offline de intervalos activos. También comparan cada caso generado con el programa Python legible mediante ese oráculo; es una comprobación funcional, mientras baterías completas separadas verifican los runtimes indicados.

Un segundo algoritmo básico usa una hoja por valor distinto y un contador de multiplicidad. La hoja vale x mientras el contador sea positivo y cero en otro caso. Las copias repetidas no cambian el mcd: solo las transiciones entre multiplicidad cero y positiva requieren actualizar el árbol. Se conserva el mismo invariante de la raíz, sin pilas de hojas de inserción. Es una representación distinta útil, no una afirmación de que todos los puertos sean más rápidos.

Go y Rust leen todas las operaciones con signo, ordenan y deduplican sus valores absolutos y buscan los identificadores comprimidos por búsqueda binaria. Con D valores distintos el árbol iterativo tiene 2D celdas; asociatividad y conmutatividad del mcd evitan rellenar a potencia de dos. La búsqueda ordenada no supone hashing. Rust libera el String de entrada tras analizarlo y usa operaciones i32 y contadores/árbol u32. Python asigna ID por primera aparición con diccionario, reserva q contadores y 2q celdas y escribe bloques de 1024 respuestas; la entrada se divide en líneas. Los tres se conservan como alternativas básicas útiles. El Go ordenado empata en tiempo mostrado con el Go de hojas por inserción y usa menos memoria. Python y Rust intercambian mayor tiempo mostrado por menor memoria. Son mediciones emparejadas de ejecuciones individuales, no aceleraciones garantizadas.

## Soluciones optimizadas

C++ optimizado usa el algoritmo por valores distintos y multiplicidades, compresión ordenada y un búfer fread rellenable de 4096 bytes. Sus tiempo y memoria registrados son menores que los de la versión legible por inserción.

Java mantiene una hoja por inserción, pero sustituye HashMap/ArrayDeque con objetos por pilas enlazadas primitivas en top/below. Lee todas las operaciones con un analizador de 65536 bytes, ordena una copia de valores y aplica binarySearch sobre el arreglo inmutable. Un valor repetido recibe un índice consistente; no hace falta deduplicar. Conserva toda la salida en StringBuilder. Tiempo y memoria emparejados son menores que en Java legible. Solo estos C++ y Java se etiquetan optimizados.

## Notas por lenguaje

Los valores y mcd son positivos y no superan 10⁹; el elemento neutro interno del árbol vacío es cero. Las multiplicidades no superan q≤100000; ±x cabe en 32 bits y nunca alcanza el mínimo negativo. Los lectores rellenables no limitan la entrada total. Ambos Python usan el PyPy indicado y retienen O(I) entrada; no hay una base de entrada en flujo. Rust comprimido libera la entrada tras analizarla, pero su pico incluye O(I). Todas las estructuras ocupan O(q), contabilizando entrada/salida retenidas cuando existen.

La compresión ordenada de C++/Go/Rust cuesta O(q log(q+1)); búsquedas y actualizaciones totalizan O(q log(q+1) log(X+1)) operaciones enteras de máquina sin hipótesis hash. En Java compacto S(q) es el coste de Arrays.sort(int[]): O(S(q)+q log(q+1) log(X+1)); quicksort de doble pivote de Java 8 tiene rendimiento típico O(q log q) y cota conservadora peor O(q²). Ambos Python aún usan diccionarios y mantienen la calificación de tiempo esperado.

La auditoría actual de fuentes exactos cubre las cinco familias según los [criterios compartidos](../../RATING_CRITERIA.md). Go/Python/Rust legibles ya cumplen; sus alternativas básicas explican el intercambio de memoria y tiempo. C++ y Java tienen optimizaciones aptas y conservan sus bases legibles. Todas las memorias comparadas superan 1024 KB y se comprueban ambas métricas. Nombres, compiladores y mediciones Accepted emparejadas figuran solo en las tablas.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1846_segment_tree.cpp](1846_segment_tree.cpp) | G++ 13.2 x64 | segment_tree | Expected O(q log(q+1) log(X+1)); O(q) space | AC | 0.203 s | 8612 KB | 11304079 |
| [1846_segment_tree.go](1846_segment_tree.go) | Go 1.14 x64 | segment_tree | Expected O(q log(q+1) log(X+1)); O(q) space | AC | 0.078 s | 14000 KB | 11290662 |
| [1846_sorting_segment_tree.go](1846_sorting_segment_tree.go) | Go 1.14 x64 | sorting, segment_tree | O(q log(q+1) log(X+1)); O(q) space | AC | 0.078 s | 3400 KB | 11341183 |
| [1846_segment_tree.java](1846_segment_tree.java) | Java 1.8 | segment_tree | Expected O(q log(q+1) log(X+1)); O(q) space | AC | 0.234 s | 20164 KB | 11305869 |
| [1846_segment_tree.py](1846_segment_tree.py) | PyPy 3.10 x64 | segment_tree | Expected O(q log(q+1) log(X+1)); O(q+I) space | AC | 0.250 s | 37060 KB | 11290667 |
| [1846_hashing_segment_tree.py](1846_hashing_segment_tree.py) | PyPy 3.10 x64 | hashing, segment_tree | Expected O(q log(q+1) log(X+1)); O(q+I) space | AC | 0.265 s | 22284 KB | 11307371 |
| [1846_segment_tree.rs](1846_segment_tree.rs) | Rust 1.75 x64 | segment_tree | Expected O(q log(q+1) log(X+1)); O(q+I) space | AC | 0.046 s | 12328 KB | 11290670 |
| [1846_sorting_segment_tree.rs](1846_sorting_segment_tree.rs) | Rust 1.75 x64 | sorting, segment_tree | O(q log(q+1) log(X+1)); O(q+I) space | AC | 0.078 s | 3148 KB | 11305885 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1846_segment_tree_optimized.cpp](1846_segment_tree_optimized.cpp) | G++ 13.2 x64 | segment_tree | O(q log(q+1) log(X+1)); O(q) space | AC | 0.078 s | 2104 KB | 11305870 |
| [1846_segment_tree_optimized.java](1846_segment_tree_optimized.java) | Java 1.8 | segment_tree | O(S(q)+q log(q+1) log(X+1)); O(q) space | AC | 0.171 s | 10052 KB | 11341214 |

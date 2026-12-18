# 2115. Ordenar una fila con a lo sumo un intercambio

[Timus 2115](https://acm.timus.ru/problem.aspx?space=1&num=2115) · dificultad 228 · sorting

Problema original de Ivan Smirnov, de la Olimpiada Académica Universitaria Escolar de Informática 2019.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Dada una secuencia de `1≤n≤100000` alturas `0≤a[i]≤10⁹`, determina
si ya es no decreciente o no creciente. Si no, encuentra un intercambio
de dos posiciones distintas que produzca cualquiera de los órdenes, o
demuestra que uno no basta. Se permiten iguales. Límites: 1 s y 256 MB.

## Entrada

Primera línea n; segunda línea las n alturas enteras en el orden actual.

## Salida

Si ya es monótona en algún sentido, imprime `Nothing to do here`.
En otro caso, si es posible, imprime `Yes` y en la línea siguiente dos
posiciones distintas desde 1 cuyo intercambio sirva. Cualquiera es válido.
Si no existe, imprime `No hope`.

## Evaluación

El primer token de la referencia determina el tipo de respuesta. Para Nothing to do here y No hope se exige la secuencia exacta de tokens. Para Yes deben aparecer tres tokens, Yes y dos índices distintos de 1 a n. El verificador realiza el intercambio y comprueba ambos órdenes monótonos. Se acepta cualquier par válido en cualquier orden.

## Ejemplos

### Ejemplo 1

Entrada:

```
5
9 9 4 1 1
```

Salida:

```
Nothing to do here
```

### Ejemplo 2

Entrada:

```
6
0 3 1 3 4 9
```

Salida:

```
Yes
2 3
```

## Solución

Las bases ordenan una copia para obtener el objetivo no decreciente;
su inversa es el no creciente. Coincidir con uno implica no cambiar nada.
Si no, se enumeran diferencias con cada objetivo. Un intercambio solo
cambia dos posiciones: deben ser exactamente i,j y cumplir
`a[i]=target[j]`, `a[j]=target[i]`. También es suficiente, pues el resto
ya coincide. Probar ambos objetivos es completo.

Sea I bytes,C++/Go/Python/Rust con sorting toman O(I+n*log(n+1)),O(n) de espacio para los arreglos, más la entrada retenida. Java 8 long[] primitivo usa quicksort doble pivote:cota conservadora peor O(I+n²),sin prometer universal O(n log n);caso equilibrado O(n log n). [Nota Java 8](https://docs.oracle.com/javase/8/docs/api/java/util/Arrays.html#sort-long:A-) no garantiza universal peor caso. Bytecode OpenJDK 8 u 504 fijado también revisado:long[] divide recursivamente sin fallback heap/profundidad. Arrays,workspace posible de mezcla y pila cubiertos por O(n). No afecta Java lineal.

## Soluciones optimizadas

Los `two_pointers` evitan ordenar y copiar objetivos. Para no decrecer,
se halla la primera inversión `a[p]>a[p+1]` y se extiende p a la izquierda
por valores iguales hasta l; se halla la última `a[q-1]>a[q]` y se
extiende q a la derecha por iguales hasta r. Se intercambian l,r y se
verifica todo. Si falla, se restaura el array y se repite para no crecer,
comparando `direction*a[i]` con direction=−1. Los valores quedan en
`[-10⁹,10⁹]`, dentro de 32 bits con signo. Si ya era monótono, primero
se devuelve la frase obligatoria de no cambiar nada.

¿Por qué son necesarios esos extremos? Si intercambiar i<j arregla el
orden creciente, allí había H>L y todos los valores intermedios sin
cambiar están entre L y H. La primera inversión está al final de la
racha H que empieza en i; no puede extenderse antes de i, porque ese H
sin cambiar excedería el nuevo L. Extender a la izquierda recupera i.
La última inversión está al principio de la racha L que acaba en j;
no puede seguir después de j, pues el nuevo H excedería su sucesor L.
Extender a la derecha recupera j. Todo intercambio posible es el probado;
la comprobación completa prueba suficiencia y fallar ambos sentidos,
imposibilidad. Las rachas iguales importan, como en `1,2,2,1`.

## Notas por lenguaje

Python conserva la ordenación. Las cuatro versiones lineales almacenan O(n) alturas y usan O(1) espacio adicional de búsqueda. Go y Rust conservan además I bytes de entrada. C++ y Java leen con búfer.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2115_sorting.cpp](2115_sorting.cpp) | G++ 13.2 x64 | sorting | O(I+n*log(n+1)) | AC | 0.109 s | 2532 KB | 11308132 |
| [2115_sorting.go](2115_sorting.go) | Go 1.14 x64 | sorting | O(I+n*log(n+1)) | AC | 0.140 s | 5696 KB | 11294785 |
| [2115_sorting.java](2115_sorting.java) | Java 1.8 | sorting | O(I+n²) | AC | 0.140 s | 3644 KB | 11308139 |
| [2115_sorting.py](2115_sorting.py) | Python 3.12 x64 | sorting | O(I+n*log(n+1)) | AC | 0.140 s | 15740 KB | 11294788 |
| [2115_sorting.rs](2115_sorting.rs) | Rust 1.75 x64 | sorting | O(I+n*log(n+1)) | AC | 0.062 s | 3504 KB | 11308149 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2115_two_pointers_optimized.cpp](2115_two_pointers_optimized.cpp) | G++ 13.2 x64 | two_pointers | O(I+n) | AC | 0.015 s | 520 KB | 11308152 |
| [2115_two_pointers_optimized.go](2115_two_pointers_optimized.go) | Go 1.14 x64 | two_pointers | O(I+n) | AC | 0.046 s | 4052 KB | 11307992 |
| [2115_two_pointers_optimized.java](2115_two_pointers_optimized.java) | Java 1.8 | two_pointers | O(I+n) | AC | 0.125 s | 848 KB | 11307994 |
| [2115_two_pointers_optimized.rs](2115_two_pointers_optimized.rs) | Rust 1.75 x64 | two_pointers | O(I+n) | AC | 0.046 s | 2140 KB | 11307999 |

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

Primera línea n; segunda línea las n alturas en el orden actual.

## Salida

Si ya es monótona en algún sentido, imprime `Nothing to do here`.
En otro caso, si es posible, imprime `Yes` y en la línea siguiente dos
posiciones distintas desde 1 cuyo intercambio sirva. Cualquiera es válido.
Si no existe, imprime `No hope`.

## Evaluación

Checker propio divide por blanco en tokens sensibles a mayúsculas. Para `Nothing to do here`/`No hope` exige secuencia del veredicto requerido. Para `Yes`,exactamente 3 tokens:Yes y dos índices decimales distintos 1..n. Aplica intercambio y comprueba TODO el orden creciente o decreciente. Índices invertidos y otra solución válida aceptados;ejemplo solo muestra una. Se validan entradas/veredictos independientemente,no se confía sin más en intercambio de referencia.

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

Sea I bytes,C++/Go/Python/Rust con sorting toman O(I+n*log(n+1)),O(n)arrays más entrada retenida. Java 8 long[] primitivo usa quicksort doble pivote:cota conservadora peor O(I+n²),sin prometer universal O(n log n);caso equilibrado O(n log n). [Nota Java 8](https://docs.oracle.com/javase/8/docs/api/java/util/Arrays.html#sort-long:A-) no garantiza universal peor caso. Bytecode OpenJDK 8 u 504 fijado también revisado:long[] divide recursivamente sin fallback heap/profundidad. Arrays,workspace posible de mezcla y pila cubiertos por O(n). No afecta Java lineal.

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

Hay un número constante de recorridos: `O(n)` tiempo, `O(1)` estado de
búsqueda más la secuencia de `O(n)` celdas. Go y Rust retienen toda la
entrada; el split de Python puede retener una línea entera de tokens.
Ese espacio cuenta, no es constante. C++ usa búfer de bytes y un vector
de 32 bits; Java un int[]; Python `array('i')` en vez de enteros objeto.
No se construyen objetivos ordenados o invertidos.

Pares Accepted actuales intactos:C++0.109→0.015 s/2532→520 KB;Go 0.140→0.046 s/5696→4052 KB;Java 0.140→0.125 s/3644→848 KB;Rust 0.062→0.046 s/3504→2140 KB;Python 0.140→0.203 s/15740→8564 KB. Son observaciones de compromiso,no admisión por mejorar 30%ni por cualquier métrica mejorada. Python lineal es más lento aquí;reducir memoria sola NO cumple criterio común.

[Criterios comunes](../../RATING_CRITERIA.md):top 10 Otop 15% ordinario,empates comparten puesto,porcentaje arriba.1–10 rivales EXACTOS SUSTITUYEN puestos por referencia 1/2/3,15% y mínimo tic. Nuestra memoria<1024 KB exime memoria,si no AMBAS. Excluir autor/externos<0.015 s ANTES de cohorte;elevar solo propios menores. Sin primer puesto/mejora 30%/IDfecha separados. C++lineal 520 KBsolo tiempo 1/74,Java 848 KBsolo tiempo 1/25. Go UNrival exacto 1.14#10538001 a 0.093 s/7724 KB da 0.109 s/8882.60 KB. Lineal 0.046 s/4052 KBpasa AMBAS,sorting 0.140 s/5696 KBfalla tiempo. Hay comparación real,no ausencia formal de rivales.

## Notas por lenguaje

Son algoritmos distintos:`sorting` y `two_pointers` lineal quedan juntos. Prueba de extremos necesaria/suficiente arriba cubre ambos sentidos/rachas iguales;validar array ENTERO y restaurar intento fallido. Alturas 0..10⁹y sus negaciones caben 32 bits con signo;Java StreamTokenizer≤10⁹exacto double ANTES de long. C++/Java lineales buffers 4096 bytes;Go/Rust guardan toda entrada O(I+n);Python array('i') puede retener split de línea completa O(W+n),Wmáximos bytes por línea. Bases Python/Rust también O(I+n),C++/Go/Java sorting O(n)arrays con entrada acotada. Lineales tiempo O(I+n),estado de búsqueda O(1)NOespacio total constante. Ejemplos propios 9,9,4,1,1 ya decreciente;0,3,1,3,4,9 se arregla 2↔3 en 0,1,3,3,4,9.

Rust sin actuales 1.75 pero CINCO antiguos 1.25/1.45/1.58:fallback explícito todas versiones usa puestos ordinarios,no topes escasos exactos. Lineal 3/6 tiempo,2/6 memoria pasa AMBAS;sorting 5/6,5/6 también. Familia Python actual 31 rivales,incluidos 13 exactosCPython 3.12:lineal tiempo 25/32 FALLA,memoria 1/32 pasa,conserva estrella. Sorting Python 3/32 tiempo,5/32 memoria pasa AMBAS y cubre rápida sin duplicación. C++sorting 43/74 tiempo 42/74 memoria queda didáctica.Java sorting 1/25,2/25 pasa AMBAS.Sin aprobación cualitativa.Los diez fuentes tienen Accepted verificado,sin cambios de bytes ni pares métricos.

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
| [2115_two_pointers.cpp](2115_two_pointers.cpp) | G++ 13.2 x64 | two_pointers | O(I+n) | AC | 0.015 s | 520 KB | 11308152 |
| [2115_two_pointers.go](2115_two_pointers.go) | Go 1.14 x64 | two_pointers | O(I+n) | AC | 0.046 s | 4052 KB | 11307992 |
| [2115_two_pointers.java](2115_two_pointers.java) | Java 1.8 | two_pointers | O(I+n) | AC | 0.125 s | 848 KB | 11307994 |
| [2115_two_pointers.py](2115_two_pointers.py) \* | Python 3.12 x64 | two_pointers | O(I+n) | AC | 0.203 s | 8564 KB | 11308151 |
| [2115_two_pointers.rs](2115_two_pointers.rs) | Rust 1.75 x64 | two_pointers | O(I+n) | AC | 0.046 s | 2140 KB | 11307999 |

\* Aceptada; aún no cumple el objetivo de clasificación. Puede optimizarse más.

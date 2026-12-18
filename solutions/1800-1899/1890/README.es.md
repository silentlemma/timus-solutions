# 1890. Dinero de la nada

[Timus 1890](https://acm.timus.ru/problem.aspx?space=1&num=1890) · dificultad 464 · fenwick

Problema original de Dmitry Ivankov, de la subregión oriental del NEERC 2011.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un árbol con raíz contiene n empleados, numerados de 0 a n − 1, con
raíz 0. Cada vértice tiene un salario entero no negativo. Hay que
procesar q actualizaciones condicionales en el orden dado:

- `employee x y z`: si el salario actual de x es estrictamente menor
  que y, aumentarlo en z;
- `department x y z`: si el salario medio actual del subárbol de x es
  estrictamente menor que y, aumentar en z cada salario de ese
  subárbol, incluido x.

Hay que obtener todos los salarios finales. El árbol no cambia.
Los límites son 1 segundo y 64 MB.

## Entrada

La primera línea contiene n, q y el salario inicial s₀ de la raíz:
1 ≤ n, q ≤ 50 000 y 0 ≤ s₀ ≤ 10⁹.

Para cada i de 1 a n − 1, la siguiente línea contiene su padre pᵢ y
su salario inicial sᵢ, con 0 ≤ pᵢ < i y 0 ≤ sᵢ ≤ 10⁹.

Las siguientes q líneas contienen las actualizaciones en el formato
anterior, con 0 ≤ x < n y 1 ≤ y, z ≤ 10⁹.

## Salida

Escribir los n salarios finales, uno por línea, en orden creciente de
número de vértice.

## Evaluación

El repositorio compara exactamente cadenas de tokens separadas por blancos, sin convertir a enteros. Por eso 01 difiere de 1, igual que +1 de 1. Espacios y saltos entre tokens no afectan a la comparación; la presentación solicitada sigue siendo un salario por línea.

## Ejemplos

### Ejemplo 1

Entrada:

```
5 6 3
0 2
0 9
1 4
2 1
employee 3 4 10
department 1 4 2
department 0 5 1
employee 2 10 99
department 2 7 3
employee 0 5 2
```

Salida:

```
6
5
13
7
5
```

## Solución

Ordenar el árbol en preorden. Sean tin[x] la posición de x y size[x]
el tamaño de su subárbol. El subárbol ocupa exactamente el intervalo
[tin[x], tin[x] + size[x]).

Como cada padre tiene un número menor que sus hijos, calcular los
tamaños de subárbol sumándolos a sus padres en orden decreciente de
vértice. Después procesar los vértices en orden creciente. Cada padre
reserva un bloque consecutivo de longitud size[x] para un hijo x,
después de su propia posición y de los bloques de hijos ya reservados.
Así se obtienen las posiciones de preorden en `O(n)`, sin recursión.

Mantener los salarios en este orden mediante dos árboles de Fenwick
que permiten sumar un valor en un intervalo y consultar su suma.
Para construir esta estructura, sea dᵢ la diferencia entre salarios
consecutivos, con índices desde 1, donde d₁ es el primer salario.
El primer árbol guarda dᵢ y el segundo guarda (i − 1)dᵢ. Si sus sumas
de prefijo hasta k son B₁(k) y
B₂(k), la suma de los primeros k salarios es k·B₁(k) − B₂(k). Sumar z
en un intervalo solo cambia las dos diferencias de sus extremos, por
lo que cada árbol necesita únicamente dos actualizaciones puntuales.
La suma de un intervalo es la diferencia de dos sumas de prefijo.

Para `employee`, consultar el intervalo de un solo elemento de x.
Para `department`, consultar todo su subárbol y llamar S a la suma.
La condición de la media se comprueba exactamente como S < y·size[x],
sin división ni números de coma flotante. Si se cumple la desigualdad
estricta correspondiente, sumar z en el mismo intervalo; en otro caso
no cambiar nada.

Los intervalos de preorden seleccionan exactamente los empleados
indicados. La fórmula de Fenwick devuelve la suma de salarios actual
después de todas las operaciones anteriores, por lo que tanto la
condición como el incremento coinciden con la operación requerida.
Al terminar, deshacer la construcción del primer árbol de Fenwick:
en orden decreciente de índice, restar cada entrada de su padre de
Fenwick. Las entradas pasan a contener las diferencias actuales dᵢ.
Una suma de prefijos recupera todos los salarios en tiempo lineal;
escribirlos en el orden original de vértices.

Cada consulta o incremento cuesta `O(log n)`. Construir los árboles
iniciales acumulando cada entrada en su padre de Fenwick en orden
creciente de índice. Tanto la inicialización como la recuperación
final son lineales, así que el tiempo total es `O(n + q log n)` y
los árboles usan `O(n)` de memoria.

En el ejemplo propio, la igualdad deja intacto al empleado 3. Departamento 1 cambia 2 y 4 por 4 y 6. La raíz tiene suma 23 y media 4.6: se añade 1 a todos. Empleado 2 ahora iguala el umbral 10 y no cambia. Departamento 2 tiene media 6, menor que 7, y sus salarios quedan 13 y 5. La última operación deja la raíz en 6; salida por ID original: 6, 5, 13, 7, 5.

Trampas:

- la igualdad con el umbral no activa una actualización;
- un subárbol incluye su raíz y todos sus descendientes;
- los números originales de un subárbol no tienen por qué ser consecutivos;
- usar enteros con signo de 64 bits para salarios, sumas, diferencias
  ponderadas y productos como y·size[x]; los enteros de Python bastan;
- escribir por número de vértice, no por posición de recorrido.

La versión didáctica en C++ divide el mismo arreglo en preorden en bloques de unos √N empleados. Cada bloque guarda su suma y un incremento común a todos sus salarios. Un incremento de bloque completo solo actualiza esos dos valores. En los extremos del intervalo se procesan salarios individuales. La suma ya incluye el incremento común y al leer un salario se añade ese incremento al valor guardado. Cada solicitud visita O(√N) bloques y salarios individuales. Para Q solicitudes, tiempo O(N + Q√N) y espacio O(N).

## Soluciones optimizadas

Las cinco implementaciones con árboles de Fenwick usan la fórmula de suma de intervalo anterior. Inicializan y recuperan los salarios en O(N) y procesan cada solicitud en O(log N). Las cinco cubren el conjunto optimizado según los criterios de clasificación guardados.

## Notas por lenguaje

El O(n) anterior describe los árboles y arreglos de trabajo, no todo el almacenamiento de entrada por lenguaje. Sea I los bytes de entrada. Go retiene el slice completo de ioutil.ReadAll; el iterador Python retiene la lista completa de tokens split; Rust conserva todo el String de entrada. Espacio total O(I+n), o O(n+q) si longitudes de tokens y separadores están acotadas. Los del de Python reducen constantes, no eliminan asintóticamente la entrada. Java lee mediante BufferedInputStream y construye O(n) texto de salida. Ambos C++ usan streams y comandos de longitud limitada. Java/C++ usan por tanto O(n) almacenamiento de algoritmo y E/S con los límites numéricos dados. Go escribe con bufio, Python une cadenas, Rust construye String; la salida es O(n) porque los dígitos salariales están acotados.

Con lectura incluida, Fenwick tarda O(I+n+q log n). Construcción e inversión lineales son operaciones reales de los fuentes, no n consultas puntuales. El C++ docente por bloques tarda O(I+n+q√n). Se conserva como otro algoritmo claro aunque sus 0.203 s / 1600 KB no cumplan el objetivo temporal rápido. Se preservan código y comentarios, sin reemplazarlo por una copia optimizada.

Salarios, sumas y diferencias ponderadas de ancho fijo son enteros con signo de 64 bits; Python usa precisión arbitraria. Cota salarial conservadora: (q+1)·10⁹ ≤ 50,001,000,000,000; suma ≤ 2,500,050,000,000,000,000. La suma de valores absolutos de diferencias ponderadas iniciales y ambos cambios de frontera por petición no supera 6,249,975,000,000,000,000 < 2⁶³−1. Se compara suma exacta con y·size, nunca división redondeada. Las diferencias pueden ser negativas aunque los salarios no. Padre anterior al hijo permite reserva iterativa de intervalos; ningún programa recorre recursivamente una cadena de 50 000 nodos.

La verificación independiente usa DFS iterativo por listas de hijos y segment tree con incrementos diferidos, no reserva de intervalos ni doble Fenwick. En árboles pequeños se contrasta con simulación literal siguiendo antecesores. Incluye todos los árboles con padre anterior y n ≤ 4, salarios 0/1/2 y todas las parejas ordenadas de cuatro operaciones representativas sobre raíz/hoja; además umbrales activos aleatorios, igualdad, medias fraccionarias, IDs intercalados, sumas de 64 bits, n/q máximos, límites de búfer y ceros decimales iniciales.

Los [criterios comunes](../../RATING_CRITERIA.md) comparan aquí ambas métricas: toda memoria indicada es al menos 1024 KB. En cachés completas guardadas, C++ Fenwick tiene tiempo 2/44 y memoria 1/44, Java 2/16 y 1/16: pasan top diez. Go tiene un rival exacto #10947868 a 0.281 s / 17892 KB; límites 0.32315 s / 20575.80 KB, nuestro 0.046 s / 11840 KB pasa. Rust tiene dos exactos: segundo #11121983 a 0.203 s / 6900 KB permite 0.23345 s / 7935 KB; nuestro 0.046 s / 7924 KB pasa ambas métricas. CPython no tiene rival exacto; la familia actual contiene dos PyPy 3.10. El ranking familiar ordinario da 3/3 en cada métrica a nuestro CPython, pasando top diez. Es comparación explícita entre intérpretes distintos, no regla escasa exacta ni rival CPython inventado. Son posiciones guardadas, no consultas nuevas. Bytes de los seis fuentes y pares de métricas/IDs Accepted intactos.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1890_sqrt_decomposition.cpp](1890_sqrt_decomposition.cpp) | G++ 13.2 x64 | sqrt_decomposition | O(I + n + q sqrt(n)) time; O(n) space | AC | 0.203 s | 1600 KB | 11315962 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1890_fenwick.cpp](1890_fenwick.cpp) | G++ 13.2 x64 | fenwick | O(I + n + q log n) time; O(n) total space | AC | 0.062 s | 2728 KB | 11291127 |
| [1890_fenwick.go](1890_fenwick.go) | Go 1.14 x64 | fenwick | O(I + n + q log n) time; O(I + n) total space | AC | 0.046 s | 11840 KB | 11291128 |
| [1890_fenwick.java](1890_fenwick.java) | Java 1.8 | fenwick | O(I + n + q log n) time; O(n) total space | AC | 0.187 s | 6316 KB | 11291133 |
| [1890_fenwick.py](1890_fenwick.py) | Python 3.12 x64 | fenwick | O(I + n + q log n) time; O(I + n) total space | AC | 0.843 s | 29672 KB | 11291131 |
| [1890_fenwick.rs](1890_fenwick.rs) | Rust 1.75 x64 | fenwick | O(I + n + q log n) time; O(I + n) total space | AC | 0.046 s | 7924 KB | 11291135 |

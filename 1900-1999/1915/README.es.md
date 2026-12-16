# 1915. Una pila que puede duplicar su contenido

[Timus 1915](https://acm.timus.ru/problem.aspx?space=1&num=1915) · dificultad 228 · simulation

Problema original de Denis Dublennykh, de la subregión oriental del NEERC 2012.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Comenzar con una pila vacía. Un positivo se apila; −1 retira y muestra
la cima; 0 pone una copia completa encima, manteniendo el orden desde
el fondo hasta la cima. Mostrar todos los valores retirados en orden.
Se garantiza que la pila no está vacía en cada retirada. Su altura real
puede crecer exponencialmente. Límites: 2 segundos, 128 MB.

## Entrada

n, 1≤n≤1 000 000, y n líneas con un entero x por línea:
−1, 0, o un valor en [1,1 000 000 000].

## Salida

Un valor retirado por línea, en orden cronológico. Sin retiradas, salida vacía.

## Evaluación

Comparación exacta de los tokens enteros y su orden.

## Ejemplos

```
10
2
5
0
-1
7
0
-1
-1
-1
9
```

```
5
7
2
5
```

## Solución

Guardar las operaciones y contar sus P retiradas. Sea r el número de
retiradas pendientes. Conservar solo los últimos min(h,r) valores de
la pila real, cuya altura h puede ser enorme. Nada más profundo puede
aparecer sin gastar más de r retiradas. Si P=0 no hay salida; con r=0
las operaciones restantes no importan.

Usar un arreglo circular de capacidad física P, fondo lógico b y tamaño s.
La capacidad lógica r disminuye y puede ser menor que P. Al apilar,
si s=r, descartar primero el fondo guardado y añadir al nuevo extremo
lógico. Al retirar, mostrar el último valor y decrementar s y r.

Al duplicar, mantener intacta la parte superior existente. Si s=r,
ignorar la copia: ya se conocen todos los valores observables. En otro
caso se conoce la pila real completa de tamaño s. Añadir debajo solo
q=min(s,r−s) valores: el sufijo de longitud q de la pila anterior.
El fondo nuevo es (b−q) mod P y la fuente comienza en (b+s−q) mod P.
El destino ocupa posiciones libres, sin sobrescribir la fuente.
Una pila vacía o capacidad lógica llena produce q=0.

### Corrección

El invariante conserva exactamente los últimos min(h,r) valores reales.
Apilar requiere solo los anteriores r−1 superiores y el nuevo valor,
por lo que descartar el fondo es seguro. Retirar requiere después
min(h−1,r−1), exactamente uno menos, y muestra la cima verdadera.
Duplicar con h≥r no cambia los últimos r; con h<r se conoce toda
la pila, y su duplicación termina con ella precedida por el sufijo descrito.
Todas las operaciones mantienen el invariante y producen respuestas correctas.

### Coste amortizado

Cada retirada reduce s en uno. Una inserción no llena lo aumenta en uno;
una llena no lo cambia. Una copia lo aumenta en q. Inicialmente s=0,
y después de la última retirada r=s=0. La suma de q es P menos las
inserciones que aumentan el tamaño, por tanto no supera P. Tiempo `O(n)`
y memoria `O(n)`, incluso con muchísimas copias consecutivas.

En el ejemplo propio, copiar [2,5] da [2,5,2,5] y sale 5. Apilar 7 y copiar produce las siguientes salidas 7,2,5. Tras la primera retirada capacidad lógica 3 frente a física 4: inserción llena mueve fondo y escribe al extremo lógico. El 9 final no afecta salida.

Duplicar conserva el orden, no invierte. Se antepone un sufijo bajo la
parte guardada. La capacidad lógica baja solo al retirar. Con r<P,
una inserción llena debe quitar el fondo y añadir al extremo lógico;
sobrescribir solamente la antigua celda inferior es incorrecto.
Tratar copias vacías y ausencia de salida, sin expandir pilas exponenciales
ni desplazar arreglos completos repetidamente.

## Soluciones optimizadas

Las cuatro variantes conservan el anillo de capacidad lógica decreciente. C++, Go y Java escriben los valores extraídos en búferes acotados sin reunir toda la respuesta. C++ lee bloques, Go analiza los bytes al llegar y Java mantiene la lectura con búfer. Python ya escribía bloques de 8192 valores. Ahora usa listas en lugar de arreglos compactos, descriptores de archivo y comparaciones para los índices más frecuentes.

En ambas versiones de Python, B = 8192 es la cantidad máxima de valores por bloque de salida. El último bloque puede ser más corto.

## Notas por lenguaje

Con L bytes de entrada todas las versiones tardan O(L+n) y almacenan O(n+P) elementos. Go y Rust básicos retienen además O(L) bytes de entrada. C++, Go y Java redujeron tiempo y memoria. Python fue más rápido, aunque las listas consumieron más memoria.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1915_simulation.cpp](1915_simulation.cpp) | G++ 13.2 x64 | simulation | O(L+n+P) time; O(n+P) space | AC | 0.187 s | 11640 KB | 11291421 |
| [1915_simulation.go](1915_simulation.go) | Go 1.14 x64 | simulation | O(L+n+P) time; O(L+n+P) space | AC | 0.093 s | 21804 KB | 11291424 |
| [1915_simulation.java](1915_simulation.java) | Java 1.8 | simulation | O(L+n+P) time; O(n+P) space | AC | 0.390 s | 12292 KB | 11309214 |
| [1915_simulation.py](1915_simulation.py) | PyPy 3.10 x64 | simulation | O(L+n+P) time; O(n+P+B) space | AC | 0.515 s | 16716 KB | 11291425 |
| [1915_simulation.rs](1915_simulation.rs) | Rust 1.75 x64 | simulation | O(L+n+P) time; O(L+n+P) space | AC | 0.046 s | 16904 KB | 11291432 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1915_simulation_optimized.cpp](1915_simulation_optimized.cpp) | G++ 13.2 x64 | simulation | O(L+n+P) time; O(n+P) space | AC | 0.062 s | 7492 KB | 11308596 |
| [1915_simulation_optimized.go](1915_simulation_optimized.go) | Go 1.14 x64 | simulation | O(L+n+P) time; O(n+P) space | AC | 0.078 s | 9548 KB | 11308605 |
| [1915_simulation_optimized.java](1915_simulation_optimized.java) | Java 1.8 | simulation | O(L+n+P) time; O(n+P) space | AC | 0.250 s | 8448 KB | 11308601 |
| [1915_simulation_optimized.py](1915_simulation_optimized.py) | PyPy 3.10 x64 | simulation | O(L+n+P) time; O(n+P+B) space | AC | 0.359 s | 37668 KB | 11309401 |

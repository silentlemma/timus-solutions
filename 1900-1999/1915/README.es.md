# 1915. Ruinas de los titanes: reconstrucción del pasado

[Timus 1915](https://acm.timus.ru/problem.aspx?space=1&num=1915) · difficulty 228 · simulation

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

Todas usan el mismo anillo decreciente y cota amortizada. Bases C++/Go/Java/Rust guardan P respuestas completas; alternativas emiten retiradas mediante búferes acotados. C++ conserva módulos de índices y usa E/S C fija de 4096 bytes. Go también conserva módulos, sustituyendo ReadAll completo por ReadByte de flujo. Java mantiene lector y módulos; cambio principal quitar array de respuestas. Rust sustituye String completo/Vec respuesta por entrada de 4096 bytes y salida con búfer, manteniendo módulos.

Python es distinto: base YA emite bloques de 8192 valores mediante generador y guarda operaciones/anillo en array('i') compacto. Alternativa conserva bloques pero usa listas normales, descriptores y retorno condicional en accesos frecuentes. El retorno condicional de ciclos de copia ya existía en otras bases; no es mejora nueva universal. Incremento medido de memoria Python y tiempo Rust se conserva como intercambio.

- `1915_simulation_optimized.cpp`: 0.062 s / 7492 KB; base `1915_simulation.cpp`: 0.187 s / 11640 KB; cambio respecto a la base: tiempo -66.8%, memoria -35.6%.
- `1915_simulation_optimized.go`: 0.078 s / 9548 KB; base `1915_simulation.go`: 0.093 s / 21804 KB; cambio respecto a la base: tiempo -16.1%, memoria -56.2%.
- `1915_simulation_optimized.java`: 0.250 s / 8448 KB; base `1915_simulation.java`: 0.390 s / 12292 KB; cambio respecto a la base: tiempo -35.9%, memoria -31.3%.
- `1915_simulation_optimized.py`: 0.359 s / 37668 KB; base `1915_simulation.py`: 0.515 s / 16716 KB; cambio respecto a la base: tiempo -30.3%, memoria +125.3%.
- `1915_simulation_optimized.rs`: 0.062 s / 7856 KB; base `1915_simulation.rs`: 0.046 s / 16904 KB; cambio respecto a la base: tiempo +34.8%, memoria -53.5%.

## Notas por lenguaje

Con L bytes, tiempo O(L+n+P)=O(L+n); suma de sufijos copiados hasta última retirada≤P. Todas guardan n operaciones y anillo≤P: trabajo O(n+P). Bases C++/Go/Java/Rust añaden P respuestas; Go/Rust base retienen entrada completa, total O(L+n+P). Otras leen flujo. Python base usa arrays compactos de 32 bits, alternativa listas con otro coste por objeto; ambas bloques de 8192 valores, no respuestas completas. Monedas≤10⁹ e índices≤2P≤2·10⁶ caben en 32 bits con signo. P=0 vuelve antes de módulo; retiradas válidas evitan subdesbordamiento. Copia escribe en huecos sin pisar fuente; búferes vaciados. Diez fuentes, comentarios y pares Accepted intactos. Python añade espacio temporal O(B) de readline, B longitud máxima de línea; B es constante para escritura canónica acotada.

[Criterios comunes](../../RATING_CRITERIA.md): top diez/top 15% para todas; 1–10 rivales exactos usan referencia y paso del juez. Excluir tiempos ajenos bajo 0.015 s; memoria propia estrictamente bajo 1024 KB excluye memoria. Aquí todas superan 1024 KB, ambas métricas cuentan. Sin primer lugar separado, exención del 30% ni rango automático para muestra vacía. Son comparaciones guardadas.

C++: 45 actuales: optimizada tiempo 4/46 / memoria 9/46 pasa top diez, base 5/46 / 25/46 falla memoria pero queda didáctica. Java: 35: base 10/36 / 3/36 pasa, optimizada 3/36 / 1/36 pasa. Go ÚNICO exacto Go 1.14 #9118309 .593s/31644KB, límites.68195s/36390.60KB, base.093s/21804KB y alternativa.078s/9548KB pasan ambas. PyPy TRES exactos PyPy 3.10, TERCERO #10993139 .796s/48372KB, límites.91540s/55627.80KB: .515s/16716KB y .359s/37668KB pasan ambas. Rust sin actual recurre explícitamente a dos antiguos Rust 1.25 / 1.58: ambos tiempo 1/3, memoria base 2/3 y alternativa 1/3 pasan top diez ordinario. Rango descriptivo de grupo exacto pequeño no sustituye referencia; Rust antiguo no es comparación exacta Rust 1.75. Base preferida didáctica sigue sencilla en cada familia; C++ rápido cubre con optimizada distinta.

Validación independiente recorre operaciones AL REVÉS y rastrea profundidades de consultas de salida, uniendo iguales; no usa anillo fuente. Casos pequeños también pila física completa; millones cubren copias, capacidad decreciente, vueltas y bloques de salida.

## Soluciones

La tabla sencilla incluye las fuentes didácticas preferidas y las alternativas Accepted conservadas. Las notas identifican la base preferida de cada familia.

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
| [1915_simulation_optimized.rs](1915_simulation_optimized.rs) | Rust 1.75 x64 | simulation | O(L+n+P) time; O(n+P) space | AC | 0.062 s | 7856 KB | 11308602 |

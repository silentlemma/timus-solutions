# 1998. Completar elevaciones ordenadas con interrupciones

[Timus 1998](https://acm.timus.ru/problem.aspx?space=1&num=1998) · dificultad 378 · two_pointers

Problema original de Denis Dublennykh, preparado por Egor Shchelkonogov.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Los objetos se elevan en un orden fijo. Cada segundo normal eleva el
primero que todavía no se mantiene. En un segundo de interrupción no se
eleva nada: se sueltan objetos en orden inverso hasta que el peso total
soltado sea estrictamente mayor que `k` o no quede ninguno. Encontrar el
primer segundo con los `n` objetos elevados a la vez. Las interrupciones
posteriores ya no importan.

Límites: `1≤n,m≤100000`, `1≤k≤10^9`, pesos `1≤w[i]≤10000`, tiempos
estrictamente crecientes entre 1 y `10^9`. Tiempo 0,5 segundos; memoria
64 MB.

## Entrada

Primero `n m k`; después `n` pesos en orden de elevación y `m` tiempos
de interrupción. Cada peso y tiempo ocupa una línea.

## Salida

Un entero: el segundo de finalización.

## Evaluación

Las salidas se comparan token a token.

## Ejemplos

```
5 1 4
1
2
3
4
5
4
```

```
8
```

En los segundos 1–3 se mantienen pesos 1, 2, 3. En el segundo 4 no hay
elevación. Soltar solo 3 no supera 4, por lo que también cae 2, sumando
5. Queda el peso 1; los segundos 5–8 elevan los cuatro objetos
restantes. La respuesta es 8.

## Solución

Los objetos mantenidos siempre forman un prefijo: una elevación lo
amplía en uno y una interrupción elimina un sufijo. Su longitud `h`
describe completamente el estado.

### Precalcular cada retroceso

Sea `P[h]` la suma de los primeros `h` pesos, con `P[0]=0`. Definimos
`retreat[h]` como la longitud que queda tras una interrupción desde `h`.

Si `P[h]≤k`, caen todos y queda cero. En otro caso buscamos el mayor
`q<h` con `P[h]−P[q]>k`: corresponde al menor número soltado que ya
supera el límite. Para `q>0`, conservar el siguiente prefijo daría un
peso soltado como máximo `k`. Equivale al predecesor de la primera suma
prefija al menos `P[h]−k`, limitado inferiormente a cero.

Los pesos positivos hacen `P` estrictamente creciente; la posición
buscada nunca retrocede al aumentar `h`. Mantenemos un puntero `q`,
inicialmente cero. Para `h=1..n`, lo avanzamos mientras `q+1<h` y
`P[h]−P[q+1]>k`, y guardamos `retreat[h]=q`. El puntero anterior sigue
siendo admisible al aumentar el umbral y la condición final descarta
cualquier posición mayor. Mientras el peso total no supera `k`,
permanece en cero. También `retreat[0]=0`.

El puntero avanza como máximo `n` veces en total: preprocesamiento
lineal. La comparación estricta es decisiva; un peso soltado exactamente
`k` exige soltar otro objeto si queda alguno.

### Saltar entre eventos

Guardamos el último tiempo de interrupción `time` y la longitud `h`,
ambos inicialmente cero. Antes del siguiente evento `t` hay exactamente
`t−time−1` segundos normales. Si bastan para los `n−h` objetos
pendientes, devolvemos `time+n−h`, estrictamente anterior a `t`.

En otro caso incrementamos `h` por esos segundos, aplicamos `retreat[h]`
y fijamos `time=t`. En el propio segundo `t` no hay elevación. Después
del último evento la respuesta es `time+n−h`.

Por inducción, cada salto reproduce todas las elevaciones normales y la
tabla reproduce exactamente las caídas. La comprobación devuelve el
primer instante posible. Si la finalización prevista coincide con una
interrupción, queda bloqueada: hay que procesar el evento. Los prefijos
vacíos y eventos consecutivos siguen las mismas fórmulas.

### Complejidad y cotas

Tiempo `O(n+m)` y memoria `O(n+m)` con la entrada almacenada en todos
los lenguajes; tablas auxiliares `O(n)`. Las sumas no superan `10^9`; la
respuesta está acotada por `max(t)+n≤1000100000`. Los C++, Go, Java y Rust sencillos usan sumas y tiempos de 64 bits. C++ optimizado usa int para la suma del sufijo y los tiempos, y uint16_t para pesos; Java optimizado usa prefijos int, con tiempos y límite long. Es seguro porque 1000100000 es menor que el máximo de 32 bits con signo. Go y Rust optimizados mantienen sumas y tiempos de 64 bits, y Python usa enteros exactos. El intervalo se convierte a índice
solo tras verificar que es menor que el número de objetos pendientes.

Superar el umbral, no solo alcanzarlo. El segundo interrumpido no eleva
nada. Terminar inmediatamente al mantener todos e ignorar eventos
futuros. Evitar simular segundos o cada caída: eventos distantes y
reinicios profundos pueden representar casi mil millones de acciones. El
retroceso depende solo de la longitud del prefijo.

## Soluciones optimizadas

`1998_two_pointers_optimized.java`. Conserva la tabla monótona de retroceso por dos punteros y la comparación estricta con limit. Construye prefijos al leer y consume las interrupciones una a una; si termina antes, sigue ignorando eventos posteriores. Hay como máximo 100000 pesos de hasta 10000, por lo que cada prefijo y diferencia no supera 10^9: bastan arreglos int para prefijos e índices. Los tiempos y limit siguen siendo long y ordinary=event-time-1 no cambia. Un analizador de bytes de 4 KB reemplaza al lector genérico; tiempo O(N+M), espacio O(N). Se conservan las versiones simples.

Frente a `1998_two_pointers.java`: tiempo 0.125 s → 0.093 s; memoria 3104 KB → 1152 KB.

La versión optimizada de C++ conserva el algoritmo de dos punteros. Al leer los pesos, mantiene el total del sufijo actual y retira su primer objeto mientras el resto aún supere estrictamente el límite. Cada peso ocupa 16 bits. Las interrupciones se procesan a medida que se leen y la lectura se detiene en cuanto se puede terminar. El tiempo es O(n+m) y el espacio adicional es O(n). El envío aceptado usó 672 KB en lugar de 2740 KB, con el mismo tiempo de 0,015 s.

La base Python conservada #11292425 (0.156 s, 27000 KB) cubre su conjunto rápido sin copia. Sus cuatro rivales del CPython 3.12 exacto seleccionan el tercer resultado #11168559 (0.453 s, 25680 KB), con límites de 0.52095 s y 29532.00 KB. Go usa el optimizado #11328615 (0.046 s, 8976 KB): frente al único rival del Go 1.14 exacto #10858961, los límites son 0.062 s y 10253.40 KB. Rust usa el optimizado #11328961 (0.031 s, 2644 KB): el único rival del Rust 1.75 exacto #10853134 da límites de 0.078 s y 3174.00 KB. Se comparan ambas métricas en estos tres casos. Go sencillo #11292424 (0.125 s) no cumple el tiempo; Rust sencillo #11292427 (6272 KB) no cumple la memoria, y ambos se conservan como versiones didácticas correctas. C++ y Java usan sus fuentes optimizados distintos de arriba; se conservan todas las versiones sencillas significativas.

### Nuevas versiones aceptadas

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

`1998_two_pointers_optimized.go`. Se conservan el algoritmo y sus casos límite. Se sustituye fmt por conversión de números y palabras y un búfer de salida reutilizable. La entrada completa se guarda en bytes: se intercambia ese espacio por un menor coste de la E/S general.

Accepted #11328615 (Go 1.14 x64): **0.046 s / 8976 KB**. Comparación archivada: `1998_two_pointers.go` (Go 1.14 x64) — 0.125 s / 6872 KB (#11292424).

### Nuevas versiones aceptadas

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

`1998_two_pointers_implementation_optimized.rs`. Los índices del historial de retirada usan 32 bits según la cota de operaciones, en lugar del tamaño de máquina. La simulación no cambia. Se leen tokens con un búfer nativo acotado; los cortos se guardan dentro del objeto y solo los largos reservan espacio extra. La conversión decimal conserva las cotas con signo sin guardar toda la entrada de comandos. La entrada de C llama directamente al solucionador y vacía la salida de Rust antes de volver; se conserva la implementación de entrada habitual.

Accepted #11328961 (Rust 1.75 x64): **0.031 s / 2644 KB**. Comparación archivada: `1998_two_pointers.rs` (Rust 1.75 x64) — 0.031 s / 6272 KB (#11292427).

## Notas por lenguaje

Los anchos de enteros siguen las cotas anteriores, sin una regla uniforme para todos los puertos. C++ optimizado reemplaza el arreglo de prefijos por una suma de sufijo y guarda pesos de 16 bits. Java optimizado mantiene prefijos e índices de retorno de 32 bits y lee eventos al llegar. Rust optimizado guarda índices de retorno u32, pero conserva arreglos de pesos/eventos y sumas i64; su lector acotado no elimina esos arreglos. Rust ordinario también conserva toda la entrada String. Python lee y divide toda la entrada; Go optimizado retiene el búfer completo de bytes junto a sus arreglos de pesos, eventos, prefijos y retornos. Go sencillo lee tokens mediante fmt, pero también guarda los arreglos. Todos usan la misma condición estricta de liberación y saltos entre interrupciones.

Las discusiones anteriores citaron instantáneas del 18 y 20 de noviembre de 2026; sus mediciones siguen siendo observaciones históricas. El Accepted exacto Java #11326586 es 0.093 s / 1152 KB, con puestos Java 1.8 guardados el 20 de noviembre de 2026 de tiempo 1/40 y memoria 2/40; también cumplen la clasificación ordinaria compartida.

La admisión actual sigue los [criterios compartidos](../../RATING_CRITERIA.md) para las cinco familias. La memoria propia menor de 1024 KB se exime; en otro caso se exigen ambas métricas. Con 1–10 rivales del compilador exacto se usa la referencia prescrita y el límite temporal que contempla ticks, en vez del puesto. No hay exigencia separada de primer puesto ni regla de mejora del 30%. Las versiones sencillas separadas necesitan corrección; una base que cubre el conjunto rápido también debe cumplir los criterios de clasificación aplicables.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1998_two_pointers.cpp](1998_two_pointers.cpp) | G++ 13.2 x64 | two_pointers | O(n+m) | AC | 0.015 s | 2740 KB | 11292423 |
| [1998_two_pointers.go](1998_two_pointers.go) | Go 1.14 x64 | two_pointers | O(n+m) | AC | 0.125 s | 6872 KB | 11292424 |
| [1998_two_pointers.java](1998_two_pointers.java) | Java 1.8 | two_pointers | O(n+m) | AC | 0.125 s | 3104 KB | 11325563 |
| [1998_two_pointers.py](1998_two_pointers.py) | Python 3.12 x64 | two_pointers | O(n+m) | AC | 0.156 s | 27000 KB | 11292425 |
| [1998_two_pointers.rs](1998_two_pointers.rs) | Rust 1.75 x64 | two_pointers | O(n+m) | AC | 0.031 s | 6272 KB | 11292427 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1998_two_pointers_optimized.cpp](1998_two_pointers_optimized.cpp) | G++ 13.2 x64 | two_pointers | O(n+m) | AC | 0.015 s | 672 KB | 11310347 |
| [1998_two_pointers_optimized.java](1998_two_pointers_optimized.java) | Java 1.8 | two_pointers | O(N+M) | AC | 0.093 s | 1152 KB | 11326586 |
| [1998_two_pointers_optimized.go](1998_two_pointers_optimized.go) | Go 1.14 x64 | two_pointers | O(n+m) | AC | 0.046 s | 8976 KB | 11328615 |
| [1998_two_pointers_implementation_optimized.rs](1998_two_pointers_implementation_optimized.rs) | Rust 1.75 x64 | two_pointers, implementation | O(n+m) | AC | 0.031 s | 2644 KB | 11328961 |

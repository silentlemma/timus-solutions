# 1869. Crucero de Año Nuevo

[Timus 1869](https://acm.timus.ru/problem.aspx?space=1&num=1869) · dificultad 239 · prefix_sums, simulation

Problema original de Denis Dublennykh, del Campeonato Abierto de la Universidad Federal de los Urales, 2011.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Verificación actual del código fuente.** Las tablas actuales vinculan los archivos revisados con envíos Accepted cuyo código está verificado. Las notas anteriores sobre envíos pendientes o filas históricas describen el estado previo al reenvío; sus afirmaciones de espera de Accepted quedan sustituidas por esta verificación. El tiempo y la memoria de cada fila actual proceden de su único envío indicado. Las versiones sencillas separadas se conservan por claridad y no son objetivos de optimización.

## Tarea

Un tren va de Vladivostok (estación 1) a Moscú (estación n) parando en
las estaciones 1, …, n, y luego vuelve por el mismo camino. aᵢⱼ
personas compraron billete de la estación i a la j: viajan en el tren
de ida si i < j y en el de vuelta si i > j. Cada vagón tiene 36
asientos. ¿Cuántos vagones necesita el tren para que todos tengan
asiento?

Límite de tiempo: 1.0 segundo. Límite de memoria: 64 MB.

## Entrada

Entero n (2≤n≤100), luego n filas de n enteros a_ij (0≤a_ij≤1000, a_ii=0). La fila i da viajeros de i a cada destino; ida y vuelta son viajes distintos.

## Salida

El menor número de vagones.

## Evaluación

Se compara exactamente un token entero ceil(peak/36). Puede variar espacio alrededor; notación decimal, otro entero, tokens adicionales o vacío fallan. Las pruebas locales y vínculos Accepted son distintos; cambiar incluso comentarios exige Accepted exacto de bytes finales.

## Ejemplos

### Ejemplo 1

Entrada:

```
4
0 36 0 37
18 0 35 0
0 1 0 36
0 72 1 0
```

Salida:

```
3
```

## Solución

Corte entre k y k+1: ida i → j cruza cuando i≤k<j, vuelta cuando j≤k<i. Para CADA dirección se suma en extremo MENOR y resta en MAYOR, recorriendo índices crecientes. El prefijo da la carga de ese tramo. En vuelta no son subidas/bajadas físicas: se sube en la estación mayor, pero el intervalo de un barrido ascendente empieza abajo. Se toma el mayor pico por dirección, sin sumarlos. Pico P necesita (P+35)//36 vagones; P=0 produce 0.

Las cinco simulaciones añaden cada entrada a todo tramo cubierto: tiempo peor O(n³+I), I bytes de entrada. Memoria distinta: C++ usa dos arreglos fijos 100int,800 bytes explícitos en compilador registrado más estado constante, O(1) bajo esa capacidad. Go/Java usan O(n) cargas y leen en flujo. Python lee una fila, O(n+B) con longitud máxima B. Rust conserva String COMPLETO y cargas: máximo O(n+I), no solo O(n) de trabajo.

Las diferencias ordinarias tardan O(n²+I), cargas O(n). C++/Go/Java en flujo usan O(n) total; Python guarda n² enteros más corte de fila, O(n²+I); Rust texto completo y cargas, O(n+I). Las cotas permiten palabras fijas. Fila canónica hasta 5n+1 bytes, pero leer entero y por filas sigue siendo distinto.

Ejemplo propio: ida 73,72,73 y vuelta 18,73,73; pico 73 requiere 3vagones, sin sumar viajes. Cada corte por dirección tiene hasta k(n-k) entradas: P≤1000floor(n²/4)≤2500000, diferencia absoluta≤100000. Bastan 32 bits con signo;64 bits también seguros y sumar 35 no desborda. Se conservan docentes y comentarios sustanciales.

## Soluciones optimizadas

Go/Rust compactos leen matriz en dos arreglos de diferencias con signo 64 bits sin conservar matriz/texto. Go usa búferes4096 bytes/escrituras completas; Rust C getchar/putchar, retorno normal y comentarios de seguridad. O(n²+I) tiempo/O(n) espacio, misma convención de extremo inferior. Cinco fuentes de prefijos ordinarios solo corrigen DOS líneas de comentario, tokens ejecutables iguales; parejas de tabla son Accepted históricos y faltan Accepted de bytes finales. Candidatos compactos y simulaciones no cambian.

Python empaquetado lee fila con Struct para n campos uint32 little-endian y trata n campos uint32 como entero base b=2^32. Para estación i de índice cero, R y L contienen entradas estrictamente derechas e izquierdas. floor(bR/(b-1)), desplazado i campos a posiciones mayores, aporta sufijos derechos a ida. Identidad b^(t+1)/(b-1)=1+b+...+b^t+1/(b-1); la fracción descartada es suma de dígitos/(b-1), menor que1 porque suma≤1000n≤100000<b-1. No aparece unidad extra en campo inferior.

Vuelta usa ((b^i-1)L)//(b-1) truncado a i campos bajos: coincide allí con L(1+b+...+b^(i-1)). Campo k<i suma destinos≤k, carga de vuelta del mismo corte ascendente. Coeficiente de fila≤100000 y acumulado≤1000n²≤10000000<b, sin acarreo; último campo sin uso vale cero. Se implementa la repunidad con desplazamientos/resta y división por b-1 fijo de 32 bits, no multiplicación general de grandes enteros. Números/intermedios hasta unos 2ncampos ocupan O(n) palabras; desplazamiento, suma, empaquetado y división por divisor de longitud constante cuestan O(n) por fila. Tiempo O(n²+I) en ese modelo, memoria O(n+B), sin tratar enteros grandes como O(1); el número entero completo no necesita caber en 64 bits.

Pares históricos: Go prefijo 0.031 s/1244 KB → compacto 0.015 s/816 KB; Rust simulación 0.046 s/320 KB → compacto 0.015 s/64 KB; Python simulación 0.093 s/396 KB → empaquetado 0.062 s/468 KB, con mayor memoria. Rust prefijo ordinario ya tiene O(n²) y 0.015 s/336 KB; compacto reduce sobrecostes, no complejidad frente a ese archivo. Las medidas siguen ligadas a sus bytes Accepted originales.

## Notas por lenguaje

Rigen [criterios comunes](../../RATING_CRITERIA.md): diez primeros O 15% superior, solo tiempo bajo 1024 KB. Con 1–10 rivales exactos elegibles se usa primera/segunda/tercera referencia prescrita,15% y mínimo un tick mostrado. Se excluyen tiempos ajenos menores de 0.015 s antes de seleccionar, declarando recurso histórico. Sin primer puesto separado ni admisión por mejora 30%.

C++ tiene 45 rivales actuales: simulación/prefijo ordinario tiempo 1/46 a 108/180 KB pasan, el comentario del segundo necesita Accepted nuevo. Java tiene 42, ambos 5/43 a 388/444 KB pasan tiempo. CPython tiene ocho exactos: tercero 11122076 de 0.078 s/1144 KB da 0.093 s y 1315.60 KB cuando cuenta memoria. Simulación0.093 s/396 KB y empaquetado 0.062 s/468 KB pasan solo tiempo; prefijo ordinario0.078 s/1324 KB falla memoria y no es representante rápido obligatorio.

Rust carece de rivales actuales pero tiene DOS antiguos Rust1.25 y 1.45 x64. Puestos ordinarios de recurso3/3 simulación y 1/3 ambos prefijos pasan diez primeros, todos 320/336/64 KB bajo 1024. El compacto Rust tiene pase numérico conocido, no ausencia de datos ni excepción 30%; su Accepted no cambia.

Go no tiene resultado ajeno elegible en NINGÚN compilador. Ranking numérico desconocido, no fracaso ni primer puesto. Asterisco antiguo compacto se conserva como histórico; revisión individual del algoritmo frente a simulación C++ Accepted intacta da cobertura cualitativa ligada a hashes actuales de fuente/enunciado. No es dispensa porcentual. Alternativas de prefijo ordinario con comentarios nuevos esperan Accepted propio sin transferir métricas. Se conservan sencillos y no se inventan puestos desconocidos.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1869_simulation.cpp](1869_simulation.cpp) | G++ 13.2 x64 | simulation | O(n³+I) time; O(1) space | AC | 0.015 s | 108 KB | 11308691 |
| [1869_simulation.go](1869_simulation.go) | Go 1.14 x64 | simulation | O(n³+I) time; O(n) space | AC | 0.015 s | 1228 KB | 11308696 |
| [1869_simulation.java](1869_simulation.java) | Java 1.8 | simulation | O(n³+I) time; O(n) space | AC | 0.093 s | 388 KB | 11308693 |
| [1869_simulation.py](1869_simulation.py) | Python 3.12 x64 | simulation | O(n³+I) time; O(n+B) space | AC | 0.093 s | 396 KB | 11308701 |
| [1869_simulation.rs](1869_simulation.rs) | Rust 1.75 x64 | simulation | O(n³+I) time; O(n+I) space | AC | 0.046 s | 320 KB | 11308699 |

### Otros enfoques Accepted

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1869_prefix_sums.cpp](1869_prefix_sums.cpp) | G++ 13.2 x64 | prefix_sums | O(n²+I) time; O(n) space | AC | 0.015 s | 184 KB | 11333862 |
| [1869_prefix_sums.go](1869_prefix_sums.go) | Go 1.14 x64 | prefix_sums | O(n²+I) time; O(n) space | AC | 0.015 s | 1232 KB | 11333037 |
| [1869_prefix_sums.java](1869_prefix_sums.java) | Java 1.8 | prefix_sums | O(n²+I) time; O(n) space | AC | 0.093 s | 456 KB | 11333865 |
| [1869_prefix_sums.py](1869_prefix_sums.py) | Python 3.12 x64 | prefix_sums | O(n²+I) time; O(n²+I) space | AC | 0.093 s | 1460 KB | 11333861 |
| [1869_prefix_sums.rs](1869_prefix_sums.rs) | Rust 1.75 x64 | prefix_sums | O(n²+I) time; O(n+I) space | AC | 0.046 s | 340 KB | 11333950 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1869_prefix_sums_optimized.py](1869_prefix_sums_optimized.py) | Python 3.12 x64 | prefix_sums | O(n²+I) time; O(n+B) space | AC | 0.062 s | 468 KB | 11310099 |
| [1869_prefix_sums_optimized.go](1869_prefix_sums_optimized.go) \* | Go 1.14 x64 | prefix_sums | O(n²+I) time; O(n) space | AC | 0.015 s | 816 KB | 11328315 |
| [1869_prefix_sums_optimized.rs](1869_prefix_sums_optimized.rs) | Rust 1.75 x64 | prefix_sums | O(n²+I) time; O(n) space | AC | 0.015 s | 64 KB | 11325130 |

\* Go no tiene rivales elegibles: puesto numérico desconocido. El marcador histórico permanece; el compacto Accepted intacto tiene revisión cualitativa separada ligada al código.

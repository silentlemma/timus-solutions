# 1190. ¿Puede ser honesta una etiqueta de chocolate con algunos porcentajes?

[Timus 1190](https://acm.timus.ru/problem.aspx?space=1&num=1190) · dificultad 338 · greedy

Problema original de Leonid Volkov, del Quinto Campeonato por Equipos de Programación para Escolares, 2 de marzo de 2002.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Una etiqueta enumera `N ≤ 5000` ingredientes en orden no creciente de su
proporción; algunas proporciones están impresas, en centésimas de punto
porcentual. Cada proporción real es un entero de 1 a 10000 centésimas, y
todas suman exactamente 100%. Hay que decidir si existen proporciones
reales que respeten el orden y todos los valores impresos.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

`N` y luego, para cada ingrediente, su nombre, `0`, o `1` y su proporción.

`1 ≤ N ≤ 5000`. Los nombres son distintos, tienen de 1 a 16 caracteres y
solo contienen letras inglesas, guiones o guiones bajos. Las proporciones
impresas son enteros de 1 a 10000 y se garantiza que aparecen en orden no
creciente, incluso entre ingredientes con proporciones desconocidas.

## Salida

`YES` o `NO`.

## Evaluación

Las pruebas del repositorio comparan exactamente los tokens de salida; los espacios entre tokens no son significativos.

## Ejemplos

### Ejemplo 1

Entrada:

```
3
Alpha 1 6000
Beta_mix 0
Gamma 1 1000
```

Salida:

```
YES
```

## Actualización de envíos aceptados

Archivos actualizados: [1190_greedy_parsing_optimized.go](1190_greedy_parsing_optimized.go). Las tablas de soluciones muestran los nuevos Accepted correspondientes exactamente al código fuente de estos archivos. Las mediciones y posiciones comparativas anteriores pertenecen a versiones previas y se conservan como datos históricos. La auditoría en caché confirma implementaciones que cumplen los criterios en todos los lenguajes disponibles. Se conservan las versiones didácticas por su claridad; si un mismo archivo cubre también la versión rápida, debe cumplir el criterio de rendimiento.

## Solución

La entrada garantiza que las proporciones impresas ya están en orden no
creciente; las dos pasadas siguientes dependen de esta condición.

Como las proporciones nunca crecen al bajar por la lista, un ingrediente
sin valor impreso vale al menos el siguiente valor impreso por debajo (o
1 si no lo hay) y como mucho el último valor impreso por encima (o
10000). Los valores impresos son fijos. Tomar cada proporción en su
mínimo da una lista no creciente válida con la menor suma, y en su máximo
la de mayor suma.

Toda suma intermedia también se alcanza: partiendo de la lista mínima, se
sube la primera proporción de uno en uno hasta su máximo, luego la
segunda, y así sucesivamente; la lista sigue siendo no creciente todo el
tiempo y la suma crece de uno en uno. Así que la respuesta es `YES`
exactamente cuando la suma mínima es como mucho 10000 y la máxima al
menos 10000. `O(N)`.

Toda base guarda N cuotas conocidas/desconocidas: O(N) memoria
auxiliar, no constante. Python suma arreglos low/high de N y
tokens; Rust guarda texto completo. Con I bytes, espacio O(N+I).
Bases C++/Go/Java descartan nombres tras leer, salvo el actual
acotado junto a N cuotas. C++/Go/Java por flujo usan O(1) estado
y búferes acotados: Java 1024 bytes, Go analizador 32768 bytes.
Aritmética peor O(N), con análisis O(I+N), nombres hasta 16
caracteres. NO temprano reduce lectura real, no la cota peor.

Detalles a tener en cuenta:

- una proporción desconocida vale al menos 1, lo que puede llevar la suma
  mínima por encima del 100% (prueba `06`);
- las proporciones impresas crecientes incumplen las restricciones de
  entrada y no son un contraejemplo al método de dos pasadas;
- sin valores impresos por encima, una proporción desconocida puede llegar
  al 100%, no solo hasta el primer valor impreso;
- una etiqueta sin ningún valor impreso siempre es honesta, pues
  `N ≤ 5000` proporciones de al menos 1 caben en 10000.

Las respuestas se compararon con un oráculo exacto de programación dinámica
en 2000 etiquetas aleatorias y las seis pruebas guardadas; también se
comprobaron los casos generados.

## Soluciones optimizadas

`1190_greedy_optimized.java`. Java conserva la prueba de suma mínima y máxima, pero cierra cada bloque desconocido al leer la siguiente proporción impresa. Esta da el límite inferior; la proporción impresa anterior da el superior, inicialmente 10000. El bloque final tiene mínimo uno. Toda suma entera entre los límites se alcanza con una asignación no creciente, por lo que low<=10000<=high es exacto. Omite nombres sin crear cadenas y conserva solo la posición/proporción impresa anterior y dos sumas long, sin arreglo de N proporciones. Tiempo O(N) con nombres acotados, espacio auxiliar O(1) con búfer fijo de 1024 bytes.

Java 1.8 Accepted exacto #11327329: 0.109 s / 476 KB; cohorte guardada
tiempo 5/28, memoria 1/28. Bajo 1024 KB solo tiempo: top-10 ya admite
esta fuente. No existe objetivo separado de primer puesto ni
asterisco de fallo. Optimizado anterior #11324799, 0.14 s / 1308 KB,
se conserva como par histórico distinto, no sustituto del Accepted elegido.
La base Java sigue intacta.

- `1190_greedy_optimized.java`: 0.109 s / 476 KB; base didáctica conservada `1190_greedy.java`: 0.171 s / 6296 KB.

C++ y Go procesan cada tramo de proporciones desconocidas al leer la siguiente proporción publicada. Esta da su límite inferior y la anterior da el superior. El tramo final tiene límite inferior uno. Solo se conservan su longitud, la proporción anterior y dos límites de la suma total, con espacio auxiliar constante.

Rigen los [criterios compartidos](../../RATING_CRITERIA.md) y
caché ligada a fuentes. Python base 1372 KB cumple ambas; Rust
base 448 KB cumple tiempo frente al único rival exacto. Java base
0.171 s / 6296 KB falla; versión distinta por flujo 0.109 s / 476 KB
cubre familia. C++ base falla tiempo, versión por flujo cumple.
Go base cumple ambas y ambos optimizados bajo 1024 KB cumplen
solo tiempo frente a un rival. Bases significativas sin estrellas,
aptas sin copias. No hay primer puesto ni 30% de ganancia aparte.


`1190_greedy_parsing_optimized.go`. Se especializa la conversión para tokens no negativos y se procesa la entrada en bloques de 32 KiB. Se conservan los totales inferior y superior de los tramos desconocidos; se responde NO cuando el mínimo acumulado supera 10000. Se completa la salida antes de terminar.

Este código exacto tiene su propio Accepted y cumple los [criterios compartidos](../../RATING_CRITERIA.md). El tiempo y la memoria siguientes proceden de una misma ejecución; las mediciones repetidas pueden variar. Se conservan las versiones sencillas y optimizadas distintas existentes.

Accepted exacto actual #11330225 (Go 1.14 x64):
**0.031 s / 308 KB**, coincide con tabla y hash guardado. El anterior
#11329530, 0.015 s / 392 KB, es una ejecución histórica, sin vínculo
exacto establecido aquí. La tabla usa el par verificado #11330225;
se conservan métricas anteriores como historia.

## Notas por lenguaje

Estas notas describen las implementaciones sencillas.

- Todos los lenguajes hacen dos pasadas, una desde cada extremo, guardando
  el valor impreso más cercano.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1190_greedy.cpp](1190_greedy.cpp) | G++ 13.2 x64 | greedy | O(N) | AC | 0.031 s | 432 KB | 11283432 |
| [1190_greedy.go](1190_greedy.go) | Go 1.14 x64 | greedy | O(N) | AC | 0.031 s | 1336 KB | 11283435 |
| [1190_greedy.java](1190_greedy.java) | Java 1.8 | greedy | O(N) | AC | 0.171 s | 6296 KB | 11283438 |
| [1190_greedy.py](1190_greedy.py) | Python 3.12 x64 | greedy | O(N) | AC | 0.062 s | 1372 KB | 11283437 |
| [1190_greedy.rs](1190_greedy.rs) | Rust 1.75 x64 | greedy | O(N) | AC | 0.015 s | 448 KB | 11283442 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1190_greedy_optimized.cpp](1190_greedy_optimized.cpp) | G++ 13.2 x64 | greedy | O(N) | AC | 0.015 s | 108 KB | 11310618 |
| [1190_greedy_optimized.go](1190_greedy_optimized.go) | Go 1.14 x64 | greedy | O(N) | AC | 0.031 s | 908 KB | 11310591 |
| [1190_greedy_optimized.java](1190_greedy_optimized.java) | Java 1.8 | greedy | O(N) time; O(1) auxiliary space | AC | 0.109 s | 476 KB | 11327329 |
| [1190_greedy_parsing_optimized.go](1190_greedy_parsing_optimized.go) | Go 1.14 x64 | greedy, parsing | O(n) time; O(1) state + bounded I/O | AC | 0.031 s | 308 KB | 11330225 |

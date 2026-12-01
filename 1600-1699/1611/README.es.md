# 1611. Decimación

[Timus 1611](https://acm.timus.ru/problem.aspx?space=1&num=1611) · dificultad 698 · dp

Problema original de Alexander Ipatov (idea de Stanislav Vasiliev), del XII Campeonato de los Urales de Programación Competitiva, 29 de marzo de 2008.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

n ≤ 10000 revisores forman una fila, cada uno bueno (`1`) o malo (`0`);
se multa a toda persona cuyo puesto es múltiplo de 10. Antes de las
multas se pueden meter en la fila, donde se quiera, hasta k ≤ 50 amigos
de los revisores. Hay que minimizar el número de amigos multados más el
de revisores buenos multados, e imprimirlo con los puestos de los amigos
en la nueva fila. Vale cualquier fila óptima.

Límite de tiempo: 0,5 segundos. Límite de memoria: 64 MB.

## Entrada

La primera línea contiene los enteros n y k, 1 ≤ n ≤ 10000 y 0 ≤ k ≤ 50. La segunda tiene exactamente n símbolos 0/1: el símbolo i describe al revisor original i y 1 significa bueno. Las posiciones originales y finales empiezan en 1. Insertar amigos conserva el orden relativo de todos los revisores originales.

## Salida

Imprime en la primera línea el mínimo total de amigos multados más revisores buenos multados. En la segunda imprime m, 0 ≤ m ≤ k, y m posiciones enteras distintas de 1..n+m que ocupan amigos en la fila final. Son posiciones finales, no IDs de revisores originales. Los puestos restantes contienen los revisores originales en orden; una multa en un múltiplo de 10 solo cuenta para un amigo o un revisor bueno. Vale cualquier colocación mínima y no hace falta usar los k amigos.

## Comprobación

El verificador separa por blancos, analiza el total, m y las posiciones de amigos, y compara el total con el primer entero de referencia. Exige 0 ≤ m ≤ k y exactamente m posiciones distintas en 1..n+m. Reconstruye la fila completa con los revisores originales en orden en los otros puestos y recalcula las multas pertinentes en cada décimo puesto; deben sumar el óptimo impreso. El orden de la lista y los blancos no importan; no se compara la colocación de referencia. Se rechazan tokens extra o ausentes, puestos repetidos o fuera de rango, demasiados amigos, un óptimo incorrecto o una colocación con otra suma de multas. El primer entero esperado aporta la optimalidad; el verificador no vuelve a optimizar.

## Ejemplos

### Ejemplo 1

Entrada:

```
11 2
11111111011
```

Salida:

```
0
1 1
```

### Ejemplo 2

Entrada:

```
9 1
111111111
```

Salida:

```
0
0
```

## Solución

Se construye la nueva fila desde delante. Tras i revisores y j amigos,
la siguiente persona está en el puesto i + j + 1, sea quien sea. Así que
cost[i][j], el menor número de multas hasta ahí, tiene dos movimientos:
entra un amigo, multado si ese puesto es múltiplo de 10, o entra el
revisor i + 1, que suma una multa solo si es bueno y está en un puesto
así. Los amigos tras el último revisor no reducen multas anteriores, así
que siempre existe un óptimo sin ellos. La respuesta es el menor cost[n][j] con j ≤ k, y
recorrer la tabla hacia atrás da los puestos de los amigos: `O(n·(k + 1))`.

Las pruebas usan un verificador que reconstruye la fila a partir de los
puestos impresos y cuenta sus multas. Los números se contrastaron con
probar todos los conjuntos de puestos para los amigos en filas cortas.

Detalles a tener en cuenta:

- un amigo desplaza un puesto a todos los revisores que tiene detrás,
  así que un amigo delante puede salvar de golpe a todos los revisores
  buenos (prueba 05), y un segundo amigo puede solo añadir una multa;
- los propios amigos se multan en los puestos décimos, y la fila más
  larga puede alcanzar un nuevo puesto décimo (prueba 08);
- la respuesta no es única: en el primer ejemplo, un amigo en el puesto final 1 o 2 desplaza al revisor malo al puesto 10 y da cero multas contadas.

## Soluciones optimizadas

La programación dinámica solo se actualiza en los puestos múltiplos de diez, donde puede haber multa. Una cola monótona elige el estado anterior de menor coste entre los números de amigos factibles y se guarda un byte por estado para reconstruir la fila.

El envío 11317970 en Python tardó 0.093 s y usó 848 KB. La versión sencilla tardó 0.375 s y usó 13328 KB.

El envío 11317975 en Go tardó 0.015 s y usó 1248 KB. La versión sencilla tardó 0.031 s y usó 6184 KB.

El envío 11317985 en Java tardó 0.093 s y usó 660 KB. La versión sencilla tardó 0.125 s y usó 2792 KB.

**Envíos de las versiones sencillas en Timus**

G++ 13.2 x64 №11321890 · Go 1.14 x64 №11322096 · Rust 1.75 x64 №11321891 · Java 1.8 №11322098 · Python 3.12 x64 №11322099.

La versión compacta guarda una fila de costes y un bit por estado para reconstruir la colocación. Rust 1.75 x64, envío 11322342. Tiempo 0,046 → 0,046 s, memoria 4520 → 224 KB.

La versión compacta guarda una fila de costes y un bit por estado para reconstruir la colocación. G++ 13.2 x64, envío 11322343. Tiempo 0,015 → 0,015 s, memoria 2412 → 204 KB.

## Notas de lenguaje

Los cinco archivos didácticos guardan la tabla completa (n+1)×(k+1): O(n(k+1)) celdas numéricas y O(n+k) entrada/reconstrucción. Su tiempo O(n(k+1)) incluye k=0. Java/Python añaden objetos y filas; Rust didáctico usa usize, a diferencia de los costes optimizados u16. Se conservan por claridad. Según la caché, C++, Go, Python y Rust didácticos ya cumplen; las variantes optimizadas cumplen en las cinco familias y aportan cobertura Java. Rige la política común: con memoria estrictamente menor que 1024 KB solo cuenta el tiempo. Fuentes y pares Accepted/compilador/tiempo/memoria no cambian.

Para DP por bloques en Go/Java/Python, sea B=⌊(n+k)/10⌋. Dos filas y la ventana monótona usan O(k+1) espacio numérico; B(k+1) bytes de predecesores más contenedores y O(n+k) entrada/salida dan O(n+k+B(k+1)) espacio. El tiempo, incluida entrada y reconstrucción, es O(n+k+B(k+1)), dentro de la cota amplia O((n+k)(k+1)) de la tabla. Si el bloque termina en amigo, el número anterior de amigos está en[j−10,j−1] y añade una multa; si termina en revisor, está en[j−9,j] y añade su indicador bueno. Cada elemento entra y sale una vez de la cola. El byte guarda 2·parent+flag ≤ 101 con k≤50, también válido para byte con signo de Java. Una cola final de menos de diez revisores no añade multas; n<10 admite cero amigos y cero multas.

C++/Rust compactos guardan k+1 costes u16 y una máscara u64 de predecesores por fila de revisor: un bit útil por estado de amigos, con bits 1..50 en una palabra. La multa total es como máximo⌊(n+k)/10⌋≤1005, que cabe en u16. Rust reserva n+1 máscaras: O(n+k) palabras fijas más texto de entrada de longitud I. C++ reserva arrays máximos fijos de 10001 caracteres,10001 máscaras u64,51 costes u16 y 50 posiciones enteras incluso para entradas pequeñas. Su tiempo sigue en O(n(k+1)); empaquetar ahorra representación sin cambiar transiciones. Python y Rust didáctico/compacto retienen toda la entrada y añaden O(I) espacio. Los amigos tras el último revisor no reducen multas anteriores, por lo que existe un óptimo sin ellos, aunque el verificador acepta cualquier colocación óptima válida.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1611_dp.cpp](1611_dp.cpp) | G++ 13.2 x64 | dp | O(n·(k + 1)) | AC | 0.015 s | 2412 KB | 11321890 |
| [1611_dp.go](1611_dp.go) | Go 1.14 x64 | dp | O(n·(k + 1)) | AC | 0.031 s | 6184 KB | 11322096 |
| [1611_dp.java](1611_dp.java) | Java 1.8 | dp | O(n·(k + 1)) | AC | 0.125 s | 2792 KB | 11322098 |
| [1611_dp.py](1611_dp.py) | Python 3.12 x64 | dp | O(n·(k + 1)) | AC | 0.375 s | 13328 KB | 11322099 |
| [1611_dp.rs](1611_dp.rs) | Rust 1.75 x64 | dp | O(n·(k + 1)) | AC | 0.046 s | 4520 KB | 11321891 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1611_dp_optimized.py](1611_dp_optimized.py) | Python 3.12 x64 | dp | O((n + k)·(k + 1)) | AC | 0.093 s | 848 KB | 11317970 |
| [1611_dp_optimized.go](1611_dp_optimized.go) | Go 1.14 x64 | dp | O((n + k)·(k + 1)) | AC | 0.015 s | 1248 KB | 11317975 |
| [1611_dp_optimized.java](1611_dp_optimized.java) | Java 1.8 | dp | O((n + k)·(k + 1)) | AC | 0.093 s | 660 KB | 11317985 |
| [1611_dp_optimized.rs](1611_dp_optimized.rs) | Rust 1.75 x64 | dp | O(n·(k + 1)) | AC | 0.046 s | 224 KB | 11322342 |
| [1611_dp_optimized.cpp](1611_dp_optimized.cpp) | G++ 13.2 x64 | dp | O(n·(k + 1)) | AC | 0.015 s | 204 KB | 11322343 |

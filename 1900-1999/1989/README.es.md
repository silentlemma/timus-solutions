# 1989. Palíndromos con reemplazos de letras

[Timus 1989](https://acm.timus.ru/problem.aspx?space=1&num=1989) · dificultad 338 · strings, fenwick, hashing

Problema original de Mikhail Rubinchik, del Campeonato Abierto de la UrFU 2013.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Mantenga una palabra de `n` letras inglesas minúsculas. Cada operación
cambia una letra o pregunta si una subcadena inclusiva se lee igual en
ambos sentidos. Hay `m` operaciones, `5≤n,m≤100000`, con posiciones
numeradas desde 1. Límite de tiempo: 0.5 segundos; memoria: 64 MB.

## Entrada

La palabra, luego `m` y después las `m` operaciones. `change i a` asigna
la letra latina minúscula `a` a la posición `i`, con `1≤i≤n`. `palindrome? l r` consulta
el intervalo inclusivo `l..r`, con `1≤l≤r≤n`. Se permite asignar la
letra que ya estaba presente.

## Salida

Para cada consulta, en orden, imprima `Yes` si la subcadena es
palíndroma, y `No` en caso contrario. Los reemplazos no producen salida.

## Evaluación

Las salidas se comparan token a token.

## Ejemplos

Entrada:

```
abccax
14
palindrome? 1 6
palindrome? 2 5
change 6 a
change 5 b
palindrome? 1 6
palindrome? 2 5
change 3 z
palindrome? 2 5
change 4 z
palindrome? 1 6
palindrome? 3 4
palindrome? 6 6
change 6 a
palindrome? 1 6
```

Salida:

```
No
No
Yes
Yes
No
Yes
Yes
Yes
Yes
```

En el ejemplo propio, abccax y su interior bcca no son palíndromos. Cambiar las posiciones 6 y 5 por a y b produce abccba; tanto la palabra como bccb son palíndromos. Cambiar la posición 3 por z rompe el interior, y cambiar después la 4 por z restaura abzzba. Su centro zz y la última letra aislada son palíndromos. Asignar otra vez a a la posición 6 no cambia nada, por lo que la consulta final de toda la palabra sigue dando Yes.

## Solución

### Búferes reflejados exactos: C++, Go, Python, Rust

Guarde la palabra `s` y su reverso `t`, manteniendo `t[n−1−i]=s[i]`.
Cada reemplazo escribe en las dos posiciones correspondientes. Convierta
la consulta al intervalo semiabierto `[l,r)` con índices desde cero. Su
reverso es exactamente `t[n−r:n−l]`, que se compara con `s[l:r]`.

La construcción inicial cumple el invariante y cada escritura doble lo
conserva, incluso si la letra no cambia. Para todo desplazamiento `j`,
`t[n−r+j]=s[r−1−j]`. Así, los intervalos son iguales exactamente cuando
todas las parejas reflejadas de la subcadena coinciden. Esto demuestra
cada respuesta sin colisiones. Los intervalos unitarios y los extremos
no necesitan casos especiales.

Sea `L` la suma de las longitudes consultadas. La inicialización cuesta
`O(n)`, un reemplazo `O(1)` y una consulta a lo sumo su longitud. El
total es `O(n+m+L)`, con peor caso `O(nm)`, no logarítmico. Las
comparaciones contiguas usan `memcmp` en C++, `bytes.Equal` en Go,
igualdad de cortes en Rust y `bytearray.startswith` con un `memoryview`
del reverso en CPython. Se ejecutan en código nativo. La vista de Python
observa las modificaciones puntuales; las consultas no copian los
caracteres ni redimensionan los búferes.

La comparación real solo necesita `h=floor((r−l)/2)` caracteres:
`s[l:l+h]` frente a `t[n−r:n−r+h]`. Así se verifica cada pareja una vez;
el carácter central de una longitud impar coincide consigo mismo. Para
un solo carácter ambos rangos son vacíos y el resultado es verdadero.

### Cuatro campos y árboles de Fenwick: Java

Para cada primo `p=1000000007,1000000009,998244353,1000000033`,
seleccione independientemente una base uniforme `B` de `2..p−2`.
Precalcule potencias y mantenga dos árboles con pesos `s[i]Bⁱ` y
`s[i]Bⁿ⁻¹⁻ⁱ` módulo `p`. La construcción lineal suma cada nodo a su
padre. La diferencia entre la letra nueva y la anterior modifica dos
pesos; cada actualización cuesta `O(log n)`.

Para `[l,r)`, calcule las sumas `F,G` restando prefijos y compruebe
`F·Bⁿ⁻ʳ ≡ G·Bˡ (mod p)` en todos los campos. El escalado alinea las
potencias de las letras reflejadas. Un palíndromo siempre pasa. Si no lo
es, la resta de los polinomios alineados, tras quitar la potencia común,
es un polinomio no nulo de grado a lo sumo `n−1`: algún coeficiente es
una diferencia no nula entre −25 y 25, también no nula en cada campo.

Un polinomio no nulo sobre un campo tiene a lo sumo tantas raíces como
su grado. Para una entrada fija independiente de las bases, la
probabilidad de algún `Yes` falso entre como máximo `m` consultas es a
lo sumo `m·∏((n−1)/(p−3)) < 1.1·10⁻¹¹`. Se eligen las bases con
`java.util.Random`. Es un algoritmo Monte Carlo, no una certificación
determinista; la cota supone elecciones uniformes independientes y
excluye consultas adaptativas basadas en las bases secretas. Cuatro
campos requieren `O(n+m log n)` tiempo y `O(n+m)` memoria con las
respuestas acumuladas. Una desigualdad en cualquier campo permite
rechazar de inmediato.

## Notas por lenguaje

Se usan códigos ASCII. Java calcula productos menores que `p²<1.01·10¹⁸`
en `long` y normaliza las diferencias negativas antes de multiplicar.
Cada nodo es menor que `p`; sumar dos nodos cabe en `int`, y acumular
hasta 17 nodos de un prefijo cabe en `long`. No hacen falta inversos
modulares. Java usa entrada por búfer de bytes y Go es compatible con
1.14.

Las versiones exactas guardan `O(n)` letras y hasta `O(m)` respuestas.
Go y Rust también retienen `I` bytes de entrada: memoria real
`O(n+m+I)`. Python usa CPython 3.12; las mediciones de PyPy 3.10
excedieron tiempo y memoria con consultas palíndromas largas. La
comparación exacta conserva un peor caso cuadrático, así que el límite
de 0,5 segundos es ajustado para ella. Los radios estáticos de Manacher no soportan por sí
solos cambios puntuales; reconstruirlos tras cada cambio también puede
ser cuadrático.

Trampa al generar pruebas: los casos del generador 26–29
(`generated_exhaustive5` a `generated_exhaustive8`) solo usan tamaños
`5..8`. El modo binario `exhaustiveN` produce
`m=N·2^N·(1+N(N+1)/2)` operaciones. Por tanto, `exhaustive4` viola `n≥5`,
y `exhaustive9` produce 211968 operaciones, superando `m≤100000`.
El generador rechaza tamaños fuera de `5..8` antes de construir la secuencia.

## Soluciones optimizadas

`1989_hashing_strings.cpp`. Añade filtro hash negativo seguro al chequeo exacto dinámico. Guarda hashes polinomiales uint64 directo/inverso por bloques de 64 y árbol: distintos certifican No. Iguales SIEMPRE pasan a comparación exacta o certificado exacto previo; colisiones solo añaden trabajo, nunca falso Yes. Tras cambio real reconstruye bloque y camino del árbol. Conserva atajos uniformes, certificados exactos calientes/cacheados y Manacher por época estática tras suficientes escaneos. O(N) espacio; cota conservadora O(N+MN) para M operaciones, sin prometer consultas exactas logarítmicas. hashing_strings difiere de comparación directa conservada. Usa 516 KB frente a 280 KB; tiempo Accepted propio 0.031 s frente a 0.281 s.

Fuente exacto: G++ 13.2 x64 Accepted #11327841: 0.031 s / 516 KB. Puestos guardados del grupo de compilador del 2026-11-20, tiempo y luego memoria: 2/70; 2/70. Admisión estricta usa solo tiempo bajo 1024 KB: diez primeros o 15% superior, empates comparten puesto y corte se redondea arriba. Ambas cumplen meta propia C++ diez primeros/15% superior, sin asterisco. La variante anterior conservada tiene su par propio #11310441 (G++ 13.2 x64): 0.281 s / 280 KB; no mezclar métricas ni runtimes. Bases didácticas intactas.

- `1989_hashing_strings.cpp`: 0.031 s / 516 KB; base didáctica conservada `1989_strings.cpp` (G++ 13.2 x64): 0.375 s / 1560 KB.

C++ y Go guardan la cadena y su inversa y comparan exactamente las mitades reflejadas. Cuentan las parejas adyacentes distintas. Un cambio afecta como máximo a dos parejas y, si no queda ninguna, toda consulta se cumple de inmediato. PyPy guarda sumas polinómicas directas e inversas en árboles de Fenwick con dos módulos primos y bases aleatorias independientes. Un cambio actualiza cuatro sumas. Cada consulta resta prefijos y alinea los exponentes de los dos sentidos. La comparación es probabilística por posibles colisiones. PyPy conserva las órdenes como bytes y escribe respuestas en lotes limitados.

El envío aceptado en Go 1.14 x64 tarda 0.281 s frente a 0.265 s de la base y usa 1 364 KB frente a 10216 KB.

El envío aceptado en PyPy 3.10 x64 tarda 0.234 s frente a 0.500 s de la base y usa 11 204 KB frente a 9896 KB.

Las implementaciones base aceptadas [1989_strings.java](1989_strings.java), [1989_strings.rs](1989_strings.rs) también cubren el conjunto rápido: en la instantánea de comparación guardada ya cumplen la regla de inclusión por estar en el 15% superior o en los diez primeros puestos, tanto en tiempo como en memoria. Se reutilizan los mismos fuentes sin copias idénticas. Un asterisco señala una versión que todavía no alcanza el objetivo de clasificación de su lenguaje.

### Nuevas versiones aceptadas

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

`1989_hashing_strings_optimized.rs`. Un árbol de segmentos mantiene hashes polinómicos directos e inversos de bloques de 64 caracteres. La desigualdad demuestra No; la igualdad exige comparar los bytes reflejados o un certificado exacto del intervalo y versión. Tras suficientes recorridos sin cambios se calculan radios de Manacher. Un cambio real invalida certificados y radios; asignar el mismo carácter los conserva. Las colisiones no alteran respuestas; el peor caso sigue siendo O(nm), sin prometer una cota logarítmica probabilística. Se leen tokens con un búfer nativo acotado; los cortos se guardan dentro del objeto y solo los largos reservan espacio extra. La conversión decimal conserva las cotas con signo sin guardar toda la entrada de comandos. La entrada de C llama directamente al solucionador y vacía la salida de Rust antes de volver; se conserva la implementación de entrada habitual.

Accepted #11329033 (Rust 1.75 x64): **0.046 s / 1308 KB**. Comparación archivada: `1989_strings.rs` (Rust 1.75 x64) — 0.281 s / 5200 KB (#11292377).

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1989_strings.cpp](1989_strings.cpp) | G++ 13.2 x64 | strings | O(n+m+L) | AC | 0.375 s | 1560 KB | 11292373 |
| [1989_strings.go](1989_strings.go) | Go 1.14 x64 | strings | O(n+m+L) | AC | 0.265 s | 10216 KB | 11292374 |
| [1989_strings.java](1989_strings.java) | Java 1.8 | strings | O(n+m log n) | AC | 0.14 s | 10412 KB | 11328328 |
| [1989_strings.py](1989_strings.py) | Python 3.12 x64 | strings | O(n+m+L) | AC | 0.500 s | 9896 KB | 11292375 |
| [1989_strings.rs](1989_strings.rs) | Rust 1.75 x64 | strings | O(n+m+L) | AC | 0.281 s | 5200 KB | 11292377 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1989_strings_optimized.cpp](1989_strings_optimized.cpp) \* | G++ 13.2 x64 | strings | O(n+m+L) | AC | 0.281 s | 280 KB | 11310441 |
| [1989_hashing_strings.cpp](1989_hashing_strings.cpp) | G++ 13.2 x64 | hashing, strings | O(N+MN) conservative worst case; O(N) storage | AC | 0.031 s | 516 KB | 11327841 |
| [1989_strings_optimized.go](1989_strings_optimized.go) | Go 1.14 x64 | strings | O(n+m+L) | AC | 0.281 s | 1364 KB | 11310442 |
| [1989_fenwick.py](1989_fenwick.py) | PyPy 3.10 x64 | fenwick | O(n + m log n) | AC | 0.234 s | 11204 KB | 11311248 |
| [1989_hashing_strings_optimized.rs](1989_hashing_strings_optimized.rs) | Rust 1.75 x64 | hashing, strings | O(nm) worst-case time; O(n+m) space | AC | 0.046 s | 1308 KB | 11329033 |

\* Accepted; aún no se alcanza el objetivo de [RATING_CRITERIA.md](../../RATING_CRITERIA.md). Esta versión puede optimizarse más.

# 2105. Encuentros de dos ciclistas en sentidos opuestos

[Timus 2105](https://acm.timus.ru/problem.aspx?space=1&num=2105) · dificultad 206 · math

Problema original de Nikita Sivukhin, del Campeonato Juvenil de la UrFU 2016.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Dos niños recorren un camino circular de longitud L en sentidos
opuestos con velocidades v_A y v_B, saliendo juntos, durante T segundos;
a veces uno de ellos se detiene un rato. Un encuentro es un momento en
que están en el mismo punto sin haberlo estado justo antes. Contar los
encuentros. Los límites son 1 segundo y 64 MB.

## Entrada

Primera línea: cuatro enteros L,T,v_A,v_B, longitud, duración y velocidades al moverse.1 ≤ L ≤ 10^9,1 ≤ T ≤ 10^6,1 ≤ v_A,v_B ≤ 1000. Segunda línea entero n,0 ≤ n ≤ 100000. Luego n líneas type,start,duration:type 1 Alice/type 2 Bob;0 ≤ start,duration ≤ T y start+duration ≤ T. Orden no decreciente por start. Dos intervalos cerrados del mismo ciclista se cruzan como máximo en un punto: duraciones positivas pueden tocarse sin solaparse. Paradas cero válidas incluso dentro de otra; ambos pueden parar simultáneamente.

## Salida

El número de encuentros.

## Evaluación

Comparación local exacta: run_tests.same compara textos COMPLETOS real/esperado tras rstrip(). Solo ignora blanco final de toda la salida. Espacios iniciales/interiores, signo más, ceros iniciales y salida extra importan. Un entero no negativo, sin tolerancia flotante; salto final opcional. Prueba anterior PyPy registró13 casos: conteo histórico, no ejecución nueva. Cada fuente conserva Accepted exacto propio.

## Ejemplos

### Ejemplo 1

Entrada:

```
8 9 3 1
4
1 1 2
1 3 2
2 4 1
1 9 0
```

Salida:

```
2
```

## Solución

Yendo en sentidos opuestos, los dos están en el mismo punto exactamente
cuando la distancia recorrida entre ambos es múltiplo de L. Esa
distancia nunca decrece y empieza en 0, así que cada múltiplo kL con
k ≥ 1 hasta la distancia final se alcanza una vez y cuenta como un
encuentro, aunque los dos se queden quietos allí un rato; el comienzo
no cuenta. Dos paradas de un niño se intersecan a lo sumo en un punto, así que cada uno rueda
T menos la suma de sus paradas, y la respuesta es
⌊(v_A · ride_A + v_B · ride_B) / L⌋, con enteros de 64 bits (precisión arbitraria en Python).

Ejemplo propio:Alice descansa 4 y rueda 5;Bob descansa 1 y rueda 8. Recorrido combinado 3*5+1*8=23 con longitud 8 da dos encuentros, en 21/4 y 29/4 segundos. Dos paradas Alice se tocan; parada cero enT=9 no cambia nada.

Sea n número de paradas,I bytes de entrada y W línea más larga. Incluso n=0 procesa cabecera: O(I+n+1) tiempo, O(n+1) con campos canónicos acotados; no existe K indefinida. Estado numérico O(1). Python sencillo lee/divide toda entrada y materializa 3*n enteros restantes, espacio O(I+n). Rust sencillo guarda todo String y parsea perezoso,O(I). C++/Go sencillo/Java y Go/Rust rápidos usan búferes acotados O(1) para tokens canónicos. Python rápido usa readline por parada, temporal O(W), constante para líneas canónicas acotadas. Cabecera≤29 bytes LF/parada≤16; cota conservadora total 1600036 LF o 1700038 CRLF,no se afirma coexistencia de todas las líneas máximas bajo no-solapamiento. Cada descanso≤T, recorrido/resultado en[0,2000000000]; signed 64 seguro. Java StreamTokenizer convierte enteros de entrada≤10^9 desde double exactamente antes de aritmética long. Python exacto y aquí acotado. Salida≤10 dígitos más salto opcional.

## Soluciones optimizadas

`2105_math_optimized.go`. Conserva fórmula de distancia total en sentidos opuestos. Lee triples participante/inicio/duración y acumula dos tiempos de descanso; inicios innecesarios por intervalos no solapados garantizados. O(n) tiempo y espacio auxiliar constante. Buffers acotados de entrada de 256 bytes y salida de 64 usan syscall.Read/Write de Go 1.14, reintentan EINTR/escrituras parciales y tratan EOF de cero bytes. Elimina inicialización fmt/bufio/os.File. Pruebas Linux y compilación cruzada Windows validan funcionamiento y construcción; las métricas pareadas siguientes vienen de nuestro Accepted exacto en juez Windows. Se conserva fuente didáctica legible.

Frente a `2105_math.go`: tiempo 0.015 s → 0.031 s; memoria 1084 KB → 284 KB.

`2105_math_optimized.rs`. Mantiene fórmula de distancia total en sentidos opuestos y dos sumas de descanso. Lee triples participante/inicio/duración en flujo; descarta inicio como antes, pues intervalos no se solapan y solo importa descanso total. Elimina texto retenido y formato Rust sin cambiar cálculo de encuentros. O(n) tiempo, O(1) espacio; conserva fuente legible con fórmula.

Frente a `2105_math.rs`: tiempo 0.015 s → 0.031 s; memoria 196 KB → 60 KB.

La distancia relativa es monótona: (speedA+speedB)*T menos speed*duration de cada parada del ciclista correspondiente. Al no solaparse sus paradas, la resta es exacta sin depender del inicio. Cada nuevo múltiplo de la longitud crea un encuentro; detenerse en un múltiplo ya alcanzado no crea otros. El cociente es la respuesta. Las variantes compactas solo guardan el acumulado y descartan cada parada leída. Python usa los flujos existentes y enteros exactos. Se conservan las cinco bases.

- `2105_math_optimized.py`: 0.125 s / 264 KB; base `2105_math.py`: 0.062 s / 440 KB; cambio respecto a la base: tiempo +101.6%, memoria -40.0%.

## Notas por lenguaje

[Criterios comunes](../../RATING_CRITERIA.md): top 10 O top 15% ordinario, empates comparten puesto y porcentaje redondea arriba.1–10 rivales del compilador EXACTO SUSTITUYEN puestos por referencia 1/2/3,margen 15% y mínimo un tic. Nuestra memoria<1024 KB exime memoria; si no, ambas. Excluir autor propio y tiempos externos bajo 0.015 s ANTES de cohorte; elevar solo nuestros inferiores al mínimo. Sin primer puesto separado, alternativa mejora 30% ni corteID/fecha. Pares históricos y bases conservados, incluso variantes optimizadas más lentas.

Caché:C++tiempo 1/63 con 136 KB pasa sin memoria;Java tiempo 6/38 con 388 KB pasa sin memoria. CPython base tiempo 1/135 con 440 KB pasa;PyPy rápido tiempo 125/135 con 264 KB FALLA tiempo, conserva estrella. Ambos intérpretes exactos tienen más de 10 rivales, ranking ordinario actual del lenguaje. Go sin rivales exactos 1.14/actuales pero con UNO antiguo Go 1.3: fallback explícito todas versiones, puestos ordinarios NO excepción escasa exacta. Base tiempo 1/2 y memoria 2/2 pasan AMBAS top 10 con 1084 KB;rápido tiempo 2/2 con 284 KB pasa SOLO TIEMPO. Rust CERO rivales incluso fallback:rango numérico DESCONOCIDO. Base intacta aprobada individualmente frente a C++ Accepted intacto, no por mejora 30%. Rápido Rust distinto conserva marcador desconocido, no fallo medido.

Go rápido usa syscall.Read/Write con 256 entrada/64 salida/20 dígitos. Rust rápido usa C ABI getchar/putchar y 20 dígitos; retornar de main permite vaciado normal C. Solo probada salida válida, sin prometer recuperación arbitraria I/O. Go reintenta EINTR y avanza escrituras parciales por inspección, sin inyección de fallos. Ambos leen cada triple aunque descartan start. Python rápido lee cuatro campos primera línea,n segunda y n triples, sin salto final obligatorio. Viejos controles Linux/Windows son históricos; nuevos locales usan toolchains fijados. Cambios Input/Checking requieren renovar revisión Rust, bytes y pares Accepted intactos.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2105_math.cpp](2105_math.cpp) | G++ 13.2 x64 | math | O(I+n+1) time; O(1) space | AC | 0.015 s | 136 KB | 11294747 |
| [2105_math.go](2105_math.go) | Go 1.14 x64 | math | O(I+n+1) time; O(1) space | AC | 0.015 s | 1084 KB | 11294750 |
| [2105_math.java](2105_math.java) | Java 1.8 | math | O(I+n+1) time; O(1) space | AC | 0.093 s | 388 KB | 11309241 |
| [2105_math.py](2105_math.py) | Python 3.12 x64 | math | O(I+n+1) time; O(I+n) space | AC | 0.062 s | 440 KB | 11294751 |
| [2105_math.rs](2105_math.rs) | Rust 1.75 x64 | math | O(I+n+1) time; O(I) space | AC | 0.015 s | 196 KB | 11309404 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2105_math_optimized.py](2105_math_optimized.py) \* | PyPy 3.10 x64 | math | O(I+n+1) time; O(W) space | AC | 0.125 s | 264 KB | 11309678 |
| [2105_math_optimized.rs](2105_math_optimized.rs) \* | Rust 1.75 x64 | math | O(I+n+1) time; O(1) space | AC | 0.031 s | 60 KB | 11325618 |
| [2105_math_optimized.go](2105_math_optimized.go) | Go 1.14 x64 | math | O(I+n+1) time; O(1) space | AC | 0.031 s | 284 KB | 11325659 |

\* PyPy falla meta temporal medida. Rust optimizado sin rivales tiene rango numérico desconocido, marcador conservado; base Rust tiene aprobación cualitativa individual separada, no primer puesto medido.

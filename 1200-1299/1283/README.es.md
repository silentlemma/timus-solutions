# 1283. Años hasta un umbral con pérdida porcentual

[Timus 1283](https://acm.timus.ru/problem.aspx?space=1&num=1283) · dificultad 116 · math

Problema original de Leonid Volkov (preparado por Ivan Dashkevich), del Concurso Individual de la Universidad Estatal de los Urales 2004.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un saldo inicial G pierde cada año p por ciento de su valor actual. Halla el primer año en que no supera L. Se dan enteros G y L hasta 2³¹−1 y un entero p de 1 a 99; el enunciado no fija cotas inferiores explícitas para los importes. Si G ≤ L, la respuesta es cero. La solución explica la interpretación finita con importes positivos y la ambigüedad del umbral cero.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

Tres enteros separados por espacios: G, L y p, en ese orden.

## Salida

El número de años.

## Evaluación

Las pruebas del repositorio comparan exactamente los tokens de salida; los espacios entre tokens no son significativos.

## Ejemplos

### Ejemplo 1

Entrada:

```
81 64 20
```

Salida:

```
2
```

### Ejemplo 2

Entrada:

```
625 256 20
```

Salida:

```
4
```

## Solución

Tras k años el oro es exactamente G · ((100 − p)/100)^k, y la respuesta
es el primer k con eso como mucho L. En números enteros la prueba es

```text
G · (100 − p)^k ≤ L · 100^k
```

Multiplica cada año los lados por 100−p y 100 hasta que el izquierdo no sea mayor. Con importes positivos iniciales acotados se requieren como máximo unas 2140 iteraciones, y los productos tienen O(Y+1) cifras o bloques tras Y años. Las bases C++ y Rust implementan vectores propios de base 10⁹, de menor a mayor peso: multiplican por un factor con acarreo y comparan longitud y luego bloques altos. Go usa math/big, Java BigInteger y Python enteros nativos. La aritmética básica cuesta O((Y+1)²) operaciones con cifras y O(Y+1) almacenamiento vivo, incluidos temporales y el caso de cero años. Los búferes de entrada son adicionales: Rust retiene su String; la línea y los tokens Python son temporales de análisis liberados tras desempaquetar los enteros. Los otros lectores usan scanner/stdio para tres campos acotados.

La cota del número de iteraciones supone G y L positivos, y el
enunciado no les da límites inferiores: con G > 0 y L = 0, el oro sigue
siendo positivo tras cualquier número finito de años, y no hay respuesta
finita.

Detalles a tener en cuenta:

- el oro puede caer justo en el límite, y la coma flotante no lo ve:
  300 · 0,81 da 243,00000000000003, un año de más con L = 243
  (prueba 05), y ln(9801/10000) / ln(0,99) redondea hacia arriba a tres
  años en vez de dos (prueba 06);
- si el oro ya no pasa de L, la respuesta es 0 (pruebas 03, 04).

Las revisiones de los fuentes descritas arriba ya obtuvieron sus propios Accepted. Las tablas de soluciones indican los envíos finales que corresponden a cada fuente y sus mediciones conjuntas de tiempo y memoria; las observaciones anteriores describen revisiones previas. Se conservan todas las implementaciones sencillas con valor didáctico.

## Soluciones optimizadas

versión alternativa en Python. Busca primer año Y con G(100−p)^Y≤L100^Y mediante duplicar cota y búsqueda binaria de potencias enteras exactas. Sin logaritmos,importar gcd/math ni multiplicación por cada año. G≤L incluido cero inmediato, igualdades exactas. Bits D y coste M(D): cota O(log²(Y+2)·M(D)) tiempo,O(D) espacio. Algoritmo de búsqueda con nombre propio, conserva versión anual sencilla.

La solución optimizada en Java guarda cada lado como un arreglo de
dígitos en base 10⁹ que multiplica en su sitio, ampliando el arreglo
solo cuando aparece un dígito nuevo, en lugar de crear dos objetos
`BigInteger` nuevos cada año; un dígito por como mucho 100 más el
acarreo sigue por debajo de 10¹¹ y cabe en `long`. Lee G, L y p cifra a
cifra directamente desde `System.in` en `int`, que basta porque no pasan
de 2³¹ − 1, en lugar de crear un `Scanner`: versión optimizada en Java.

### Mejora medida

Java mantiene la comparación anual exacta con bloques mutables de base 10⁹. Para entradas iniciales acotadas, el almacenamiento vivo es O(Y+1) bloques más búferes, incluidos arreglos temporales al ampliar capacidad. Las tablas registran las implementaciones actuales completas; las observaciones no aíslan el efecto de un cambio particular.

versión alternativa en Rust. Conserva la comparación exacta de G*(100-p)^Y y L*100^Y, reduciendo antes G/L y (100-p)/100 por sus mcd. Mantiene ambos productos en u128 mientras la multiplicación comprobada funcione; al desbordar convierte los dos valores previos intactos en dígitos u32 de base 10^9 y continúa exactamente. G<=L devuelve cero antes de reducir. Ningún logaritmo, flotante ni epsilon decide cuándo parar. Con Y años y hasta D dígitos, tiempo O((Y+1)·D), espacio O(D); los dígitos estrechos y la vía de enteros nativos reducen el coste. La versión Rust lee y escribe mediante el entorno de C, sin conservar un String de entrada decodificada ni construir un String de salida con formato. Se conserva la fuente sencilla con Accepted.

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

versión optimizada en Go. A diferencia de versión básica en Go, que usa
`math/big` y los factores sin reducir `100-p` y `100`, introduce bloques
mutables `[]uint32` de base 10⁹, menos significativo primero. Divide los
factores anuales por su mcd antes de aumentar los dos productos exactos;
no reduce el `G/L` inicial. La multiplicación por bloques y la comparación
por longitud y bloques superiores sustituyen la aritmética genérica. Un
búfer recargable de 256 bytes analiza los tres enteros con cursor local
y acumulación decimal negativa; búferes temporales fijos imprimen los años.
La desigualdad de parada y la igualdad se conservan. Con hasta `D` bloques,
tiempo `O((Y+1)·D)` y espacio auxiliar vivo `O(D+B)` para búferes fijos `B`;
los valores iniciales acotados dan `D = O(Y+1)`.

## Notas por lenguaje

Los [criterios compartidos](../../RATING_CRITERIA.md) rigen todos los lenguajes:
diez primeros o 15% superior para las métricas necesarias, reemplazados
por la referencia con 1–10 rivales del mismo compilador. Por debajo de
1024 KB solo se compara tiempo. Se excluyen rivales más rápidos que
`0.015 s`; solo nuestro tiempo se eleva a ese mínimo. No hay otro
requisito de primer puesto o mejora del 30%, ni corte por fecha o ID.

La auditoría guardada admite ambos fuentes Rust por ranking ordinario
de tiempo, incluido el alternativo (); la explicación
anterior de falta de referencia queda obsoleta. C++, CPython sencillo y
Java alternativo también cumplen ranking ordinario de tiempo. Go alternativo
cumple la referencia del grupo pequeño del mismo compilador solo por tiempo.
Go y Java sencillos no cumplen sus comparaciones, pero se conservan para
enseñanza. El PyPy binario adicional no cumple tiempo, pero se conserva como alternativa algorítmica básica sin marca;
CPython ya cierra la posición Python. La discusión del 18 de noviembre de
2026 es histórica; se conservan todas las mediciones Accepted emparejadas.

Las tablas siguen la [política de implementaciones](../../IMPLEMENTATION_POLICY.md). La básica conserva soluciones legibles y algoritmos diferentes útiles; una base que cumple ya cubre su lenguaje. Las filas optimizadas se eligen primero por tiempo registrado y luego por menor memoria a igual tiempo. Los nombres históricos no determinan el papel en la tabla.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1283_math.cpp](1283_math.cpp) | G++ 13.2 x64 | math | O((Y+1)²) | AC | 0.015 s | 204 KB | 11284476 |
| [1283_math.go](1283_math.go) | Go 1.14 x64 | math | O((Y+1)²) | AC | 0.031 s | 1276 KB | 11284478 |
| [1283_math.java](1283_math.java) | Java 1.8 | math | O((Y+1)²) | AC | 0.109 s | 5600 KB | 11284490 |
| [1283_math.py](1283_math.py) | Python 3.12 x64 | math | O((Y+1)²) | AC | 0.078 s | 480 KB | 11284484 |
| [1283_math.rs](1283_math.rs) | Rust 1.75 x64 | math | O((Y+1)²) | AC | 0.015 s | 232 KB | 11284494 |
| [1283_math_optimized.rs](1283_math_optimized.rs) | Rust 1.75 x64 | math | O((Y+1)·D) | AC | 0.031 s | 68 KB | 11325092 |
| [1283_binary_search_math.py](1283_binary_search_math.py) | PyPy 3.10 x64 | binary_search, math | O(log²(Y+2)·M(D)) time; O(D) space | AC | 0.125 s | 252 KB | 11338287 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1283_math_optimized.java](1283_math_optimized.java) | Java 1.8 | math | O((Y+1)²) | AC | 0.093 s | 396 KB | 11338281 |
| [1283_parsing_optimized.go](1283_parsing_optimized.go) | Go 1.14 x64 | parsing | O((Y+1)²) | AC | 0.031 s | 808 KB | 11331000 |

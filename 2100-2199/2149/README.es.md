# 2149. Girar palomas ASCII hasta un patrón ordenado

[Timus 2149](https://acm.timus.ru/problem.aspx?space=1&num=2149) · dificultad 148 · implementation

Problema original de Kirill Borozdin, del Concurso de Programación por Equipos de los Urales 2019.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

n palomas están en fila, con n par, cada una mirando a la izquierda o a
la derecha, dibujadas en ASCII. La fila está ordenada cuando la mitad
izquierda mira hacia un lado y la derecha hacia el otro, o cuando las
palomas en posiciones pares miran hacia un lado y las de posiciones
impares hacia el otro. Hallar el menor número de palomas que hay que
girar. Los límites son 0.5 segundos y 256 MB.

## Entrada

n, 2 ≤ n ≤ 100, y luego tres líneas de 5n − 1 caracteres con las
palomas: `<@..`, `.OO=`, `./\.` para una paloma que mira a la izquierda
y `..@>`, `=OO.`, `./\.` para una que mira a la derecha, separadas por
columnas de puntos.

## Salida

El menor número de giros.

## Evaluación

El manifiesto usa exact: el ejecutor compara cadenas completas después de rstrip() en ambas. Ignora blancos finales; no ignora blancos iniciales, ceros iniciales, tokens adicionales ni otra escritura del número. Imprimir el mínimo único como entero decimal ordinario.

## Ejemplos

### Ejemplo 1

Entrada:

```
10
..@>...@>...@>...@>...@>...@>...@>...@>...@>.<@..
=OO..=OO..=OO..=OO..=OO..=OO..=OO..=OO..=OO...OO=
./\.../\.../\.../\.../\.../\.../\.../\.../\.../\.
```

Salida:

```
4
```

### Ejemplo 2

Entrada:

```
6
<@.....@>.<@.....@>...@>...@>
.OO=.=OO...OO=.=OO..=OO..=OO.
./\.../\.../\.../\.../\.../\.
```

Salida:

```
1
```

## Solución

Solo hace falta la primera línea: con índices desde cero, la paloma i
mira a la izquierda exactamente cuando el carácter de la posición 5i es
`<`. Se prueban cuatro patrones candidatos, en dos pares de opuestos. Se
cuentan las palomas que difieren de "la mitad izquierda mira a la
izquierda y la derecha a la derecha"; su patrón opuesto difiere justo en
las demás palomas, así que necesita n menos esa cuenta. Lo mismo vale
para "las posiciones pares miran a la izquierda y las impares a la
derecha". La respuesta es el menor de los cuatro números, hallado en
O(n).

Sea I bytes de entrada. Tiempo completo O(I+n), O(n) para el dibujo canónico de cuatro líneas. Contadores de orientación O(1) palabras; almacenamiento de entrada adicional: bases C++/Go/Java/Python conservan fila superior O(n), Rust conserva String completo O(I). Python optimizado conserva bytes y crea row[::10], pico O(n), no constante. C++ optimizado asigna realmente row[500] y row_format[16]: O(MAX_N), MAX_N=100, constante con este límite. Java optimizado usa búfer4096 bytes y arreglo de salida21 bytes, espacio de trabajo O(1) independiente de n. Blancos iniciales arbitrarios afectan bytes leídos, no añaden palomas; la lectura no desaparece.

El primer ejemplo propio tiene diez palomas y mínimo cuatro giros. El segundo tiene seis; una de las últimas dos posiciones rompe un patrón adecuado, mínimo uno. Ambos dibujos se construyeron aquí y se guardan exactamente en pruebas.

## Soluciones optimizadas

Todas las versiones resuelven los cuatro objetivos de Hamming. C++ optimizado sustituye iostream/string por scanf y arreglo500 bytes, suficiente para499 caracteres y NUL, y consume explícitamente las dos filas inferiores. Bases C++/Go/Java/Python solo usan fila superior, Rust lee todo. Java optimizado lee fila superior directamente con búfer recargable real4096 bytes, avanzando cinco columnas entre primeros caracteres y cuatro después de última paloma. Evita Scanner, String superior y salida numérica formateada. No necesita drenar explícitamente filas inferiores, aunque el búfer puede haberlas recibido.

Python optimizado cuenta L palomas izquierdas, F en primera mitad y E en posiciones pares desde cero. Con h=n/2, mínimo del par por mitades h−|2F−L|; del par alternado h−|2E−L|. Respuesta h−max(|2F−L|,|2E−L|). Corte row[::10] selecciona cada segundo primer carácter; no hay otros signos menor en fila válida. Son diferencias de conteo, no prueba de rapidez inherente de PyPy.

Pares Accepted intactos: C++ base#11304075 0.015s/392KB, optimizado#11304538 0.015s/104KB; Java base#11304076 0.125s/1576KB, optimizado#11327419 0.093s/360KB. Java optimizado anterior#11304539 0.14s/392KB es observación histórica separada, no recibo del archivo actual. Python base#11295006 0.078s/412KB usa CPython3.12, optimizado#11323575 0.125s/244KB usa PyPy3.10. Diferencias entre runtimes no prueban aceleración de implementación ni admisión actual. Se elimina regla antigua30%. Cinco bases legibles y tres variantes distintas preservadas.

## Notas por lenguaje

Toda familia usa [criterios compartidos](../../RATING_CRITERIA.md), sin objetivo separado por lenguaje ni primer puesto. Normalmente top10 O top15%, empates compartidos y porcentajes arriba. Con1–10 envíos ajenos elegibles del compilador exacto, referencia primera/segunda/tercera sustituye puestos,15% de holgura y al menos un tick mostrado de tiempo. Memoria nuestra<1024KB se omite; si no, AMBAS métricas. Antes de elegir cohorte excluir autor propio y tiempos ajenos<0.015s; suelo solo a nuestros tiempos menores. Sin regla de mejora30% ni admisión por falta de rivales.

Caché actual C++ base/optimizado cumplen tiempo1/134, memoria omitida incluso base66/134. Java optimizado cumple tiempo1/54; base7/54 cumple tiempo pero memoria14/54 falla top10 y top15%, queda didáctica. Python base cumple tiempo2/79 con memoria omitida; PyPy64/79 falla pese a memoria1/79, estrella original conservada. CPython base ya cubre familia sin copia. Go tiene TRES rivales exactos1.14, tercero#10538521 0.031s/1064KB: límites0.046s/1223.60KB, nuestro0.015s/1100KB cumple AMBAS. Rust tiene UN rival exacto1.75,#11187940 0.046s/464KB, límite temporal0.062s; nuestro0.046s/240KB cumple solo tiempo. Son observaciones guardadas, no puestos vivos ni prueba portable de aceleración.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2149_implementation.cpp](2149_implementation.cpp) | G++ 13.2 x64 | implementation | O(I+n) | AC | 0.015 s | 392 KB | 11304075 |
| [2149_implementation.go](2149_implementation.go) | Go 1.14 x64 | implementation | O(I+n) | AC | 0.015 s | 1100 KB | 11295005 |
| [2149_implementation.java](2149_implementation.java) | Java 1.8 | implementation | O(I+n) | AC | 0.125 s | 1576 KB | 11304076 |
| [2149_implementation.py](2149_implementation.py) | Python 3.12 x64 | implementation | O(I+n) | AC | 0.078 s | 412 KB | 11295006 |
| [2149_implementation.rs](2149_implementation.rs) | Rust 1.75 x64 | implementation | O(I+n) | AC | 0.046 s | 240 KB | 11295008 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2149_implementation_optimized.cpp](2149_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(I+n) | AC | 0.015 s | 104 KB | 11304538 |
| [2149_implementation_optimized.java](2149_implementation_optimized.java) | Java 1.8 | implementation | O(I+n) | AC | 0.093 s | 360 KB | 11327419 |
| [2149_implementation_optimized.py](2149_implementation_optimized.py) \* | PyPy 3.10 x64 | implementation | O(I+n) | AC | 0.125 s | 244 KB | 11323575 |

\* Aceptada; aún no cumple el objetivo de clasificación. Puede optimizarse más.

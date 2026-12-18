# 1725. Máximo de cruces del pasillo al ocupar asientos

[Timus 1725](https://acm.timus.ru/problem.aspx?space=1&num=1725) · dificultad 142 · math

Problema original de Denis Dublennykh (preparado por Oleg Dolgorukov), del Concurso Regional de Programación por Equipos de los Urales 2009.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Límite de tiempo: 0.5 segundos. Memoria: 64 MB.

la primera persona se sienta primero en una fila de n asientos, en el asiento k; los
demás llegan uno a uno hasta llenar la fila. Cada uno entra por el
extremo con menos gente ya sentada entre ese extremo y su asiento, o,
si hay empate, por el extremo más cercano. Hallar el mayor número de
personas que pueden tropezar con las piernas de la primera persona.

## Entrada

La única línea contiene dos enteros n y k separados por un espacio (1 ≤ k ≤ n ≤ 50, n par). Los asientos se numeran de 1 a n.

## Salida

El mayor número de personas que tropiezan con la primera persona.

## Evaluación

El manifiesto compara tokens exactos: un entero decimal no negativo, no plan de llegada. Ignora blancos extremos y salto final; tokens extra/ausentes, signo más o ceros iniciales no coinciden con la escritura canónica. Sin tolerancia numérica. Verificación local independiente por DP de subconjuntos cubre todos los órdenes para cada n par≤16 y cada k, contando asientos ocupados y aplicando extremo cercano en empate.

## Ejemplos

### Ejemplo 1

Entrada:

```
10 4
```

Salida:

```
4
```

## Solución

Se llama lado lejano a la parte más larga de la fila más allá de
la primera persona; tiene max(k − 1, n − k) asientos. La respuesta es esa cantidad
menos 2, pero no menos de 0. `O(1)`.

Los dos asientos del extremo lejano nunca tropiezan. Más allá del
último no hay nadie, y más allá del penúltimo hay a lo sumo una
persona, mientras que al otro lado está la primera persona, y en el empate su propio
extremo está más cerca.

Todos los demás del lado lejano pueden tropezar. Se sientan primero los
dos asientos del extremo y luego se llena el lado lejano desde su
extremo hacia la primera persona. Así cada persona nueva tiene en el camino desde el
extremo de la primera persona solo a la primera persona, y desde el otro extremo al menos a dos
personas, por lo que pasa junto a la primera persona.

Mezclar llegadas no mejora la cota. Para n≥4, sean F y S las longitudes de los lados largo y corto (S≤F−1), x e y sus asientos ocupados, y a los ocupados del lado largo excluyendo sus dos extremos exteriores. El potencial P=max(a,y−1) es no decreciente y empieza en cero. Tropezar desde el lado largo exige x≥y+1, luego a≥x−2≥y−1: la llegada aumenta a y P en uno. Desde el lado corto exige y≥x+1, luego y−1≥x≥a: aumenta y y P en uno. Las otras llegadas no reducen P. Al final P=max(F−2,S−1)=F−2, por lo que hay como máximo F−2 tropiezos en total aunque se alternen lados. Para n=2 nadie tropieza. Con la construcción queda probado max(0,F−2).

Ejemplo propio tiene seis asientos a la derecha del 4. Ocupar 10 y 9, después 8, 7, 6 y 5: los últimos cuatro pasan al primer espectador. Respuesta 4.

Trampas:

- con n = 2 o con la primera persona en medio de cuatro asientos la respuesta es 0,
  no un número negativo;
- el lado lejano puede estar a cualquier lado de la primera persona.

Los programas calculan la misma fórmula acotada sin simular llegadas: O(1) aritmética/escalares. Valores≤50 y respuesta≤47 caben en enteros normales; limitar a cero evita negativos. Con entrada compacta las tablas O(1) son correctas. Si I cuenta bytes físicos con separadores, parsing O(I); Python read/split y Rust didáctico read_to_string retienen O(I), lectores por carácter estado constante más búferes runtime. Cotas de datos, no RSS del juez. DP independiente guarda máximo por máscara ocupada, comprimiendo historias con iguales decisiones futuras en vez de enumerar literalmente factoriales permutaciones.

## Soluciones optimizadas

Todas las implementaciones evalúan la misma fórmula. C++ scanf/printf evita iniciar iostream. Java lee los dos pequeños enteros con System.in.read en vez de construir Scanner. Rust compacto usa la entrada del runtime C y búferes de cifras fijos sin conservar entrada decodificada ni String de salida; es una decisión de plataforma del juez, no otro algoritmo. Go y CPython básicos ya cumplen, sin duplicados. La fórmula PyPy más lenta y no admisible se preserva en privado con sus comentarios.

Las parejas de las tablas muestran igual tiempo y menos memoria en C++, menor tiempo y memoria en Java, y menos memoria en Rust. Un solo tic de diferencia en Rust no prueba aceleración fiable. Las mediciones corresponden a los programas completos y entornos indicados.

## Notas por lenguaje

Se aplican los [criterios compartidos](../../RATING_CRITERIA.md), incluidas las muestras pequeñas, el recurso a versiones históricas de la familia, las parejas de medidas y la exención de memoria estrictamente por debajo de 1024 KB. La auditoría guardada admite cada fila optimizada conservada y Go/CPython básicos. Las bases se conservan por legibilidad; su corrección no exige el objetivo rápido.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1725_math.cpp](1725_math.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 396 KB | 11289360 |
| [1725_math.go](1725_math.go) | Go 1.14 x64 | math | O(1) | AC | 0.031 s | 1060 KB | 11289361 |
| [1725_math.java](1725_math.java) | Java 1.8 | math | O(1) | AC | 0.125 s | 1592 KB | 11289365 |
| [1725_math.py](1725_math.py) | Python 3.12 x64 | math | O(1) | AC | 0.062 s | 340 KB | 11289363 |
| [1725_math.rs](1725_math.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.031 s | 244 KB | 11304071 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1725_math_optimized.cpp](1725_math_optimized.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 100 KB | 11304482 |
| [1725_math_optimized.java](1725_math_optimized.java) | Java 1.8 | math | O(1) | AC | 0.093 s | 352 KB | 11304483 |
| [1725_math_optimized.rs](1725_math_optimized.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.015 s | 60 KB | 11325107 |


# 2047. Una secuencia determinada por divisores de sumas prefijas

[Timus 2047](https://acm.timus.ru/problem.aspx?space=1&num=2047) · difficulty 483 · number_theory

Problema popular, preparado por Alexander Ipatov, del Campeonato de Programación Deportiva de los Urales 2015.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Construir n enteros a₁, …, aₙ con 1 ≤ aᵢ ≤ 300 tales que, para cada k de
2 a n, la suma prefija a₁ + … + aₖ tenga exactamente aₖ divisores
positivos distintos. El primer término no tiene condición propia. Los
límites son 1 segundo y 64 MB.

## Entrada

Un entero n, 2 ≤ n ≤ 100 000.

## Salida

Imprimir una secuencia válida con los enteros separados por espacios, o
`Impossible` si no existe.

## Evaluación

Un comprobador verifica la longitud y los límites y cuenta los divisores
de cada suma prefija desde la segunda; se acepta cualquier secuencia
válida, e `Impossible` solo si no existe ninguna.

## Ejemplos

```
5
```

```
2 4 6 6 4
```

Para 2 4 6 6 4, las sumas prefijas restringidas son 6, 12, 18 y 22, con cuatro, seis, seis y cuatro divisores positivos respectivamente. El primer término no tiene condición separada. El programa puede imprimir cualquier otra secuencia válida de cinco términos.

## Solución

Sea `τ(s)` el número de divisores positivos. Si una secuencia de al
menos dos términos termina en suma `s`, su último término está forzado:
`d=τ(s)`. La suma anterior es únicamente `s-d`. Recorrer estas aristas
predecesoras por suma creciente.

Definir `depth[s]` como la longitud máxima de una secuencia válida con
suma `s`. Una secuencia de un término es posible exactamente para
`1≤s≤300`, dando base uno; en otro caso base cero, inaccesible. Si
`d≤300`, `s>d` y `depth[s-d]>0`, considerar también `depth[s-d]+1` y
tomar el máximo.

El límite completo es `M=300n`, porque ninguna secuencia requerida puede
sumar más. Detenerse en la primera profundidad `n`, retroceder `n-1`
aristas guardando los últimos términos forzados y usar la suma restante
como primer término. Invertir el resultado. Si se agota `M` sin alcanzar
la longitud, imprimir `Impossible`.

### Divisores mediante bloques

Cribar los primos hasta `floor(sqrt(M))`. Procesar bloques de `K=65536`
valores. Inicializar cada resto al propio entero y su contador a uno.
Para cada primo `p` con `p²≤right`, visitar sus múltiplos del bloque,
extraer sus `e` factores y multiplicar el contador por `e+1`. Un resto
mayor que uno aporta otro factor dos. Es la fórmula `τ(s)=product(e+1)`.

Guardar los contadores en un historial compacto para reconstruir. Un
predecesor válido está a distancia máxima 300: bastan 301 posiciones
circulares para profundidades, leyendo la anterior antes de sobrescribir
la actual. Saltar las aristas cuyo contador supera 300.

### Corrección

Se extraen todos los primos hasta la raíz del extremo derecho. Un resto
compuesto tendría un factor primo ya extraído, contradicción. El resto
es uno o primo; el producto de exponentes incrementados da el número
exacto de divisores, incluido `τ(1)=1`.

Por inducción en la suma, toda secuencia válida tiene un término inicial
permitido o su último valor es `τ(s)` y su parte anterior termina en el
único predecesor menor. Recíprocamente, añadir ese valor a un predecesor
accesible cumple la condición nueva y conserva las anteriores. El máximo
del paso calcula, por tanto, la longitud máxima exacta. La distancia de
una arista válida está entre uno y 300 y su profundidad sigue disponible
en el anillo.

Antes del primer éxito toda profundidad es menor que `n`; como solo se
añade uno, el primer éxito vale exactamente `n`. Retroceder sigue esas
aristas y reduce la profundidad en uno hasta una base no mayor que 300.
Así todos los términos y prefijos cumplen sus condiciones. Si no hay
éxito hasta `300n`, una respuesta válida contradiría la profundidad
exacta de su suma final. También `Impossible` es correcto, sin suponer
un corte adivinado.

### Complejidad y recorrido real

La cota conservadora es `O(M log M+n)` tiempo y `O(M+K+sqrt(M)+n)`
espacio, con parada anticipada. Si se recorren `B` sumas, el historial
usa `O(B)` y se factoriza como máximo un bloque adicional. La sobrecarga
de primos entre bloques queda acotada por `floor(sqrt(M))≤5477<K`. Se cumple
`τ(s)≤2sqrt(s)≤2sqrt(30000000)<11000`: caben contadores de 16 bits,
incluso short con signo en Java.

Una criba ordinaria independiente obtuvo una cadena válida de 100000
términos con suma final `1568617` y comprobó cada prefijo enumerando
divisores. Sus prefijos certifican existencia para todas las longitudes
permitidas, así que todo primer éxito ocurre como máximo en esa suma. El
programa mantiene el límite completo `300n` y no incorpora ni la cadena
ni su extremo como corte fijo.

## Soluciones optimizadas

Go conserva factorización segmentada y el límite probado completo M=300n. Cada bloque uint16 pasa a ser historia inmutable; la reconstrucción usa bloque y desplazamiento sin copiar un gran slice creciente. Se reutilizan 65536 restos uint32; primos caben en uint16 por sqrt(M)≤5477 y τ(s)<11000. El anillo301 usa profundidades uint32 hasta100000 y la respuesta términos uint16. Se lee el predecesor antes de sobrescribir, sin cambiar la recurrencia. E/S acotada sustituye fmt por término. Espacio O(B+K+sqrt(M)+n), sin testigo incrustado ni corte reducido. Se conservan las bases. C++, Java y Rust reutilizan bases aptas; Python queda cubierto por el archivo optimizado distinto de abajo y conserva la base didáctica.

En la comparación guardada, Python queda cubierto por 2047_number_theory_implementation_optimized.py #11329020 (PyPy 3.10, 0.359 s / 13156 KB), no por la base conservada #11295874 (0.437 s / 11296 KB). Dos rivales exactos PyPy seleccionan el segundo #10975326 (0.375 s / 28652 KB): límites obligatorios 0.43125 s y 32949.80 KB. El optimizado cumple ambos; la base incumple tiempo aunque cumple memoria. Su puesto temporal de familia 3/3 no sustituye la comparación. C++ #11293483 tiene tiempo 3/52 y memoria 7/52; Java #11328339, tiempo 3/23 y memoria 10/23, ambos cumplen diez primeros ordinarios. Rust #11293497 (0.093 s / 5644 KB) tiene un rival exacto Rust 1.75 #11013680 (0.109 s / 12564 KB), límites obligatorios 0.12535 s y 14448.60 KB, ambos cumplidos. Go no tiene rivales actuales y recurre explícitamente a uno Go 1.3: base #11293485 (0.140 s / 15940 KB) y optimizado #11315346 (0.062 s / 4100 KB) tienen tiempo 1/2 y memoria 2/2 y cumplen diez primeros ordinarios. El Go antiguo no crea referencia exacta Go 1.14. Las siete filas usan al menos 1024 KB y requieren ambas métricas. Se mantienen cinco bases sin marcadores de optimización ni copias rápidas idénticas. Rigen los [criterios compartidos](../../RATING_CRITERIA.md).

### Nuevas versiones aceptadas

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

`2047_number_theory_implementation_optimized.py`. Se ejecuta en PyPy y se amplía el historial con bloques completos de contadores, evitando conversiones enteras y máximos por elemento. No cambian la construcción aritmética ni las sumas prefijas. El programa independiente vacía ambos flujos de salida antes de os._exit(0), evitando la limpieza del intérprete tras escribir la respuesta completa. Cambia el cierre del proceso, no el algoritmo matemático; se conserva la versión sencilla.

Accepted #11329020 (PyPy 3.10 x64): **0.359 s / 13156 KB**. Comparación archivada: `2047_number_theory.py` (PyPy 3.10 x64) — 0.437 s / 11296 KB (#11295874).

## Notas por lenguaje

Estas notas describen las implementaciones sencillas.

La condición comienza en `k=2`. Contar divisores positivos distintos, no
factores primos. No extender un predecesor inaccesible. El anillo de 301
posiciones distingue la actual de las 300 posiciones predecesoras
posibles; leer el predecesor antes de escribir la profundidad actual.
Reconstruir requiere el historial de divisores, además del anillo. No
iniciar extracción de factores con cero.

Los cinco puertos usan la misma búsqueda completa segmentada. Java
amplía un historial short primitivo; C++, Go y Rust también guardan 16
bits. Python utiliza `array("H")` y pequeñas listas de bloque y anillo.

La solución en Python se ejecuta con PyPy: con CPython 3.12 supera el
límite de tiempo en la prueba 13 del juez, mientras que con PyPy 3.10 se
acepta en 0.437 s.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2047_number_theory.cpp](2047_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(M log M+n) | AC | 0.078 s | 4972 KB | 11293483 |
| [2047_number_theory.go](2047_number_theory.go) | Go 1.14 x64 | number_theory | O(M log M+n) | AC | 0.140 s | 15940 KB | 11293485 |
| [2047_number_theory.java](2047_number_theory.java) | Java 1.8 | number_theory | O(M log M+n) | AC | 0.171 s | 13488 KB | 11328339 |
| [2047_number_theory.py](2047_number_theory.py) | PyPy 3.10 x64 | number_theory | O(M log M+n) | AC | 0.437 s | 11296 KB | 11295874 |
| [2047_number_theory.rs](2047_number_theory.rs) | Rust 1.75 x64 | number_theory | O(M log M+n) | AC | 0.093 s | 5644 KB | 11293497 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2047_number_theory_optimized.go](2047_number_theory_optimized.go) | Go 1.14 x64 | number_theory | O(M log M + n) | AC | 0.062 s | 4100 KB | 11315346 |
| [2047_number_theory_implementation_optimized.py](2047_number_theory_implementation_optimized.py) | PyPy 3.10 x64 | number_theory, implementation | O(M log M+n) | AC | 0.359 s | 13156 KB | 11329020 |

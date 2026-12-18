# 1960. Palíndromos distintos en cada prefijo

[Timus 1960](https://acm.timus.ru/problem.aspx?space=1&num=1960) · difficulty 434 · strings

Original problem from Ural FU contest. Kontur Cup. Petrozavodsk training camp. Winter 2013 | by Mikhail Rubinchik (prepared by Grigory Nazarov).

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Para cada prefijo no vacío de una palabra, contar sus subcadenas contiguas
palindrómicas distintas y no vacías. Valores iguales cuentan una sola vez
aunque aparezcan repetidamente. Un palíndromo coincide con su reverso.
Límites: 1 s, 64 MB.

## Entrada

Una palabra de n letras inglesas minúsculas, 1≤n≤100000. No hay un entero
de longitud separado.

## Salida

n enteros separados por espacios: respuestas para longitudes 1…n.
No contar el palíndromo vacío, ocurrencias ni longitud máxima.

## Evaluación

Las salidas se comparan token a token.

## Ejemplos

```
aba
```

```
1 2 3
```

## Solución

En el ejemplo, `a` contiene solo `a`; `ab` contiene `a,b`; `aba` añade `aba`. Por eso los conteos son 1,2,3.

### Como máximo uno nuevo

Tras añadir c, toda subcadena nueva termina en c. Sea P el sufijo palíndromo
más largo del nuevo prefijo. Un sufijo palíndromo más corto Q también es
prefijo propio de P, por lo que apareció antes de c. Solo P puede ser nuevo:
cada paso añade cero o un valor distinto, como máximo n en total.

### Árbol palindrómico

Usamos el eertree estándar; véase [Rubinchik–Shur, 2015](https://arxiv.org/abs/1506.04862).
La explicación es autosuficiente. Un nodo real representa un palíndromo
y guarda longitud, enlace a su sufijo palíndromo propio más largo y
transiciones de envoltura Q→cQc. Dos raíces artificiales tienen longitudes
−1 y 0, índices 0 y 1; sus enlaces apuntan a 0. Un nodo de longitud uno
enlaza a la raíz vacía. Interior y letra exterior identifican unívocamente
cada palíndromo, así que tiene una única transición entrante.

last mantiene el sufijo palíndromo más largo antes de añadir. Seguimos
enlaces hasta que el carácter anterior al candidato sea c. En la raíz
de longitud −1 se compara el propio nuevo carácter: siempre se detiene.
El mayor Q extensible da el nuevo máximo sufijo P=cQc. Si existe su
transición c, se reutiliza; si no, se crea longitud |Q|+2.

Un nodo nuevo de longitud uno enlaza a la raíz vacía. En otro caso,
partimos de link[Q], buscamos el siguiente sufijo extensible y seguimos
su transición c ya existente. Es el mayor sufijo palíndromo propio de P.
Ya existía porque también es prefijo propio de P y apareció antes.
Actualizamos last a P e imprimimos nodos_totales−2.

### Corrección y complejidad

Los enlaces enumeran sufijos palíndromos en longitud decreciente: el
primero extensible produce el mayor sufijo nuevo. Interior y letra
identifican su valor; falta de transición equivale a un valor nuevo.
Los demás ya existían por el primer lema. La inducción mantiene exactamente
los palíndromos distintos del prefijo.

Ambas búsquedas tienen trabajo total lineal. Sean ℓ_old,ℓ_new las longitudes
de last antes/después. Un fallo reduce longitud y envolver suma dos:
pasos fallidos ≤ℓ_old−ℓ_new+2, cuyas sumas se cancelan telescópicamente.
Para la segunda, q_old,q_new son longitudes de sufijos propios máximos;
comienza en ≤q_old y termina en q_new−2. La cota q_old−q_new+2 también
se cancela. Sin nodo nuevo no hay segunda búsqueda y q_new≤q_old+2.

Versiones nativas usan transiciones densas de 26 letras: inicialización
y memoria `O(26n)`, ambas `O(n)` con alfabeto fijo. Python usa diccionario
disperso y claves exactas parent*26+letter_code: tiempo esperado `O(n)`,
espacio `O(n)`. Es una codificación inyectiva, no una huella probabilística
de subcadenas. Hay como máximo n+2 nodos.

No contar las raíces, sumar ocurrencias, omitir palíndromos pares ni
suponer un aumento en cada paso: `abca` termina en 3. Comprobar límite
izquierdo antes de indexar; índices negativos de Python leen silenciosamente
otra posición. Enumerar todas las ocurrencias puede ser cuadrático.

## Soluciones optimizadas

La revisión C++ conserva el eertree disperso, enlaces de sufijo y listas de hijos. Un búfer de salida de 16 KB escribe el conteo por prefijo en vez de printf por carácter. Sigue sin almacenar un vector de respuestas; el tiempo O(26n) es lineal para el alfabeto fijo.

Accepted del fuente exacto (G++ 13.2 x64, #11326638: 0.031 s / 2164 KB); base didáctica `1960_strings.cpp`: 0.031 s / 11464 KB. La medición optimizada anterior era 0.046 s / 2160 KB. En la comparación guardada del 20 de noviembre de 2026, el puesto de tiempo es 9/83 y de memoria 1/83. Con los 2164 KB de este envío se exigen ambas métricas y ambas cumplen la regla habitual de los diez primeros; no se aplica la exención de memoria.

La versión didáctica Java conserva el eertree de transiciones densas y solo cambia la sangría. La revalidación del formato tiene su propio Accepted #11327083: 0.14 s / 15240 KB. Estas métricas emparejadas sustituyen la antigua fila Java; el algoritmo no cambia.

Los eertrees C++, Go y Rust mantienen longitudes, enlaces de sufijo y dos raíces, almacenando solo transiciones existentes. Cada palíndromo no vacío tiene un interior y letra envolvente únicos: una sola arista entrante. Su letra y enlace al siguiente hermano viven en el propio hijo; el padre guarda el primer hijo. Buscar una transición recorre como máximo 26 hijos. La prueba de enlaces de sufijo se conserva: O(26n), lineal con este alfabeto. Cada nodo usa cuatro campos de 32 bits y un byte en vez de 26 índices nativos. Identificadores ≤100001, longitudes −1..100000. Se emiten conteos al procesar prefijos, sin vector de respuestas. Se conservan las bases densas. Java reutiliza su base admitida en el conjunto rápido; Python usa el fuente optimizado distinto descrito abajo.

La base aceptada [1960_strings.java](1960_strings.java) también cubre el conjunto rápido sin duplicados: la comparación guardada da puestos compartidos 1/15 en ambas métricas exigidas. Python usa [1960_strings_optimized.py](1960_strings_optimized.py). Según los [criterios comunes](../../RATING_CRITERIA.md), cinco envíos ajenos en Python 3.12 x64 activan la comparación de muestra pequeña del intérprete exacto. La tercera referencia es #11149314 (0,234 s, 36596 KB), con límites de 0,26910 s y 42085,40 KB. El Python sencillo conservado (0,296 s, 23012 KB) supera el límite temporal; el par del optimizado (0,203 s, 20040 KB) cumple ambos. El archivo sencillo sigue siendo didáctico y no necesita optimizarse en rendimiento para conservar ese papel.

### Nuevas versiones aceptadas

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

`1960_strings_optimized.py`. Se mantiene el árbol palindrómico y se separan las transiciones en un diccionario por letra, evitando claves codificadas de nodo/letra. Se reutiliza el número de nodos al registrar cada prefijo. El programa independiente vacía ambos flujos de salida antes de os._exit(0), evitando la limpieza del intérprete tras escribir la respuesta completa. Cambia el cierre del proceso, no el algoritmo matemático; se conserva la versión sencilla.

Accepted #11328678 (Python 3.12 x64): **0.203 s / 20040 KB**. Comparación archivada: `1960_strings.py` (Python 3.12 x64) — 0.296 s / 23012 KB (#11292174).

## Notas por lenguaje

Estas notas describen las implementaciones sencillas.

C++ guarda arrays dentro de nodos. Go 1.14 y Rust 1.75 usan índices enteros
nativos. Java 8 usa un array int plano, sin objetos por nodo. Python usa
bytes y claves enteras dispersas. Rust solo emplea la biblioteca estándar.
Se selecciona CPython mediante pruebas de recursos.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1960_strings.cpp](1960_strings.cpp) | G++ 13.2 x64 | strings | O(n) | AC | 0.031 s | 11464 KB | 11292170 |
| [1960_strings.go](1960_strings.go) | Go 1.14 x64 | strings | O(n) | AC | 0.062 s | 26104 KB | 11292171 |
| [1960_strings.java](1960_strings.java) | Java 1.8 | strings | O(n) | AC | 0.14 s | 15240 KB | 11327083 |
| [1960_strings.py](1960_strings.py) | Python 3.12 x64 | strings | O(n) | AC | 0.296 s | 23012 KB | 11292174 |
| [1960_strings.rs](1960_strings.rs) | Rust 1.75 x64 | strings | O(n) | AC | 0.046 s | 22956 KB | 11292176 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1960_strings_optimized.cpp](1960_strings_optimized.cpp) | G++ 13.2 x64 | strings | O(26n) | AC | 0.031 s | 2164 KB | 11326638 |
| [1960_strings_optimized.go](1960_strings_optimized.go) \* | Go 1.14 x64 | strings | O(26n) | AC | 0.031 s | 2464 KB | 11328325 |
| [1960_strings_optimized.rs](1960_strings_optimized.rs) | Rust 1.75 x64 | strings | O(26n) | AC | 0.031 s | 2292 KB | 11315106 |
| [1960_strings_optimized.py](1960_strings_optimized.py) | Python 3.12 x64 | strings | O(n) | AC | 0.203 s | 20040 KB | 11328678 |

\* Go está aceptado, pero su clasificación numérica es desconocida: no hay envíos ajenos en Go, tampoco con compiladores antiguos. La aprobación cualitativa existente, vinculada al fuente Go optimizado, cubre la posición del lenguaje según los [criterios comunes](../../RATING_CRITERIA.md). El asterisco señala la comparación numérica ausente, no un incumplimiento medido.

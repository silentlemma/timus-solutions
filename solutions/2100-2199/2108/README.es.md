# 2108. Clausura de un conjunto de figuras bajo reglas de deseos

[Timus 2108](https://acm.timus.ru/problem.aspx?space=1&num=2108) · dificultad 461 · bitmask

Problema original de Kirill Borozdin, del Campeonato Juvenil de la UrFU 2016.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Hay n figuras de colección. Cada uno de los m deseos dice: en cuanto se
tienen todas las figuras de un conjunto A, también se quieren todas las
de un conjunto B. A partir de las figuras ya obtenidas, hallar el menor
conjunto que satisface todos los deseos, es decir, el que se alcanza
cumpliendo deseos hasta que no se quiere nada nuevo. Los límites son 0.9
segundos y 64 MB.

## Entrada

Primera línea enteros n,m,1 ≤ n ≤ 1000,0 ≤ m ≤ 4000. Siguientes m líneas: dos conjuntos A,B separados por espacio; última línea conjunto inicial. Cada conjunto tiene EXACTAMENTE n caracteres 0/1. Figuras numeradas 1..n de IZQUIERDA a DERECHA: carácter i=1 equivale a pertenencia,0 ausencia. Vacío es cadena de ceros, no campo omitido. Salida incluye figuras iniciales y compradas, no solo compras.

## Salida

El conjunto final con el mismo formato.

## Evaluación

Comparación local exacta: run_tests.same compara textos COMPLETOS tras rstrip(). Solo ignora blanco al final de toda salida. Espacios iniciales/interiores, orden inverso, salida extra y ceros iniciales omitidos importan. Imprimir exactamente n bits en orden de entrada, sin tolerancia numérica.

## Ejemplos

### Ejemplo 1

Entrada:

```
7 6
0000000 0010000
0010000 0000100
1000100 0101000
0000010 0000001
0000001 0000010
0101000 0000000
1000000
```

Salida:

```
1111100
```

## Solución

Un conjunto que satisface todos los deseos y contiene las figuras
obtenidas tiene que contener cada figura a la que lleva alguna cadena de
deseos, y el conjunto de exactamente esas figuras satisface todos los
deseos. Así que se repiten pasadas sobre los deseos: un deseo cuyo A está
dentro del conjunto obtenido añade B. Una pasada que no añade nada
termina el proceso, y cualquier otra añade al menos una figura, así que
hay a lo sumo n + 1 pasadas.

Sea Q=ceil(n/64). Prueba/unión toma hasta Q operaciones de palabra, no n/64 sin redondear. Con I bytes, pasadas C++/Go/Java/Rust tienen cota total O(I+n+(n+1)*m*Q), incluida lectura/salida con m=0. Cada pasada productiva añade figura y hay una final. C++/Go/Rust sencillos saltan reglas disparadas; Java puede repetir habilitadas, misma cota. Bitsets/marcas/filas/salida ocupan O(m*Q+m+n); Go/Rust sencillos además O(I) entrada completa. C++ guarda un token; Java lector fijo 65536 bytes. Esto no describe árbol Python.

Ejemplo propio:figura inicial 1 y premisa vacía dan 3;3 da 5;tener 1 y 5 da 2 y 4. Ciclo 6→7→6 sin semilla no se activa; última regla tiene resultado vacío. Mínimo final 1..5:1111100.

## Soluciones optimizadas

Revisiones Accepted solo de formato: `2108_bitmask.py` #11327499. Cada fila usa esa revisión exacta y su propio par tiempo/memoria; no se atribuye una mejora de rendimiento al formato.

`2108_graphs_bitmask.cpp`. Conserva bitsets de reglas por premisa, contadores y cola que incorpora cada figura una sola vez. Solo crece a 64 KiB el búfer de entrada C++, reduciendo recargas en cadenas densas; cierre y arreglos acotados no cambian. Premisas vacías se disparan tras leer todas las reglas. Tiempo con entrada O(nm+n+m), matrices O(n ceil(m/64)+m ceil(n/64)) palabras, más contadores y cola. Intercambia memoria por menos recargas, sin nuevo algoritmo.

Accepted exacto G++ 13.2 x64 #11326657: 0.062 s / 1140 KB. Comparación guardada del 2026-11-20: tiempo 5/46, memoria 3/46; ambas metas de diez primeros cumplidas, sin asterisco. Desde 1024 KB exige tiempo y memoria; ambos puestos cumplen. Ejecución optimizada anterior #11315229: 0.093 s / 1080 KB. Son pares independientes; la memoria registrada nueva es mayor. El C++ didáctico conservado tiene su propio Accepted actual #11294887: 0.046 s / 1808 KB, sin cambiar su algoritmo.

C++, Go y Rust transponen las premisas en bitsets de reglas por figura y guardan cuántas premisas faltan por regla. Cada figura nueva entra una vez en la cola; al procesarla se decrementan sus reglas. Un contador cero dispara la regla una vez y añade consecuencias aún desconocidas. Las premisas vacías se disparan tras leer la entrada. Solo reglas habilitadas añaden figuras y todas se han disparado al terminar: se obtiene el cierre mínimo sin pasadas completas repetidas. Tiempo con lectura O(nm+n+m), almacenamiento O(n⌈m/64⌉+m⌈n/64⌉+n+m). Las dos matrices máximas ocupan 1016000 bytes. Go/C++ usan arreglos máximos acotados; Rust dimensiona vectores y usa E/S acotada del C runtime sin retener la entrada. Se conservan las bases; Java/Python reutilizan las admitidas.

El envío aceptado en Go 1.14 x64 tarda 0.125 s frente a 0.062 s de la base y usa 1 284 KB frente a 18712 KB.

[Criterios comunes](../../RATING_CRITERIA.md): top 10 O top 15% ordinario, empates comparten puesto y porcentaje redondea arriba.1–10 rivales del compilador EXACTO SUSTITUYEN puestos por referencia 1/2/3,margen 15% y mínimo un tic. Nuestra memoria<1024 KB exime memoria; si no, ambas. Todas filas aquí≥1024 KB, AMBAS. Excluir autor propio y tiempos externos bajo 0.015 s ANTES de cohorte; elevar solo propios menores. Sin primer puesto separado, mejora 30% ni corteID/fecha. Python tiene 2 rivales EXACTOS CPython 3.12:SEGUNDO#10672334 a 0.546 s/25792 KB da topes 0.62790 s/29660.80 KB; fuente exacta intacta 0.187 s/17428 KB pasa AMBAS,se elimina estrella simple y pie inútil. Java base tiempo 1/21,memoria 1/21 cumple; sin copias idénticas optimizadas. C++ rápido 5/46,3/46 cumple,base 3/46,25/46 falla memoria y queda didáctica. Go EXACTOS 2:SEGUNDO#10234302 a 0.140 s/19256 KB fija 0.1610 s/22144.40 KB;base 0.062 s/18712 KB y rápido 0.125 s/1284 KB pasan AMBAS. Rust sin rivales exactos/actuales 1.75 pero DOS antiguos 1.25/1.45:fallback explícito todas versiones usa puestos ORDINARIOS,no excepción escasa exacta. Base 1/3 tiempo,3/3 memoria y rápida 1/3,1/3 pasan AMBAS top 10; sin aprobación cualitativa.

Para gráficos rápidos R=ceil(m/64),matrices lógicas n*R+m*Q palabras más O(n+m)contadores/cola. Rust asigna dimensiones reales;C++/Go reservan arrays MÁXIMOS aun entrada pequeña:dos matrices siempre 1016000 bytes,capacidades 1000/4000,no menor expresión lógica. Entrada C++65536 bytes/GoRust 8192. Faltantes≤1000/índices≤999 caben uint 16/u 16;cada figura entra una vez/regla dispara una vez,incluidas vacías tras lectura. Inicialización/entrada/dependencias/uniones/salida suman O(I+n*m+n+m),también m=0/palabras finales parciales,bits altos de relleno cero. Cotas algorítmicas/almacenamiento,no promesa de aceleración repetible por una medición.

## Notas por lenguaje

Estas notas describen las implementaciones sencillas.

La solución en Python traspone el problema, porque las pasadas son
demasiado lentas allí cuando una cadena de deseos aparece en orden
inverso. Para cada figura construye el conjunto de deseos que la
necesitan como un único entero grande (una columna de la matriz de
cadenas A). Un árbol de segmentos sobre las figuras guarda la unión de
esos conjuntos sobre las figuras que aún faltan, que es exactamente el
conjunto de deseos todavía no activados. Cada ronda cumple todos los
deseos recién activados y pone a cero las hojas de las figuras recién
obtenidas. Cada deseo se cumple como máximo una vez y la hoja de cada
figura se pone a cero como máximo una vez.

Derivación de dígitos siguiente para entrada canónica; añadir bytes reales I con blanco arbitrario.

Sea w el número de bits por dígito de un entero de Python,
N = ceil(n / w), M = ceil(m / w) y L = 1 + ceil(log2 n). Para m > 0,
el tiempo es O(nm + (nL + m)M + nN): leer y trasponer cuesta O(nm),
actualizar el árbol y comprobar la activación cuesta O(nLM), enumerar
los deseos activados cuesta O(mM) y enumerar las figuras nuevas cuesta
O(nN). Unir los resultados cuesta O(mN), ya incluido en O(nm).
Para m = 0, el tiempo es O(n).

Con definiciones de dígitos Python siguientes, tiempo total m>0 es O(I+n+(n*L+m)*M+n*N); espacio O(I+n*M+m*N+n+m) dígitos/objetos/bytes,incluye tokens completos,texto transpuesto,columnas needs,árbol OR,máscaras. m=0 devuelve cadena inicial con O(I+n) tiempo/espacio. Contar ancho de enteros grandes: operaciones por bit pueden recorrer muchos dígitos; advertencia de resultados vacíos se conserva.

Trampa (prueba 15, resultados vacíos): un deseo que no añade nada aún
debe procesarse. Enumerar bits activos en Python no cuesta tiempo
constante por bit: `mask & -mask` y `mask ^= low` recorren los dígitos
del entero. Con n = 1 y m = 4000 deseos A = B = 0, la respuesta sigue
siendo 0, pero enumerar los deseos activados requiere Θ(m² / w)
operaciones sobre dígitos. Por eso, la cota O(n^2 m / 64) de las pasadas
repetidas no describe la solución en Python.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2108_bitmask.cpp](2108_bitmask.cpp) | G++ 13.2 x64 | bitmask | O(I+n+(n+1)*m*Q) time; O(m*Q+m+n) space | AC | 0.046 s | 1808 KB | 11294887 |
| [2108_bitmask.go](2108_bitmask.go) | Go 1.14 x64 | bitmask | O(I+n+(n+1)*m*Q) time; O(I+m*Q+m+n) space | AC | 0.062 s | 18712 KB | 11294892 |
| [2108_bitmask.java](2108_bitmask.java) | Java 1.8 | bitmask | O(I+n+(n+1)*m*Q) time; O(m*Q+m+n) space | AC | 0.234 s | 1792 KB | 11294899 |
| [2108_bitmask.py](2108_bitmask.py) | Python 3.12 x64 | bitmask | m=0: O(I+n); else O(I+n+(n*L+m)*M+n*N) time; O(I+n*M+m*N+n+m) space | AC | 0.187 s | 17428 KB | 11327499 |
| [2108_bitmask.rs](2108_bitmask.rs) | Rust 1.75 x64 | bitmask | O(I+n+(n+1)*m*Q) time; O(I+m*Q+m+n) space | AC | 0.062 s | 9312 KB | 11294901 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2108_graphs_bitmask.cpp](2108_graphs_bitmask.cpp) | G++ 13.2 x64 | graphs, bitmask | O(I+n*m+n+m) time; fixed maximum arrays | AC | 0.062 s | 1140 KB | 11326657 |
| [2108_graphs_bitmask.go](2108_graphs_bitmask.go) | Go 1.14 x64 | graphs, bitmask | O(I+n*m+n+m) time; fixed maximum arrays | AC | 0.125 s | 1284 KB | 11315237 |
| [2108_graphs_bitmask.rs](2108_graphs_bitmask.rs) | Rust 1.75 x64 | graphs, bitmask | O(I+n*m+n+m) time; O(n*R+m*Q+n+m) space | AC | 0.046 s | 1072 KB | 11315242 |

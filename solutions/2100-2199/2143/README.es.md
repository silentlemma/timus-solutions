# 2143. Sentar a un grupo sin que dos miembros queden juntos

[Timus 2143](https://acm.timus.ru/problem.aspx?space=1&num=2143) · dificultad 665 · dp, bitmask

Problema original de Alexey Kungurtsev, del Concurso de Programación por Equipos de los Urales 2019.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un avión tiene n filas de asientos A B C | D E F con un pasillo en medio,
y algunos asientos están ocupados. Dos asientos son vecinos si están al
mismo lado del pasillo y tanto sus filas como sus letras difieren a lo
sumo en uno. Sentar a un grupo de k personas en asientos libres de modo
que no haya dos vecinos, o indicar que es imposible. Se acepta cualquier
reparto válido. Los límites son 0.5 segundos y 256 MB.

## Entrada

Primera línea:enteros n,k con 1≤n≤100 y 1≤k≤6 n. Siguen n líneas de EXACTAMENTE nueve caracteres:tres asientos A,B,C, el pasillo literal |_| y tres asientos D,E,F. Punto libre, asterisco ocupado. Hay al menos k libres, sin garantizar que k sean mutuamente no vecinos.

## Salida

Si es imposible, imprimir PORAZHENIE en una única línea. Si no, POBEDA en la primera y EXACTAMENTE k líneas siguientes, un identificador por línea en cualquier orden. Identificador:fila 1..n empezando en 1 seguida inmediatamente de mayúscula A..F, por ejemplo 1A. Cualquier elección válida sirve.

## Evaluación

El checker.py local divide la salida en tokens, compara el veredicto con el guardado/de referencia y exige exactamente k asientos libres, distintos y no vecinos al ganar; ningún token extra tras perder. Permite elecciones y órdenes distintos. Su protocolo de espacios es más permisivo que el formato original de un asiento por línea descrito arriba. El checker no prueba imposibilidad:los veredictos guardados/de referencia necesitan validación independiente. Sin tolerancia flotante.

## Ejemplos

### Ejemplo 1

Entrada:

```
3 2
.**|_|***
**.|_|*.*
***|_|***
```

Salida:

```
POBEDA
1A
2C
```

### Ejemplo 2

Entrada:

```
1 3
...|_|***
```

Salida:

```
PORAZHENIE
```

## Solución

Los dos lados del pasillo nunca se tocan, así que cada lado es una
cuadrícula n × 3 aparte donde la vecindad es el movimiento del rey.
Cualquier subconjunto de un reparto válido es válido, así que basta con
hallar el mayor reparto válido de cada lado y comprobar que juntos
tienen al menos k asientos.

En un lado, los asientos de una fila forman una máscara de 3 bits. Una
máscara se permite en una fila si solo usa asientos libres y no tiene
dos bits vecinos, y dos máscaras encajan en filas consecutivas si ningún
bit de una está en la misma columna o en una vecina de un bit de la
otra: (m | m << 1 | m >> 1) & m′ = 0. Una DP sobre las filas y la máscara
de la última fila guarda el mayor número de personas y la máscara
anterior, así que el mejor reparto se reconstruye desde la última fila.
Hay 8 máscaras, así que el trabajo es O(64 n).

En el segundo ejemplo los tres asientos libres 1A, 1B y 1C admiten a lo
sumo dos personas, 1A y 1C, así que no se puede sentar a tres.

I son bytes de entrada, k≤6 n. Tiempo completo O(I+n) con n≤100, pues la fila tiene hasta tres dígitos. La DP sencilla examina hasta 8×8 pares por fila y lado, optimizada hasta 5×5. Tablas básicas de puntuación Y predecesor ocupan O(8 n) palabras; reconstrucción, filas y lista de cadenas de asientos añaden O(n+k). Solo las puntuaciones rodantes son O(1); predecesores necesitan 5 n bytes por lado:el programa optimizado completo NO tiene espacio constante.

C++/Go optimizados reservan matrices para MAX_ROWS=100 fijo, incluyendo 5×100 bytes de predecesores reutilizados entre lados; al crecer esa cota, O(MAX_ROWS), no O(1) independiente de la cota. Java/Rust/Python reservan según n real. Python de lectura completa y ambos Rust retienen además O(I) entrada:total O(I+n+k); versiones dinámicas de flujo O(n+k). Búferes fijos y salida se cuentan abajo. Diez fuentes, comentarios y cinco sencillas permanecen iguales.

## Soluciones optimizadas

Las versiones optimizadas guardan las puntuaciones de una sola fila. Cada lado admite cinco máscaras y se usa un byte por máscara y fila para reconstruir la asignación.

El envío 11317658 en C++ tardó 0.015 s y usó 120 KB. La versión sencilla tardó 0.015 s y usó 396 KB.

El envío 11317670 en Python tardó 0.078 s y usó 716 KB. La versión sencilla tardó 0.078 s y usó 808 KB.

**Envíos de las versiones sencillas en Timus**

G++ 13.2 x64 №11321394 · Java 1.8 №11321629 · Python 3.12 x64 №11321450 · Rust 1.75 x64 №11321543 · Go 1.14 x64 №11322325.

El envío 11322363 en Java tardó 0.125 s y usó 520 KB. La versión sencilla tardó 0.125 s y usó 1752 KB.

El envío 11322373 en Go tardó 0.031 s y usó 316 KB. La versión sencilla tardó 0.031 s y usó 1168 KB.

Rust 1.75 x64, envío 11317691. Tiempo 0,046 → 0,015 s, memoria 252 → 232 KB.

Java sencillo usa Scanner, tablas enteras completas de 8 estados y lista de cadenas. Optimizado usa BufferedReader/StringTokenizer, dos matrices de 5 puntuaciones,5 n BYTES de predecesores, dos matrices de bytes de máscaras y StringBuilder para primeros k asientos. Python básico mantiene listas completas de 8 estados; optimizado precalcula compatibilidad fija, guarda predecesores y máscaras elegidas en bytearray y lee open(0).read().split(). Retiene toda la entrada, sin lectura de flujo.

Go optimizado usa syscall.Read/Write, búfer de entrada recargable 1024 bytes, reintentos EINTR y escrituras parciales según código inspeccionado; reserva 3007 bytes de salida:600 etiquetas de hasta 5 bytes más POBEDA y salto. C++ optimizado lee filas de 9 caracteres con scanf, usa matrices fijas e imprime directamente las etiquetas necesarias. Rust optimizado conserva String de entrada, dos vectores de máscaras byte,5 estados rodantes y predecesores byte, imprime directamente; base Rust conserva tablas de 8 estados y cadenas formateadas. Empates u orden de recorrido distintos son válidos:todo subconjunto de k de un máximo independiente también sirve.

## Notas por lenguaje

Aplicar los [criterios compartidos](../../RATING_CRITERIA.md):top 10 O top 15% ordinario para todas las familias, empates compartidos y porcentajes redondeados arriba. Con 1–10 rivales del compilador EXACTO, referencia 1/2/3,15% y al menos un tick mostrado SUSTITUYEN puestos. Memoria NUESTRA<1024 KB omite memoria; si no, AMBAS. Excluir nuestro autor y tiempos ajenos menores de 0.015 s ANTES de elegir cohorte; suelo solo para nuestros tiempos menores. Sin regla aparte de primer puesto,30% de mejora,ID/fecha o muestra vacía.

C++ base 396 KB y optimizado 120 KB cumplen tiempo 1/46. Go tiene UN rival exacto 1.14,#10539115,0.046 s/1124 KB, límites 0.062 s/1292.60 KB:base 0.031 s/1168 KB cumple AMBAS; optimizado 316 KB solo tiempo. Java tiene CINCO rivales exactos 1.8, TERCERO#9877936,0.140 s/2016 KB, límites 0.1610 s/2318.40 KB:base 0.125 s/1752 KB cumple AMBAS, optimizado 520 KB solo tiempo. Python tiene SIETE rivales CPython 3.12 exactos, TERCERO#11167062,0.093 s/1152 KB da 0.109 s; ambas filas 0.078 s a 808/716 KB cumplen solo tiempo. Las bases de estas cuatro familias ya cubren el conjunto rápido; se preservan optimizados distintos sin duplicar básicos.

Rust no tiene NINGÚN envío ajeno ni en compiladores antiguos:clasificación numérica DESCONOCIDA, no fallo demostrado ni primer puesto inventado. Optimizado elegido tiene Accepted exacto#11317691,0.015 s/232 KB y aprobación cualitativa del algoritmo vinculada al código frente a C++ optimizado Accepted#11317658. El contrato completo actual se revalida individualmente en el registro privado. Su estrella existente representa comparación numérica pendiente, sin afirmar incumplimiento de umbral conocido. Base Rust 0.046 s/252 KB conservada. Pares de mediciones e IDs de tablas permanecen; tiempos observados solos no prueban aceleración causal.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [2143_dp_bitmask.cpp](2143_dp_bitmask.cpp) | G++ 13.2 x64 | dp, bitmask | O(I+n) | AC | 0.015 s | 396 KB | 11321394 |
| [2143_dp_bitmask.go](2143_dp_bitmask.go) | Go 1.14 x64 | dp, bitmask | O(I+n) | AC | 0.031 s | 1168 KB | 11322325 |
| [2143_dp_bitmask.java](2143_dp_bitmask.java) | Java 1.8 | dp, bitmask | O(I+n) | AC | 0.125 s | 1752 KB | 11321629 |
| [2143_dp_bitmask.py](2143_dp_bitmask.py) | Python 3.12 x64 | dp, bitmask | O(I+n) | AC | 0.078 s | 808 KB | 11321450 |
| [2143_dp_bitmask.rs](2143_dp_bitmask.rs) | Rust 1.75 x64 | dp, bitmask | O(I+n) | AC | 0.046 s | 252 KB | 11321543 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [2143_dp_bitmask_optimized.cpp](2143_dp_bitmask_optimized.cpp) | G++ 13.2 x64 | dp, bitmask | O(I+n) | AC | 0.015 s | 120 KB | 11317658 |
| [2143_dp_bitmask_optimized.py](2143_dp_bitmask_optimized.py) | Python 3.12 x64 | dp, bitmask | O(I+n) | AC | 0.078 s | 716 KB | 11317670 |
| [2143_dp_bitmask_optimized.java](2143_dp_bitmask_optimized.java) | Java 1.8 | dp, bitmask | O(I+n) | AC | 0.125 s | 520 KB | 11322363 |
| [2143_dp_bitmask_optimized.go](2143_dp_bitmask_optimized.go) | Go 1.14 x64 | dp, bitmask | O(I+n) | AC | 0.031 s | 316 KB | 11322373 |
| [2143_dp_bitmask_optimized.rs](2143_dp_bitmask_optimized.rs) \* | Rust 1.75 x64 | dp, bitmask | O(I+n) | AC | 0.015 s | 232 KB | 11317691 |

\* Rust no tiene muestra ajena:objetivo numérico desconocido. El optimizado tiene aprobación cualitativa vinculada al código; se conserva la marca sin afirmar fallo numérico.

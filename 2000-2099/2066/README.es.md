# 2066. El menor valor con tres números

[Timus 2066](https://acm.timus.ru/problem.aspx?space=1&num=2066) · dificultad 28 · bruteforce

Problema original de Kirill Borozdin, del Concurso Regional por Equipos de Programación de los Urales 2015.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Accepted actuales verificados.** Estos archivos revisados tienen Accepted propios con fuentes cotejadas: `2066_math.py` — #11334957, 0.125 s / 212 KB; `2066_math.rs` — #11334939, 0.031 s / 156 KB. Las tablas toman tiempo y memoria de una sola entrega indicada. Las comparaciones y posiciones marcadas como históricas se refieren a entregas anteriores y no sustituyen las tablas actuales. Se conservan las versiones básicas legibles.

**Comprobación de ranking actual con tablas guardadas.** Familias cubiertas: cpp, go, java, python, rust. Por debajo de 1024 KB se omite memoria; desde 1024 KB se comprueban ambas métricas. Se conservan las bases didácticas aunque sean lentas si otro archivo cubre el lenguaje.

## Tarea

Tres enteros no negativos pueden escribirse en cualquier orden con uno
de los signos +, − o × entre cada dos vecinos; la multiplicación va
primero y no hay paréntesis ni menos unario. Hallar el menor valor
posible de una expresión así. Los límites son 1 segundo y 64 MB.

## Entrada

Los números a ≤ b ≤ c, 0 ≤ a, cada uno en su línea, c ≤ 100.

## Salida

El menor valor.

## Evaluación

Las salidas se comparan token a token.

## Ejemplos

### Ejemplo 1

Entrada:

```
2
4
7
```

Salida:

```
-26
```

## Solución

Hay como máximo 6 órdenes y 9 pares de signos, así que los programas prueban
hasta 54 expresiones. Se evalúa x op₁ y op₂ z con la precedencia usual: si
solo el segundo signo es ×, primero se calcula y × z; si no, se va de
izquierda a derecha.

La búsqueda siempre termina con la misma forma: el menor número menos el
mayor de b + c y b × c, es decir, a − max(b + c, b × c). Restar al menor
número tanto como sea posible es lo mejor, y b + c supera a b × c solo
cuando uno de ellos es 0 o 1. Comprobar las 176 851 entradas confirma la
fórmula, pero la búsqueda directa no necesita ninguna demostración.

En el ejemplo propio 2-4*7=-26, frente a 2-4-7=-9; gana el candidato con producto.

## Soluciones optimizadas

La solución optimizada en Java analiza los números byte a byte desde
`System.in` en lugar de usar `Scanner`: 0.093 s en lugar de 0.140 s y
400 KB en lugar de 1584 KB.

`2066_math.py`. Sustituye la enumeración de permutaciones y operadores por dos expresiones. Para a<=b<=c no negativos, el mínimo aditivo es a-b-c. Si se resta un producto, conviene incluir los dos mayores, dando a-b*c; productos positivos y otras posiciones mixtas no mejoran a ambos candidatos. Devuelve el mínimo. El nombre math distingue esta prueba de la fuerza bruta didáctica conservada. Tiempo y espacio O(1). El programa independiente para el juez vacía stdout antes de os._exit(0), omitiendo la finalización normal del intérprete. Su propio Accepted acredita la mejora de memoria. El cambio de salida por sí solo no mejora la complejidad asintótica y su beneficio de ejecución no se garantiza en otras plataformas. La versión sencilla no cambia.

**Mediciones históricas.** Frente a `2066_bruteforce.py`: tiempo 0.078 s → 0.14 s; memoria 532 KB → 208 KB.

### Nuevas versiones aceptadas

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

`2066_math.rs`. En lugar de enumerar seis órdenes y nueve pares de operadores como Rust sencillo, devuelve min(a-b-c,a-b*c) para la entrada no negativa ya ordenada. Sin producto, restar ambos mayores es mínimo. Restar un producto se minimiza con a-b*c: cambiar el primer a por b aumenta (b-a)(1+c), y análogamente para c. Un producto no negativo menos un operando es al menos -c, mientras a-b-c<=-c; las expresiones con términos no negativos tampoco mejoran ambos candidatos. Así se cubren todos los signos. Conserva read_to_end y todos los I bytes; convierte directamente dígitos de slices prestados, frente a String/análisis general/Vec numérico de la base. Formatea un solo resultado firmado en 64 bytes de pila y usa write_all bloqueado, frente a println. Con #![no_main], la entrada C invoca el solucionador, vacía Rust stdout y devuelve 0. Aritmética O(1); lectura y retención de texto arbitrario O(I), aunque tres números canónicos tienen tamaño acotado. Las parejas .046 s/224 KB y .031 s/152 KB siguen separadas. Un tick no aísla los efectos de fórmula, I/O o entrada ni prueba aceleración causal.

**Mediciones históricas.** Accepted #11328943 (Rust 1.75 x64): **0.031 s / 152 KB**. Comparación archivada: `2066_bruteforce.rs` (Rust 1.75 x64) — 0.046 s / 224 KB (#11303808).

## Notas por lenguaje

La comparación del 18 de noviembre de 2026 es histórica, sin corte ID/fecha. Los [criterios comunes](../../RATING_CRITERIA.md) actuales exigen diez primeros O 15% superior en todas las métricas requeridas y familias. Bajo 1024 KB solo tiempo; desde 1024 KB ambas. Con 1–10 rivales del compilador exacto se sustituyen puestos por referencia min(3,count), margen 15% y al menos un tick mostrado para tiempo; se toma el mayor límite, no su suma. Se excluyen tiempos AJENOS inferiores a 0.015 s antes del grupo; solo NUESTRO tiempo se limita inferiormente a 0.015 s. Compiladores actuales primero; si hace falta se registra recurso al mismo lenguaje histórico. Primer puesto separado y mejoras 30% ya no son admisión. Se conservan parejas históricas.

**Mediciones históricas.** `2066_math.py`: puesto de tiempo 330/341 y de memoria 3/341 en esta muestra comparable.

**Mediciones históricas.** Cobertura guardada de entonces: C++176 KB cumple tiempo 1/636. Go 1080 KB cumple TOP DIEZ con tiempo 5/17 y memoria 10/17, no 15%. Java optimizado 400 KB cumple tiempo 7/849; la base didáctica falla. CPython base 532 KB cumple tiempo 5/341; PyPy math 208 KB falla tiempo 330/341 y conserva su marcador pese a memoria 3/341. Cuatro rivales EXACTOS Rust 1.75 eligen el TERCERO #11187906 (.031 s/472 KB), límite efectivo.046 s: un tick supera el relativo.03565. Ambos Rust usan menos de 1024 KB y cumplen solo por tiempo este reemplazo; puestos ordinarios 4/5 y 3/5 no son admisión alternativa. Se reutilizan bases adecuadas sin copias y se conservan todas las sencillas.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [2066_bruteforce.cpp](2066_bruteforce.cpp) | G++ 13.2 x64 | bruteforce | O(1) | AC | 0.015 s | 176 KB | 11303806 |
| [2066_bruteforce.go](2066_bruteforce.go) | Go 1.14 x64 | bruteforce | O(1) | AC | 0.031 s | 1080 KB | 11294375 |
| [2066_bruteforce.java](2066_bruteforce.java) | Java 1.8 | bruteforce | O(1) | AC | 0.140 s | 1584 KB | 11303807 |
| [2066_bruteforce.py](2066_bruteforce.py) | Python 3.12 x64 | bruteforce | O(1) | AC | 0.078 s | 532 KB | 11294380 |
| [2066_bruteforce.rs](2066_bruteforce.rs) | Rust 1.75 x64 | bruteforce | O(1) | AC | 0.046 s | 224 KB | 11303808 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [2066_bruteforce_optimized.java](2066_bruteforce_optimized.java) | Java 1.8 | bruteforce | O(1) | AC | 0.093 s | 400 KB | 11303798 |
| [2066_math.py](2066_math.py) \* | PyPy 3.10 x64 | math | O(1) | AC | 0.125 s | 212 KB | 11334957 |
| [2066_math.rs](2066_math.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.031 s | 156 KB | 11334939 |

\* Accepted; aún no se alcanza el objetivo de [RATING_CRITERIA.md](../../RATING_CRITERIA.md). Esta versión puede optimizarse más.

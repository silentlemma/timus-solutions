# 1577. Correo electrónico

[Timus 1577](https://acm.timus.ru/problem.aspx?space=1&num=1577) · dificultad 469 · dp

Problema original de Igor Chevdar, del USU Junior Contest (XIV Campeonato Abierto por Equipos de Programación para Escolares de la Región de Sverdlovsk), octubre de 2007.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Verificación actual del código fuente.** Las tablas actuales vinculan los archivos revisados con envíos Accepted cuyo código está verificado. Las notas anteriores sobre envíos pendientes o filas históricas describen el estado previo al reenvío; sus afirmaciones de espera de Accepted quedan sustituidas por esta verificación. El tiempo y la memoria de cada fila actual proceden de su único envío indicado. Las versiones sencillas separadas se conservan por claridad y no son objetivos de optimización.

## Tarea

Dadas dos cadenas no vacías a y b de letras latinas minúsculas, longitud 1…2000 cada una, cuente las cadenas distintas más cortas que contienen ambas como subsecuencias. Una subsecuencia conserva el orden y permite omitir caracteres. Se cuentan cadenas con independencia de sus embeddings, módulo 10⁹+7.

Tiempo: 1 segundo. Memoria: 64 MB.

## Entrada

Dos contraseñas no vacías de letras latinas minúsculas, una por línea, con 1 ≤ |a|,|b| ≤ 2000.

## Salida

El número de cadenas comunes más cortas módulo 10⁹ + 7.

## Evaluación

Las pruebas comparan toda la salida quitando solo blancos finales. Emita un residuo entero decimal. Blancos iniciales, texto interno y tokens extra son significativos.

## Ejemplos

### Ejemplo 1

Entrada:

```
a
aa
```

Salida:

```
1
```

### Ejemplo 2

Entrada:

```
ab
ba
```

Salida:

```
2
```

## Solución

Son las supersecuencias comunes más cortas de las contraseñas a y b.
Para los sufijos a[i:] y b[j:] se guardan su menor longitud L(i, j) y el
número C(i, j) de cadenas distintas de esa longitud. Si a[i] = b[j],
toda cadena así empieza por esa letra, y el resto es una de las más
cortas para a[i+1:] y b[j+1:]. Si no, empieza por a[i] o por b[j], y el
resto es una de las más cortas para a[i+1:], b[j:] o para a[i:],
b[j+1:]. Las cadenas con primera letra distinta son distintas, así que
los números de las ramas que alcanzan la menor longitud simplemente se
suman; nada se cuenta dos veces.

Cuando un sufijo está vacío, la única respuesta es el otro sufijo. Las
filas se rellenan desde el final de las contraseñas hacia atrás, y la
fila i solo necesita la fila i + 1, así que bastan dos filas.
`O(|a|·|b|)`, unos 4·10⁶ pasos. Los resultados se contrastaron con
enumerar todas las cadenas de la menor longitud en 250 pares aleatorios
de contraseñas cortas.

Detalles a tener en cuenta:

- distintos embeddings pueden describir una cadena mínima: `a` y `aa` solo dan `aa`, con dos posiciones para la `a` corta (ejemplo 1); se cuentan cadenas, no alineamientos;
- contraseñas sin letras comunes dan todos los intercalados,
  C(|a| + |b|, |a|), lo que necesita el módulo (prueba gen 4);
- la fila Python conservada registra su Accepted PyPy 3.10 #11287869 con 0.218 s / 8184 KB; el intérprete permanece ligado a ese par.

Sean n=|a| y m=|b|. Los docentes guardan dos filas de longitud/conteo, cuatro arrays en total: O(m) de DP, no O(nm). Contraseñas ocupan O(n+m) y leer todo añade O(I) bytes. La anchura corresponde a la segunda contraseña, sin elegir automáticamente la corta. Go in situ conserva una fila uint16 de longitudes y una uint32 de cuentas con diagonal; sus arrays reservan 2001 celdas y cada contraseña 2000 bytes. Longitud máxima 4000 cabe en uint16; sumar dos residuos da como máximo 2·(MOD−1)<2³². Ambos mantienen O(nm)trabajo; capacidad máxima fija y cota conceptual por fila se distinguen.

## Soluciones optimizadas

Go sobrescribe una fila DP en vez de mantener cuatro arreglos para dos filas de longitudes y conteos. Antes de modificar una celda guarda sus valores anteriores en dos escalares, que serán la diagonal inferior derecha de la columna siguiente. La recurrencia usa esa diagonal, la celda antigua inferior y la derecha ya actualizada. Las longitudes no superan 4000 y caben en uint16. Los conteos reducidos caben en uint32; sumar dos da menos del doble del módulo y basta una resta condicional sin desbordamiento. Los dos arreglos fijos reservan 2001 elementos cada uno. El tiempo sigue siendo O(|a|·|b|). La E/S por manejadores estándar evita el arranque de fmt/os. Se conservan todas las bases, incluida la versión PyPy aceptada.

C++, Java, PyPy y Rust sencillos sin cambios cumplen criterios comunes. C++/Java/Rust usan menos de 1024 KB y se evalúan solo por tiempo; PyPy por tiempo y memoria. Se reutilizan archivos sin copias idénticas. Go sencillo tiene Accepted exacto #11287865 y la misma recurrencia/memoria por filas que C++; se verifica individualmente su aprobación cualitativa sin rivales elegibles Go. La revisión de comentario Go distinta sigue pendiente de su propio Accepted.

## Notas por lenguaje

Rigen los [criterios comunes](../../RATING_CRITERIA.md): diez primeros o 15% superior para las cinco familias; con menos de 1024 KB solo tiempo. Si hay 1–10 rivales elegibles en el compilador exacto, se sustituyen puestos por la primera/segunda/tercera referencia robusta y 15% de tolerancia, con al menos un tick mostrado en tiempo. Se excluyen rivales menores de 0.015 s antes de seleccionar la muestra; el tiempo propio menor de 0.015 s se eleva a 0.015 s. Los empates comparten puesto. Ni mejorar 30% ni un objetivo independiente de primer puesto admiten una versión ahora.

Las seis implementaciones cuentan supersecuencias mínimas distintas con la misma recurrencia de sufijos. La cobertura cualitativa actual Go usa el sencillo Accepted exacto contra C++ #11287861 sin cambios; la antigua aprobación del optimizado previo queda como procedencia, sin inferir puesto numérico. El comentario Go se mueve justo antes de capturar longitud/cuenta antigua, conservando sentencias. El par 0.031 s / 352 KB #11314862 sigue ligado a bytes Accepted anteriores; esta revisión necesita recibo nuevo y mantiene marca numérica pendiente. Se quita la estrella PyPy sencilla porque su fuente actual ya cumple.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1577_dp.cpp](1577_dp.cpp) | G++ 13.2 x64 | dp | O(len(a) · len(b)) | AC | 0.031 s | 424 KB | 11287861 |
| [1577_dp.go](1577_dp.go) | Go 1.14 x64 | dp | O(len(a) · len(b)) | AC | 0.046 s | 1180 KB | 11287865 |
| [1577_dp.java](1577_dp.java) | Java 1.8 | dp | O(len(a) · len(b)) | AC | 0.187 s | 632 KB | 11287873 |
| [1577_dp.py](1577_dp.py) | PyPy 3.10 x64 | dp | O(len(a) · len(b)) | AC | 0.218 s | 8184 KB | 11287869 |
| [1577_dp.rs](1577_dp.rs) | Rust 1.75 x64 | dp | O(len(a) · len(b)) | AC | 0.031 s | 280 KB | 11287874 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1577_dp_optimized.go](1577_dp_optimized.go) \* | Go 1.14 x64 | dp | O(len(a) · len(b)) | AC | 0.031 s | 348 KB | 11333366 |

\* Accepted; Go optimizado carece de comparación numérica elegible. La cobertura cualitativa usa el sencillo Go Accepted sin cambios; el comentario optimizado espera Accepted nuevo y conserva marca pendiente.

# 1759. Longevos

[Timus 1759](https://acm.timus.ru/problem.aspx?space=1&num=1759) · dificultad 462 · implementation

Problema original de Alexander Ipatov, del XI Concurso Individual Abierto de la Universidad Estatal de los Urales, 13 de marzo de 2010.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Una lista de n personas da para cada una la fecha de nacimiento, la
fecha en que pasó a ser la persona viva más anciana y la fecha de
muerte; la segunda fecha de cada persona es la fecha de muerte de la
anterior. Hallar quién vivió más días, contando el día de nacimiento y
el de muerte. En caso de empate, nombrar a quien murió antes.

Límite de tiempo: 0.5 segundos. Memoria: 64 MB.

## Entrada

n (1 ≤ n ≤ 100), seguido de n líneas con tres fechas gregorianas válidas `dd.mm.yyyy`, separadas por espacios simples, entre 01.01.1800 y 31.12.2009 inclusive. En cada fila: nacimiento < inicio del título < muerte; desde la segunda, el inicio coincide con la muerte de la anterior. Los nacimientos son distintos y también las muertes; no se exige ordenar los nacimientos.

## Salida

El número de esa persona en la lista.

## Evaluación

El repositorio compara tokens exactamente: imprimir solo el índice único del ganador, empezando por 1. Se ignora el espacio exterior; se rechazan tokens extra/ausentes, otro índice o escrituras como `02`, `+2`, `2.0`. Sin tolerancia numérica.

## Ejemplos

### Ejemplo 1

Entrada:

```
3
27.02.1900 27.02.2000 28.02.2000
28.02.1900 28.02.2000 01.03.2000
01.03.1900 01.03.2000 02.03.2000
```

Salida:

```
2
```

## Solución

Convertir nacimiento/muerte en números enteros de día y comparar vidas inclusivas: muerte − nacimiento + 1. Las bases trasladan enero/febrero a los meses 13/14 del año anterior. Con año ajustado y y m=mes−3, usar 365·y + floor(y/4) − floor(y/100) + floor(y/400) + floor((153·m+2)/5) + día. Difiere del ordinal gregoriano por la constante 306 en toda fecha válida, que se cancela al restar. Son bisiestos los múltiplos de cuatro, excepto siglos no divisibles por 400: 1800/1900 ordinarios, 2000 bisiesto.

La cadena estricta de título/muerte hace crecer las muertes. Actualizar solo con vida estrictamente mayor conserva la muerte anterior en empates. Tiempo O(n), operaciones constantes por fecha y estado comparativo O(1); el almacenamiento de entrada completa se precisa abajo. La vida inclusiva máxima es 76701 días, demasiado para 16 bits; bastan los enteros native empleados.

Nuestro ejemplo da vidas de 36526, 36527 y 36527 días. Empatan segundo y tercero; el segundo muere antes: respuesta 2. Se comprueba cada fecha válida del intervalo con la biblioteca estándar; listas completas fijas/generadas comprueban legalidad y empates. Las pruebas locales de corrección se distinguen del tiempo Accepted.

## Soluciones optimizadas

Las alternativas distintas Go/Rust leen componentes numéricos y usan una tabla fija de 12 acumulados mensuales, años completos y corrección gregoriana después de febrero. Calculan las tres fechas por fila y descartan el ordinal central: 3n evaluaciones constantes frente a 2n en las bases. La tabla contiene constantes del calendario, no respuestas. Ambas transmiten con estado adicional O(1). Go usa búferes de entrada de 256 bytes y salida de 64, con lecturas interrumpidas/escrituras parciales; Rust getchar/putchar del C runtime y C main. La salida mide como mucho cuatro bytes (100 y salto); sobran 20 dígitos de almacenamiento temporal.

El par Accepted intacto de Rust compacto es 0.046 s / 52 KB frente a 0.031 s / 232 KB de la base: reduce memoria medida, no tiempo. Se conservan todas las bases; las aptas cubren requisitos rápidos sin duplicados idénticos.

## Notas por lenguaje

C++ escanea campos numéricos; Go/Java base solo mantienen tres fechas de anchura fija por fila con partición temporal/sobrecoste Scanner: estado vivo O(1), aparte búferes fijos de bibliotecas/runtime. Python base retiene entrada completa y lista de tokens; Rust base guarda el String completo y presta tokens, asignando temporalmente solo tres enteros por fecha convertida. El máximo incluye O(I) para I bytes físicos (O(n) en registros ordinarios de anchura fija), más estado comparativo constante. Ninguna versión recorre años transcurridos.

Se aplican los [criterios comunes](../../RATING_CRITERIA.md): top 10 O top 15%, solo tiempo bajo 1024 KB; con 1–10 resultados ajenos del compilador exacto se usa referencia escasa y el mayor límite relativo/de un tick. Excluir tiempos ajenos menores de 0.015 s. Caché actual: C++ tiene 25 rivales, base 104 KB pasa tiempo 1/26. Go carece de rivales actuales y amplía a un Go 1.3: base pasa tiempo 1/2 y memoria 2/2, compacto 280 KB solo tiempo 1/2. Java tiene 13 Java 1.8: base combinada pasa tiempo 4/14 y memoria 6/14. Python tiene 18 CPython exactos: se usa clasificación normal entre 32 Python/PyPy, base combinada 520 KB pasa solo tiempo 6/33. Se retiran estrellas antiguas; los pares Accepted conservan sus propios IDs.

Rust no tiene envíos ajenos ni ampliando al mismo lenguaje. Revisiones cualitativas individuales comparan ambos Rust intactos con el C++ Accepted exacto: aritmética calendaria lineal, empates y análisis/almacenamiento acotados. Es revisión algorítmica, no un puesto numérico inventado; base guarda entrada O(I), compacto transmite. Se conservan ambos sin estrella de fallo de clasificación.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1759_implementation.cpp](1759_implementation.cpp) | G++ 13.2 x64 | implementation | O(n) | AC | 0.015 s | 104 KB | 11328292 |
| [1759_implementation.go](1759_implementation.go) | Go 1.14 x64 | implementation | O(n) | AC | 0.031 s | 1128 KB | 11289591 |
| [1759_implementation.java](1759_implementation.java) | Java 1.8 | implementation | O(n) | AC | 0.125 s | 1800 KB | 11328293 |
| [1759_implementation.py](1759_implementation.py) | Python 3.12 x64 | implementation | O(n) | AC | 0.093 s | 520 KB | 11328294 |
| [1759_implementation.rs](1759_implementation.rs) | Rust 1.75 x64 | implementation | O(n) | AC | 0.031 s | 232 KB | 11289594 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1759_implementation_optimized.go](1759_implementation_optimized.go) | Go 1.14 x64 | implementation | O(n) | AC | 0.031 s | 280 KB | 11315254 |
| [1759_implementation_optimized.rs](1759_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(n) | AC | 0.046 s | 52 KB | 11315247 |

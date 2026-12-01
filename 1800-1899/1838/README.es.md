# 1838. El golpe del samurái

[Timus 1838](https://acm.timus.ru/problem.aspx?space=1&num=1838) · dificultad 720 · math

Problema original de Denis Dublennykh, del XV Campeonato Abierto de los Urales de Programación Competitiva, abril de 2011.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un tallo de bambú de longitud l descansa sobre n apoyos. Se corta en
un punto en dos partes, y una parte cae salvo que su centro de masas
quede entre dos apoyos bajo ella. Hallar la longitud total de los
puntos donde un corte hace caer al menos una parte, redondeada hacia
arriba.

Tiempo límite: 0.5 segundos. Memoria límite: 64 MB.

## Entrada

Longitud entera l y cantidad entera n (3≤l≤10⁹, 2≤n≤10⁵), luego n coordenadas enteras distintas 0<s₁<…<sₙ<l. El tallo inicial es estable: 2s₁≤l≤2sₙ.

## Salida

La longitud total de los puntos donde cae una parte, redondeada hacia
arriba.

## Evaluación

Las pruebas comparan exactamente tokens separados por blancos. Se exige un token entero: 8.0, tokens extra u otro entero fallan. Puede variar el blanco alrededor. Los extremos de intervalos son enteros; el techo solicitado no necesita tolerancia flotante.

## Ejemplos

### Ejemplo 1

Entrada:

```
12 4
1 4 8 11
```

Salida:

```
8
```

## Solución

Sea el corte en x entre los apoyos sᵢ y sᵢ₊₁. La parte izquierda
[0, x] descansa sobre s₁, …, sᵢ y se sostiene cuando su centro x/2
está en [s₁, sᵢ]; la derecha [x, l] descansa sobre sᵢ₊₁, …, sₙ y se
sostiene cuando (x + l)/2 está en [sᵢ₊₁, sₙ]. Así, en este hueco ambas
se sostienen para x en

[max(sᵢ, 2s₁, 2sᵢ₊₁ − l), min(sᵢ₊₁, 2sₙ − l, 2sᵢ)],

y un corte a la izquierda de s₁ o a la derecha de sₙ siempre hace caer
una parte. Sumando las longitudes seguras de los n − 1 huecos y
restándolas de l se obtiene la respuesta. Todos los extremos son
enteros, así que el redondeo nunca la cambia. `O(n)`.

Cada versión enviada almacena O(n) apoyos o tokens. Ambos Python retienen toda la entrada dividida; Rust sencillo conserva String y vector de enteros: O(I) adicional en el pico para I bytes. Rust compacto analiza por flujo pero construye Vec de apoyos; Python compacto convierte tokens bytes bajo demanda, sin otro listado entero completo. Leer cuesta O(I), procesar huecos O(n) en el peor caso y O(1) extra tras almacenar apoyos. Tokens enteros acotados ordinarios dan I=O(n).

En el ejemplo propio solo (4,8) es seguro: x/2 queda en [1,4] y (x+12)/2 en [8,11]. Mide 4, así que son inseguros 12−4=8.

Trampas:

- una parte necesita dos apoyos debajo, así que un corte antes del
  segundo apoyo siempre hace caer la parte izquierda;
- los puntos sueltos, como un corte justo sobre un apoyo, no tienen
  longitud y no importan;
- 2sₙ es menor que 2·10⁹ y cabe en enteros de 32 bits con signo.

La validación actual usa equilibrio exacto: divide el eje de corte en coordenadas de apoyo y puntos 2s o 2s−l, comprobando ambas partes en cada punto medio abierto. Pertenencia y equilibrio no cambian dentro. Como los eventos son enteros, también se comprueban tallos pequeños exactamente en cada punto medio de celda unitaria, sin malla fina aproximada.

## Soluciones optimizadas

Ambas partes solo pueden sostenerse en [L,H]=[2s₁,2sₙ−l]. Si L≥H, la longitud segura es cero. Cada hueco restante se recorta por las mismas desigualdades del centro de masas de la prueba sencilla. Al llegar el apoyo izquierdo a H, los siguientes no contribuyen. Se ahorra trabajo de huecos, no lectura: todos leen primero los n apoyos o tokens.

C++ usa upper_bound, Go sort.Search del primer apoyo estrictamente mayor que L, Rust partition_point y saturating_sub(1). Comienzan por el hueco que contiene L. Puesto que L=2s₁>s₁, el predecesor C++/Go existe si hay sucesor; buscar hasta el final no deja hueco contribuyente. Java y Python recorren desde el inicio, prueban right>L y paran en left≥H: no hacen búsqueda binaria. El total peor sigue O(n) incluida lectura; localizar inicio solo añade O(log n) en C++/Go/Rust.

Pares: Python 0.156 s/10892 KB→0.156 s/8196 KB; Rust 0.015 s/2664 KB→0.015 s/596 KB; Go 0.078 s/3336 KB→0.031 s/1320 KB; C++ 0.093 s/968 KB→0.015 s/520 KB; Java 0.109 s/1268 KB→0.125 s/828 KB. Python/Rust empatan tiempo mostrado; Java usa menos memoria pero es más lento. Se conservan sencillos; no se afirma que todos los compactos aceleren.

## Notas por lenguaje

C++/Go/Java sencillos usan apoyos de 64 bits y scanf/Fscan/StreamTokenizer; Rust sencillo analiza String completo a i64, Python crea enteros y corte de apoyos. C++/Java compactos usan entrada de 8192 bytes y arreglos de 32 bits; Go bufio.Reader.ReadByte/[]int32, Rust iterador de bytes con búfer/Vec<i32>. Python compacto retiene tokens bytes sin otro arreglo entero completo. Cambian representación y parser, pero permanece O(n) de almacenamiento. Valores, dobles coordenadas y diferencias están estrictamente entre −2·10⁹ y 2·10⁹; suma segura disjunta≤l, así que 32 bits bastan.

Rigen los [criterios comunes](../../RATING_CRITERIA.md), solo tiempo bajo 1024 KB. C++ tiene 25 rivales actuales: compacto tiempo 1/26 con 520 KB pasa, didáctico 21/26 con 968 KB falla meta rápida pero se conserva. Java tiene dos exactos: segunda referencia 6770902 de 0.452 s/8028 KB da límite temporal 0.51980 s y memoria 9232.20 KB cuando cuenta. Didáctico 0.109 s/1268 KB y compacto 0.125 s/828 KB pasan, el segundo solo por tiempo.

CPython tiene cinco exactos; tercera referencia 11125255 de 0.343 s/25376 KB da 0.39445 s y 29182.40 KB. Ambos Python pasan ambas métricas. Rust no tiene actuales y recurre a un Rust 1.45: puestos ordinarios tiempo/memoria 1/2 admiten el didáctico de 2664 KB por ambas, compacto 596 KB solo por tiempo. Es respaldo, no comparación pequeña del compilador exacto.

Go no tiene envíos ajenos elegibles en ninguna versión y su puesto numérico es desconocido. Conserva marcador histórico del compacto; una revisión individual frente al C++ compacto aceptado cierra cobertura cualitativa sin inventar puesto. Se conservan todos los fuentes, ID Accepted y mediciones.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1838_math.cpp](1838_math.cpp) | G++ 13.2 x64 | math | O(n) | AC | 0.093 s | 968 KB | 11321963 |
| [1838_math.go](1838_math.go) | Go 1.14 x64 | math | O(n) | AC | 0.078 s | 3336 KB | 11322291 |
| [1838_math.java](1838_math.java) | Java 1.8 | math | O(n) | AC | 0.109 s | 1268 KB | 11321964 |
| [1838_math.py](1838_math.py) | Python 3.12 x64 | math | O(n) | AC | 0.156 s | 10892 KB | 11321965 |
| [1838_math.rs](1838_math.rs) | Rust 1.75 x64 | math | O(n) | AC | 0.015 s | 2664 KB | 11321966 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1838_math_optimized.py](1838_math_optimized.py) | Python 3.12 x64 | math | O(n) | AC | 0.156 s | 8196 KB | 11319948 |
| [1838_math_optimized.rs](1838_math_optimized.rs) | Rust 1.75 x64 | math | O(n) | AC | 0.015 s | 596 KB | 11319998 |
| [1838_math_optimized.go](1838_math_optimized.go) \* | Go 1.14 x64 | math | O(n) | AC | 0.031 s | 1320 KB | 11320023 |
| [1838_math_optimized.cpp](1838_math_optimized.cpp) | G++ 13.2 x64 | math | O(n) | AC | 0.015 s | 520 KB | 11320066 |
| [1838_math_optimized.java](1838_math_optimized.java) | Java 1.8 | math | O(n) | AC | 0.125 s | 828 KB | 11322007 |

\* Go compacto aceptado con puesto numérico desconocido por falta de rivales. Conserva el marcador histórico; una revisión del algoritmo ligada a fuentes cierra cobertura cualitativa.

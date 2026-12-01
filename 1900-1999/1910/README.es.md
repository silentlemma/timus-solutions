# 1910. La terna consecutiva de mayor suma

[Timus 1910](https://acm.timus.ru/problem.aspx?space=1&num=1910) · difficulty 34 · implementation

Problema original de Denis Dublennykh, NEERC 2012, Eastern subregional contest.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Verificación actual del código fuente.** Las tablas actuales vinculan los archivos revisados con envíos Accepted cuyo código está verificado. Las notas anteriores sobre envíos pendientes o filas históricas describen el estado previo al reenvío; sus afirmaciones de espera de Accepted quedan sustituidas por esta verificación. El tiempo y la memoria de cada fila actual proceden de su único envío indicado. Las versiones sencillas separadas se conservan por claridad y no son objetivos de optimización.

## Tarea

Dada una secuencia de valores positivos, encuentra los tres consecutivos
con mayor suma. Imprime esa suma y la posición del elemento central,
numerada desde uno. Se garantiza que la terna óptima es única.
Límites: 1 segundo y 64 MB.

## Entrada

Primero el entero n, 3≤n≤1000, seguido de n enteros aᵢ con 1≤aᵢ≤10⁶.
Los espacios y los saltos de línea son separadores equivalentes.

## Salida

La suma máxima y la posición central numerada desde uno.

## Evaluación

Exactamente dos tokens enteros textuales, suma y posición; los blancos pueden variar. El comparador no normaliza ceros iniciales, signo más ni decimales.

## Ejemplos

```
7
3 8 2 9 10 7 1
```

```
26 5
```

## Solución

Se prueba cada sección, de la segunda a la penúltima, como la del medio
de las tres: se suma con sus dos vecinas y se guarda la mayor suma con
su número. El enunciado promete que el mejor trío es único, así que
basta una comparación estricta. `O(n)`; una suma es a lo sumo 3·10⁶ y
cabe en un entero de 32 bits.

Detalles a tener en cuenta:

- la respuesta es el número de la sección del medio, contando desde 1;
- con n = 3 solo hay un trío.

## Soluciones optimizadas

`1910_implementation_optimized.java`. Java conserva el máximo de una terna deslizante. Retiene solo los dos valores anteriores, añade el nuevo y actualiza la mejor suma y la posición central desde uno si mejora estrictamente. La unicidad prometida del máximo basta para esa comparación. Cada suma es como máximo 3000000 y cabe en int. Entrada de bytes fija y salida numérica directa evitan Scanner, concatenaciones y formato general de enteros; nunca guarda la secuencia. Tiempo O(N), espacio auxiliar O(1).

Accepted exacto Java 1.8 #11327450: 0.078 s / 356 KB. Comparación guardada del grupo de compiladores del 2026-11-20: tiempo 1/532, memoria 2/532. Bajo 1024 KB la admisión estricta solo usa tiempo: diez primeros o 15% superior, con empates compartidos y corte porcentual redondeado hacia arriba. Este Java no tiene asterisco porque pasa el criterio común de solo tiempo; no hay una meta separada de primer puesto. El registro optimizado documentado antes #11303787 era 0.125 s / 380 KB; es un par histórico distinto, no la medición actual de este fuente. La base didáctica Java permanece intacta.

- `1910_implementation_optimized.java`: 0.078 s / 356 KB; base didáctica conservada `1910_implementation.java`: 0.156 s / 2372 KB.

La solución optimizada en C++ no guarda las secciones: las lee una a una
con `scanf` y recuerda solo las dos anteriores a la actual, que es todo
lo que necesita un trío: 128 KB en lugar de 192 KB, con el mismo tiempo.

### Nuevas versiones aceptadas

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

`1910_implementation_optimized.rs`. La entrada de C llama directamente al solucionador y vacía la salida de Rust antes de volver; se conserva la implementación de entrada habitual.

Accepted #11328940 (Rust 1.75 x64): **0.015 s / 136 KB**. Comparación archivada: `1910_implementation.rs` (Rust 1.75 x64) — 0.031 s / 236 KB (#11303334).

## Notas por lenguaje

Las cinco bases guardan todo el array. C++ ocupa O(n); Go/Java O(n+B), B longitud máxima de token/búfer de lectura. Python guarda tokens e íntegros, Rust String y vector: total O(L+n), L bytes de entrada. Tiempo incluyendo lectura O(L+n), recorrer ternas O(n). Solo mejora estricta actualiza máximo; unicidad evita ambigüedad. Con n=3 la posición es2 y suma máxima3000000 cabe en todos los tipos.

C++/Java rápidos retienen dos valores: espacio total de trabajo O(1), con búferes fijos. Java lee1024bytes y continúa números entre bloques; dos respuestas caben en salida fija y diez dígitos temporales. Rust rápido también mantiene dos valores, pero read_to_end conserva L bytes, espacio total O(L), no O(1). Entrada C llama solución y vacía explícitamente salida Rust; 64bytes bastan para suma/posición. El map de Python rápido convierte perezosamente, pero read().split() materializa todos los tokens: O(L+n). Lee descriptor0 sin atajo de salida. Todos tardan O(L+n).

Go sencillo ahora usa texto y strconv.Atoi decimal explícito: fmt.Fscan entero infería octal con cero inicial. Se conservan array, algoritmo y comentario. #11303324 en tabla es par Accepted histórico, no medición de revisión; bytes nuevos requieren Accepted. Otros ocho fuentes y todos los pares compilador/ID/tiempo/memoria intactos. Seis vínculos archivados son fuentes Accepted descargadas; alternativas Java/PyPy/Rust tienen recibos exactos.

Ejemplo propio con sumas13,19,21,26,18 da26 y posición central5. Pruebas independientes usan prefijos para cada intervalo de longitud3, verifican unicidad e índice, incluyendo programas nativos y PyPy real.

Los [criterios comunes](../../RATING_CRITERIA.md) usan top diez/top15%, salvo1–10rivales exactos: referencia seleccionada y paso del juez. Excluir tiempos ajenos bajo.015s; memoria propia estrictamente bajo1024KB solo tiempo. Sin exención30% ni primer puesto aparte. C++391rivales actuales tras excluir606tiempos bajos, ambas tiempo1/392 pasan. Java531: rápida1/532 y356KB pasa; sencilla tiempo345/532/memoria261/532 falla, pero se conserva didáctica. Python149actuales(118CPython3.12,31PyPy3.10): base1/150 pasa, PyPy145/150 falla top10 y top15% cuyo corte23. Memoria240KB/rango1 no compensa tiempo; se conserva estrella. .140s/240KB frente a base.062s/452KB es intercambio memoria/tiempo, no aceleración.

Go siete exactos1.14 elige TERCERO#10948526 .015s/1200KB, límites.031s/1380KB. Histórico.015s/1108KB pasa ambas; revisión aún espera Accepted. Rust dos exactos1.75 elige SEGUNDO#10632945 .015s/240KB, límite.031s; base.031s/236KB y rápida.015s/136KB pasan solo tiempo. Rangos descriptivos de grupos pequeños no sustituyen referencia. Son grupos guardados, no ranking en vivo.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1910_implementation.cpp](1910_implementation.cpp) | G++ 13.2 x64 | implementation | O(L+n) time; O(n) space | AC | 0.015 s | 192 KB | 11303319 |
| [1910_implementation.go](1910_implementation.go) | Go 1.14 x64 | implementation | O(L+n) time; O(n+B) space | AC | 0.031 s | 1084 KB | 11333015 |
| [1910_implementation.java](1910_implementation.java) | Java 1.8 | implementation | O(L+n) time; O(n+B) space | AC | 0.156 s | 2372 KB | 11303327 |
| [1910_implementation.py](1910_implementation.py) | Python 3.12 x64 | implementation | O(L+n) time; O(L+n) space | AC | 0.062 s | 452 KB | 11303331 |
| [1910_implementation.rs](1910_implementation.rs) | Rust 1.75 x64 | implementation | O(L+n) time; O(L+n) space | AC | 0.031 s | 236 KB | 11303334 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1910_implementation_optimized.cpp](1910_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(L+n) time; O(1) space | AC | 0.015 s | 128 KB | 11303648 |
| [1910_implementation_optimized.java](1910_implementation_optimized.java) | Java 1.8 | implementation | O(L+n) time; O(1) space | AC | 0.078 s | 356 KB | 11327450 |
| [1910_implementation_optimized.py](1910_implementation_optimized.py) \* | PyPy 3.10 x64 | implementation | O(L+n) time; O(L+n) space | AC | 0.140 s | 240 KB | 11324269 |
| [1910_implementation_optimized.rs](1910_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(L+n) time; O(L) space | AC | 0.015 s | 136 KB | 11328940 |

\* Accepted; aún no se alcanza el objetivo de [RATING_CRITERIA.md](../../RATING_CRITERIA.md). Esta versión puede optimizarse más.

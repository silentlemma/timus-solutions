# 1510. Encontrar una mayoría garantizada

[Timus 1510](https://acm.timus.ru/problem.aspx?space=1&num=1510) · dificultad 87 · greedy

Problema original de Den Raskovalov, del cuarto de final de Ekaterimburgo del XXXI ACM ICPC, 2006.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Accepted de la revisión actual de comentarios.** `1510_parsing_optimized.go` — #11335806, 0.031 s / 796 KB. Los algoritmos ejecutables no cambian. Cada par de tiempo y memoria procede de un único envío del código exacto; las comparaciones anteriores son históricas.

**Verificación actual del código fuente.** Las tablas actuales vinculan los archivos revisados con envíos Accepted cuyo código está verificado. Las notas anteriores sobre envíos pendientes o filas históricas describen el estado previo al reenvío; sus afirmaciones de espera de Accepted quedan sustituidas por esta verificación. El tiempo y la memoria de cada fila actual proceden de su único envío indicado. Las versiones sencillas separadas se conservan por claridad y no son objetivos de optimización.

## Tarea

Hay N billetes (1 ≤ N ≤ 500000) de valores entre 0 y 10⁹, y más de la
mitad tienen el mismo valor. Hay que escribir ese valor.

Límite de tiempo: 1 segundo. Límite de memoria: 16 MB.

## Entrada

N y luego los N valores, uno por línea.

## Salida

El valor de la mayoría.

## Evaluación

Las pruebas del repositorio comparan todo el texto de salida, ignorando solo el espacio en blanco final. Conserva los espacios significativos, los saltos de línea, las mayúsculas y la puntuación. Imprime el valor de mayoría garantizado en una línea entera.

## Ejemplos

### Ejemplo 1

Entrada:

```
7
9
4
9
2
9
9
4
```

Salida:

```
9
```

## Solución

Votación de Boyer–Moore: se guardan un candidato y un contador. Un
billete igual al candidato sube el contador, cualquier otro lo baja, y
cuando el contador vale cero el siguiente billete pasa a ser el
candidato. Cada bajada cancela un billete del candidato con otro
billete; la mayoría tiene más billetes que todos los demás juntos, así
que no puede cancelarse del todo y es el candidato al final. `O(N)` de
tiempo y `O(1)` de memoria.

Detalles a tener en cuenta:

- 16 MB es poco: en Python, leer toda la entrada de golpe y partirla
  puede ocupar unos 29 MB, así que todas las soluciones leen los billetes
  de uno en uno;
- la mayoría puede venir después de todos los demás billetes (prueba
  03, gen2) o alternarse con ellos (prueba 04);
- el valor de la mayoría puede ser 0 (prueba 05).

## Soluciones optimizadas

Las soluciones optimizadas (C++, Java) analizan a mano hasta 500 000
números desde bloques de 16 KB en lugar de `scanf` y `StreamTokenizer`,
y guardan los valores en `int`, que alcanza para `10⁹`. C++ tarda
0.031 s en lugar de 0.437 s y usa 104 KB en lugar de 136 KB; Java,
0.140 s en lugar de 0.265 s, aunque la memoria sube de 488 KB a 584 KB.
La votación es la misma.

Python optimizado convierte directamente cada una de las N líneas con int, sin dividir tokens. Su Accepted #11303965 midió 0.203 s / 432 KB, frente a 0.375 s / 444 KB del Python sencillo #11287308. La memoria medida difiere en 12 KB; se conservan los pares de dos ejecuciones reales, sin afirmar igualdad de memoria.

`1510_greedy_optimized.rs`. Aplica la cancelación de Boyer–Moore al leer cada valor, con un candidato y un balance. La mayoría estricta garantizada sobrevive a las cancelaciones; no hacen falta una segunda pasada ni un vector de entrada. Tiempo O(N), espacio auxiliar O(1). Rust usa el entorno de C para entrada y salida, evitando cadenas String completas decodificadas y el formato de Rust. La fuente sencilla aceptada se conserva sin cambios.

Frente a `1510_greedy.rs`: tiempo 0.109 s → 0.156 s; memoria 232 KB → 56 KB.

### Nuevas versiones aceptadas

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

`1510_parsing_optimized.go`. Se conservan el voto exacto de Boyer–Moore y el analizador acotado con cursores locales. El resultado único se escribe con un búfer decimal en pila, sin despacho genérico. Se especializan la conversión de tokens y la salida numérica para los tipos usados, eliminando ramas generales innecesarias y conservando algoritmo y comentarios. Un búfer recargable de 8192 bytes sustituye el almacenamiento de toda la entrada, manteniendo tokens, lecturas parciales y fin de archivo. Los dígitos completos se convierten dentro del bloque, manteniendo local el cursor hasta un límite. La acumulación negativa admite el mínimo con signo y evita una rama o llamada por dígito, conservando EOF y signos opcionales.

Accepted #11329130 (Go 1.14 x64): **0.031 s / 812 KB**. Comparación archivada: `1510_greedy.go` (Go 1.14 x64) — 0.093 s / 6024 KB (#11287307).

## Notas por lenguaje

Todos usan la misma cancelación por pares. C++ y Java sustituyen el analizador estándar por búferes fijos de 16 KB; Go optimizado usa 8192 bytes rellenables. Python y Rust sencillo procesan una línea a la vez sin retener N billetes; el almacenamiento temporal incluye la línea actual y sus tokens. Con un valor por línea, el espacio queda acotado independientemente de N salvo blancos extraordinariamente largos. Python optimizado aplica int a la línea entera y el docente la divide; Rust optimizado lee bytes mediante C. Cambian constantes, no el voto O(N).

La revisión Go actual tiene Accepted del código exacto #11335806 (0.031 s / 796 KB). Nombra las capacidades decimales existentes de 24 bytes y sitúa las explicaciones de recarga y escritura parcial junto a sus operaciones; valores y cálculo no cambian. El envío anterior #11329130 (0.031 s / 812 KB) es histórico. Cada par de tiempo y memoria procede de su propio envío; los demás archivos fuente no cambian.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1510_greedy.cpp](1510_greedy.cpp) | G++ 13.2 x64 | greedy | O(N) | AC | 0.437 s | 136 KB | 11287306 |
| [1510_greedy.go](1510_greedy.go) | Go 1.14 x64 | greedy | O(N) | AC | 0.093 s | 6024 KB | 11287307 |
| [1510_greedy.java](1510_greedy.java) | Java 1.8 | greedy | O(N) | AC | 0.265 s | 488 KB | 11287309 |
| [1510_greedy.py](1510_greedy.py) | Python 3.12 x64 | greedy | O(N) | AC | 0.375 s | 444 KB | 11287308 |
| [1510_greedy.rs](1510_greedy.rs) | Rust 1.75 x64 | greedy | O(N) | AC | 0.109 s | 232 KB | 11287310 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1510_greedy_optimized.cpp](1510_greedy_optimized.cpp) | G++ 13.2 x64 | greedy | O(N) | AC | 0.031 s | 104 KB | 11303963 |
| [1510_greedy_optimized.java](1510_greedy_optimized.java) | Java 1.8 | greedy | O(N) | AC | 0.140 s | 584 KB | 11303964 |
| [1510_greedy_optimized.py](1510_greedy_optimized.py) | Python 3.12 x64 | greedy | O(N) | AC | 0.203 s | 432 KB | 11303965 |
| [1510_greedy_optimized.rs](1510_greedy_optimized.rs) | Rust 1.75 x64 | greedy | O(N) | AC | 0.156 s | 56 KB | 11324862 |
| [1510_parsing_optimized.go](1510_parsing_optimized.go) | Go 1.14 x64 | parsing | O(n) time; O(1) state + bounded input buffer | AC | 0.031 s | 796 KB | 11335806 |

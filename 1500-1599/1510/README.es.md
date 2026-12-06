# 1510. Encontrar una mayoría garantizada

[Timus 1510](https://acm.timus.ru/problem.aspx?space=1&num=1510) · dificultad 87 · greedy

Problema original de Den Raskovalov, del cuarto de final de Ekaterimburgo del XXXI ACM ICPC, 2006.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Hay N billetes (1 ≤ N ≤ 500000) de valores entre 0 y 10⁹, y más de la
mitad tienen el mismo valor. Hay que escribir ese valor.

Límite de tiempo: 1 segundo. Límite de memoria: 16 MB.

## Entrada

N y luego los N valores, uno por línea.

## Salida

El valor de la mayoría.

## Evaluación

El runner exact normaliza CRLF y CR a LF, quita blancos finales de cada salida completa y compara el resto. Imprime la mayoría garantizada en una línea entera; importan blancos iniciales/internos y escritura numérica.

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

Las alternativas C++ y Java analizan números en bloques de16 KB en vez de scanf y StreamTokenizer. El límite10^9 cabe en int. Conservan voto Boyer-Moore en flujo y estado numérico constante.

La alternativa Python aplica int a cada una de N líneas directamente, sin dividir tokens. Conserva procesamiento por línea y la misma cancelación de mayoría.

versión optimizada en Rust. Aplica la cancelación de Boyer–Moore al leer cada valor, con un candidato y un balance. La mayoría estricta garantizada sobrevive a las cancelaciones; no hacen falta una segunda pasada ni un vector de entrada. Tiempo O(N), espacio auxiliar O(1). Rust usa el entorno de C para entrada y salida, evitando cadenas String completas decodificadas y el formato de Rust. La fuente sencilla aceptada se conserva sin cambios.

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

versión optimizada en Go. Se conservan el voto exacto de Boyer–Moore y el analizador acotado con cursores locales. El resultado único se escribe con un búfer decimal en pila, sin despacho genérico. Se especializan la conversión de tokens y la salida numérica para los tipos usados, eliminando ramas generales innecesarias y conservando algoritmo y comentarios. Un búfer recargable de 8192 bytes sustituye el almacenamiento de toda la entrada, manteniendo tokens, lecturas parciales y fin de archivo. Los dígitos completos se convierten dentro del bloque, manteniendo local el cursor hasta un límite. La acumulación negativa admite el mínimo con signo y evita una rama o llamada por dígito, conservando EOF y signos opcionales.

## Notas por lenguaje

Todos usan la misma cancelación por pares. C++ y Java sustituyen el analizador estándar por búferes fijos de 16 KB; Go optimizado usa 8192 bytes rellenables. Python y Rust sencillo procesan una línea a la vez sin retener N billetes; el almacenamiento temporal incluye la línea actual y sus tokens. Con un valor por línea, el espacio queda acotado independientemente de N salvo blancos extraordinariamente largos. Python optimizado aplica int a la línea entera y el docente la divide; Rust optimizado lee bytes mediante C. Cambian constantes, no el voto O(N).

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

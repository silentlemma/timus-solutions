# 1023. Elegir el límite de jugada que hace ganar al segundo jugador

[Timus 1023](https://acm.timus.ru/problem.aspx?space=1&num=1023) · dificultad 218 · games, number_theory

Problema original de la Segunda Competición por Equipos de Programación para Escolares de la Región de Sverdlovsk, 7 de octubre de 2000. Autor original: Leonid Volkov.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Verificación actual del código fuente.** Las tablas actuales vinculan los archivos revisados con envíos Accepted cuyo código está verificado. Las notas anteriores sobre envíos pendientes o filas históricas describen el estado previo al reenvío; sus afirmaciones de espera de Accepted quedan sustituidas por esta verificación. El tiempo y la memoria de cada fila actual proceden de su único envío indicado. Las versiones sencillas separadas se conservan por claridad y no son objetivos de optimización.

## Tarea

Dos jugadores retiran por turnos de 1 a `L` botones de un montón de `K`
botones; gana quien toma el último. El primer jugador ha elegido `K`
(`3 ≤ K ≤ 10^8`); ahora el segundo elige `L` con `2 ≤ L < K`. Encuentra el
menor `L` con el que el segundo jugador gana contra cualquier juego del
primero, o imprime 0 si no existe.

Límite de tiempo: 2 segundos. Límite de memoria: 64 MB.

## Entrada

`K`.

## Salida

El menor `L` ganador, o 0.

## Evaluación

Se comparan los tokens exactos; los espacios no afectan.

- `1023_games_number_theory_optimized.java` (Java 1.8): 14 pruebas del repositorio.

- `1023_games_number_theory_optimized.py` (PyPy 3.10 x64): 14 pruebas del repositorio; 1003 comparaciones adicionales de fuente exacta.

## Ejemplos

### Ejemplo 1

Entrada:

```
8
```

Salida:

```
3
```

### Ejemplo 2

Entrada:

```
35
```

Salida:

```
4
```

## Solución

Con jugadas de `1..L`, las posiciones perdedoras para quien mueve
son exactamente los múltiplos de `L + 1`, incluido el montón vacío.
Desde un múltiplo positivo, cualquier movimiento legal deja un no múltiplo.
Desde un no múltiplo, retirar el resto módulo `L + 1` deja un múltiplo;
es una jugada legal y no supera el montón. La inducción demuestra la
afirmación. El segundo puede forzar la victoria si y solo si `(L + 1)`
divide a `K`.

Buscamos el menor divisor `d ≥ 3`, y respondemos `L = d − 1`. `d = K`
siempre es válido, así que una entrada válida nunca produce cero.
Las versiones sencillas prueban todos los enteros `3..sqrt(K)` en orden.
Si ninguno divide, el factor complementario menor de un divisor superior
a la raíz solo puede ser 1 o 2. Quedan `K/2`, si es entero y al menos 3,
o `K` en otro caso. En particular, `K = 4` requiere `d = 4`, no 2.
El primer divisor encontrado es mínimo, lo que demuestra la respuesta.
Tiempo `O(sqrt(K))`, espacio auxiliar `O(1)`. Se conservan sin cambios
las cinco bases Accepted originales.

## Soluciones optimizadas

Se conserva la prueba del menor divisor legal: respuesta `d - 1`, con
`d >= 3` el menor divisor de `K`. Se prueban 3, 4 y 5; los demás candidatos
pequeños son coprimos con 30 y se enumeran con `(4,2,4,2,4,6,2,6)`. Sin
divisor hasta `sqrt(K)`, se usa `K/2` si es par, o `K`. Python prueba hasta
cuatro candidatos por retorno de bucle, preservando orden y condiciones de
parada. Esto describe la estructura; no hay un ensayo aislado que establezca
una mejora de sobrecoste JIT. La base usa CPython y esta alternativa PyPy,
por lo que los tiempos totales incluyen runtimes distintos. Java mantiene
el recorrido compacto de impares. Peor tiempo `O(sqrt(K))` y estado numérico
constante. Las 1003 comprobaciones previas son evidencia funcional histórica.
El comentario Python ahora describe el desenrollado sin alterar el AST
ejecutable. Esta revisión espera Accepted de su fuente exacta; la tabla
conserva las mediciones anteriores #11309754.

- `1023_games_number_theory_optimized.java`: 0.109 s / 392 KB; base `1023_games_number_theory.java`: 0.109 s / 1576 KB; cambio respecto a la base: tiempo -0.0%, memoria -75.1%.
- `1023_games_number_theory_optimized.py`: 0.140 s / 280 KB; base `1023_games_number_theory.py`: 0.078 s / 400 KB; cambio respecto a la base: tiempo +79.5%, memoria -30.0%.

`1023_games_number_theory_optimized.rs`. Se conserva la búsqueda del menor divisor admisible, incluido el caso alternativo par. El límite d<=K/d evita calcular el cuadrado de d. Solo se guardan el divisor actual y la entrada: O(√K) tiempo y O(1) espacio auxiliar. Rust usa el entorno de C para entrada y salida, evitando cadenas String completas decodificadas y el formato de Rust. La fuente sencilla aceptada se conserva sin cambios.

Frente a `1023_games_number_theory.rs`: tiempo 0.015 s → 0.015 s; memoria 220 KB → 56 KB.

## Notas por lenguaje

La comparación anterior usó una instantánea del 18 de noviembre de 2026.
La selección actual excluye nuestros envíos y los tiempos rivales menores
que 0.015 s antes de contar; solo nuestro tiempo se eleva a 0.015 s. Los
empates comparten puesto, sin corte de ID ni fecha. Se mantienen las
mediciones históricas pareadas.

`1023_games_number_theory_optimized.rs`: la auditoría actual en caché
confirma el criterio numérico temporal mediante el respaldo de tres envíos
elegibles de compiladores anteriores de Rust. No compara sus 56 KB de
memoria. No infiere admisión de un ahorro de memoria ni de una muestra vacía.

Todas las familias usan los [criterios compartidos](../../RATING_CRITERIA.md):
diez primeros o 15% superior, sustituidos por la comparación exacta con
1–10 rivales, y solo tiempo bajo 1024 KB. Un asterisco marca una optimizada
cuyo incumplimiento es conocido; no hay meta propia de primer puesto ni
admisión por mejorar un 30% frente a la base.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1023_games_number_theory.cpp](1023_games_number_theory.cpp) | G++ 13.2 x64 | games, number_theory | O(sqrt(K)) | AC | 0.015 s | 128 KB | 11278278 |
| [1023_games_number_theory.go](1023_games_number_theory.go) | Go 1.14 x64 | games, number_theory | O(sqrt(K)) | AC | 0.031 s | 1072 KB | 11278279 |
| [1023_games_number_theory.java](1023_games_number_theory.java) | Java 1.8 | games, number_theory | O(sqrt(K)) | AC | 0.109 s | 1576 KB | 11278281 |
| [1023_games_number_theory.py](1023_games_number_theory.py) | Python 3.12 x64 | games, number_theory | O(sqrt(K)) | AC | 0.078 s | 400 KB | 11278280 |
| [1023_games_number_theory.rs](1023_games_number_theory.rs) | Rust 1.75 x64 | games, number_theory | O(sqrt(K)) | AC | 0.015 s | 220 KB | 11278282 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1023_games_number_theory_optimized.java](1023_games_number_theory_optimized.java) | Java 1.8 | games, number_theory | O(sqrt(K)) time; O(1) space | AC | 0.109 s | 392 KB | 11308324 |
| [1023_games_number_theory_optimized.py](1023_games_number_theory_optimized.py) \* | PyPy 3.10 x64 | games, number_theory | O(sqrt(K)) time; O(1) space | AC | 0.109 s | 276 KB | 11331156 |
| [1023_games_number_theory_optimized.rs](1023_games_number_theory_optimized.rs) | Rust 1.75 x64 | games, number_theory | O(√K) | AC | 0.015 s | 56 KB | 11325081 |

\* Accepted; aún no se alcanza la meta de clasificación. Esta versión admite más optimización.

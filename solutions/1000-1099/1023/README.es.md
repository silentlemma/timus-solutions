# 1023. Elegir el límite de jugada que hace ganar al segundo jugador

[Timus 1023](https://acm.timus.ru/problem.aspx?space=1&num=1023) · dificultad 218 · games, number_theory

Problema original de la Segunda Competición por Equipos de Programación para Escolares de la Región de Sverdlovsk, 7 de octubre de 2000. Autor original: Leonid Volkov.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Dos jugadores retiran por turnos de 1 a `L` botones de un montón de `K`
botones; gana quien toma el último. El primer jugador ha elegido `K`
(`3 ≤ K ≤ 10^8`); ahora el segundo elige `L` con `2 ≤ L < K`. Encuentra el
menor `L` con el que el segundo jugador gana contra cualquier juego del
primero, o imprime 0 si no existe.

Límite de tiempo: 2 segundos. Límite de memoria: 64 MB.

## Entrada

La única línea contiene el entero K (3 ≤ K ≤ 10⁸).

## Salida

El menor `L` ganador, o 0.

## Evaluación

Se comparan los elementos de la respuesta en orden, sin distinguir diferencias en los espacios en blanco.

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

Java prueba 3 y 4 y luego solo los impares desde 5. Todo divisor par mayor que 4 es múltiplo de 4 o tiene un factor primo impar menor, de modo que se puede omitir. Rust prueba candidatos consecutivos y compara d con K/d sin elevar al cuadrado. Ambos usan O(√K) tiempo y O(1) espacio.

## Notas por lenguaje

Java lee un token y el mayor cuadrado probado no supera 10001², dentro del rango de int. Rust lee y escribe por bytes. Java mejoró ambas medidas. Rust usó menos memoria a igual tiempo.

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
| [1023_games_number_theory_optimized.java](1023_games_number_theory_optimized.java) | Java 1.8 | games, number_theory | O(sqrt(K)) time; O(1) space | AC | 0.093 s | 344 KB | 11341751 |
| [1023_games_number_theory_optimized.rs](1023_games_number_theory_optimized.rs) | Rust 1.75 x64 | games, number_theory | O(√K) | AC | 0.015 s | 56 KB | 11325081 |

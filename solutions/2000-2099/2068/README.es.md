# 2068. La paridad del número de divisiones

[Timus 2068](https://acm.timus.ru/problem.aspx?space=1&num=2068) · dificultad 108 · games

Problema original de Alexey Danilyuk, del Concurso Regional por Equipos de Programación de los Urales 2015.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Hay n montones de fichas, todos de tamaño impar. Dos jugadores alternan turnos; cada jugada divide un montón en tres montones no vacíos de tamaño impar. Pierde quien no puede jugar. Determina si gana el primer o el segundo jugador con juego óptimo.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

La primera línea contiene un entero impar n, 1 ≤ n ≤ 777. La segunda contiene n tamaños impares de montones, separados por espacios y entre 1 y 54321.

## Salida

Imprime `Daenerys` si gana el primer jugador; de lo contrario, `Stannis`.

## Evaluación

Las pruebas del repositorio comparan todo el texto de salida, ignorando solo el espacio en blanco final. Conserva los espacios significativos, los saltos de línea, las mayúsculas y la puntuación.

## Ejemplos

### Ejemplo 1

Entrada:

```
1
7
```

Salida:

```
Daenerys
```

### Ejemplo 2

Entrada:

```
3
3 5 7
```

Salida:

```
Stannis
```

### Ejemplo 3

Entrada:

```
5
11 17 5 21 9
```

Salida:

```
Daenerys
```

## Solución

Aquí la estrategia no importa. Una jugada cambia un montón por tres, así
que el número de montones crece exactamente en dos, y el total de fichas
no cambia. El juego termina exactamente cuando cada montón tiene una
ficha: un montón de 3 o más fichas (impar) siempre se puede dividir como
1 + 1 + (a − 2). En ese momento hay tantos montones como fichas, de modo
que el número de jugadas es siempre (S − n) / 2, la suma de
(aᵢ − 1) / 2 sobre los montones.

El primer jugador realiza las jugadas impares. Los ejemplos propios tienen 3,6 y 29 jugadas: Daenerys, Stannis, Daenerys. Las contribuciones del tercero son 5+8+2+10+4=29. Trabajo O(n).

## Soluciones optimizadas

versión optimizada en Java. Conserva XOR de paridades ((montón−1)/2). Lee flujo estándar existente sin array adicional y escribe bytes fijos por System.out.write con flush. Evita codificación String usando flujo estándar normal, sin FileDescriptor. O(N) tiempo, espacio auxiliar constante.

La memoria de E/S es independiente del estado de juego de un bit. Las bases C++, Go y Java usan búferes acotados; Python básico conserva todos los tokens y Rust básico el String completo, O(I) para I bytes de entrada. Python optimizado divide bloques de hasta B=65536 bytes y conserva sus tokens y el token incompleto: O(B+T) de análisis para longitud máxima T. Con estos límites pequeños un bloque puede contener toda la entrada; sí se materializan tokens.

Python optimizado mantiene el invariante: cada montón aporta (a−1)//2 y el XOR de sus paridades decide el ganador. El lector de 65536 bytes divide el bloque actual en tokens de bytes y arrastra el token final incompleto. Toda esta entrada pequeña puede caber en un bloque; evita conservar todos los tamaños enteros analizados. Con tamaños acotados, aritmética O(n), un bit de juego y O(B+T) memoria de análisis para bloque B y token máximo T. Vacía stdout antes de os._exit(0). Omitir la finalización no cambia el invariante ni la aritmética asintótica; los recursos dependen de la versión completa y del entorno. Se conserva la base.

## Notas por lenguaje

La comparación del 18 de noviembre de 2026 es histórica, sin corte ID/fecha. Se aplican los [criterios comunes](../../RATING_CRITERIA.md): diez primeros O 15% superior en todas las métricas requeridas y familias. Bajo 1024 KB solo tiempo; en otro caso ambas. Con 1–10 rivales del compilador exacto se sustituyen puestos por referencia min(3,count), margen 15% y al menos un tick mostrado para tiempo; se toma el mayor límite, no su suma. Se excluyen resultados AJENOS inferiores a 0.015 s antes de contar/elegir compiladores y comparar memoria; solo NUESTRO tiempo se limita inferiormente a 0.015 s. Compiladores actuales primero; sin rivales se registra recurso al mismo lenguaje histórico.

Comparación PyPy anterior: versión optimizada en Python: puesto de tiempo 33/50 y de memoria 1/50 en esta muestra comparable.

Los pares Python registran menos tiempo y más memoria. Un tic mostrado favorable no demuestra una aceleración general reproducible.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2068_games.cpp](2068_games.cpp) | G++ 13.2 x64 | games | O(n) | AC | 0.015 s | 124 KB | 11294416 |
| [2068_games.go](2068_games.go) | Go 1.14 x64 | games | O(n) | AC | 0.031 s | 1108 KB | 11294420 |
| [2068_games.java](2068_games.java) | Java 1.8 | games | O(n) | AC | 0.109 s | 480 KB | 11304044 |
| [2068_games.py](2068_games.py) | Python 3.12 x64 | games | O(n) | AC | 0.093 s | 388 KB | 11304045 |
| [2068_games.rs](2068_games.rs) | Rust 1.75 x64 | games | O(n) | AC | 0.015 s | 256 KB | 11304046 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2068_games_optimized.py](2068_games_optimized.py) | Python 3.12 x64 | games | O(N) | AC | 0.078 s | 756 KB | 11338274 |
| [2068_games_optimized.java](2068_games_optimized.java) | Java 1.8 | games | O(N) time; O(1) space | AC | 0.093 s | 320 KB | 11338273 |

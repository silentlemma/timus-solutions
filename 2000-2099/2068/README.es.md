# 2068. La paridad del número de divisiones

[Timus 2068](https://acm.timus.ru/problem.aspx?space=1&num=2068) · dificultad 108 · games

Problema original de Alexey Danilyuk, del Concurso Regional por Equipos de Programación de los Urales 2015.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Hay n montones de nueces, cada uno con un número impar de nueces. Dos
jugadores alternan turnos; una jugada divide un montón en tres montones
no vacíos, cada uno de nuevo con un número impar de nueces. Quien no
puede jugar pierde. Daenerys juega primero y luego Stannis. Hallar el
ganador con juego óptimo. Los límites son 1 segundo y 64 MB.

## Entrada

Un n impar, 1 ≤ n ≤ 777, y después n tamaños impares de montones entre
1 y 54321.

## Salida

`Daenerys` si ella gana, y `Stannis` en otro caso.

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
que el número de montones crece exactamente en dos, y el total de nueces
no cambia. El juego termina exactamente cuando cada montón tiene una
nuez: un montón de 3 o más nueces (impar) siempre se puede dividir como
1 + 1 + (a − 2). En ese momento hay tantos montones como nueces, de modo
que el número de jugadas es siempre (S − n) / 2, la suma de
(aᵢ − 1) / 2 sobre los montones.

Daenerys realiza las jugadas impares. Los ejemplos propios tienen 3,6 y 29 jugadas: Daenerys, Stannis, Daenerys. Las contribuciones del tercero son 5+8+2+10+4=29. Trabajo O(n).

## Soluciones optimizadas

`2068_games_optimized.py` sigue siendo un archivo para ambos intérpretes. Accepted exacto CPython 3.12 #11327048:0.078 s /696 KB; tiempo 5/50 cumple la regla común top 10/top 15%, sin comparar memoria por estar bajo 1024 KB. Su fila no tiene asterisco ni existe meta separada del lenguaje. Los mismos bytes exactos tienen PyPy 3.10 histórico #11325080:0.109 s /236 KB. Mantener cada pareja: nunca combinar 0.078 s con 236 KB. El ahorro anterior corresponde a PyPy; CPython actual 696 KB usa más que la base didáctica 388 KB. Intérpretes distintos y un tick de diferencia no aíslan os._exit ni la tokenización. Se conservan las bases.

`2068_games_optimized.java`. Conserva XOR de paridades ((montón−1)/2). Lee flujo estándar existente sin array adicional y escribe bytes fijos por System.out.write con flush. Evita codificación String usando flujo estándar normal, sin FileDescriptor. O(N) tiempo, espacio auxiliar constante.

Frente a `2068_games.java`: tiempo 0.109 s → 0.093 s; memoria 480 KB → 340 KB.

`2068_games_optimized.py`. Conserva el total fijo de movimientos: dividir añade dos montones, y uno de tamaño a aporta (a-1)//2 pasos hasta los unitarios. Solo importa la paridad de la suma. Aplica XOR a cada contribución al leer el entero, sin guardar todos los tokens de texto ni sumar el total completo. El lector de 65536 bytes mantiene bloques y un token incompleto; el juego usa un bit. Con tamaños acotados, tiempo O(N) y almacenamiento acotado independientemente de N. El programa independiente para el juez vacía stdout antes de os._exit(0), omitiendo la finalización normal del intérprete. Su propio Accepted acredita la mejora de memoria. El cambio de salida por sí solo no mejora la complejidad asintótica y su beneficio de ejecución no se garantiza en otras plataformas. La versión sencilla no cambia.

Frente a `2068_games.py`: tiempo 0.093 s → 0.109 s; memoria 388 KB → 236 KB.

## Notas por lenguaje

La comparación del 18 de noviembre de 2026 es histórica, sin corte ID/fecha. Se aplican los [criterios comunes](../../RATING_CRITERIA.md): diez primeros O 15% superior en todas las métricas requeridas y familias. Bajo 1024 KB solo tiempo; en otro caso ambas. Con 1–10 rivales del compilador exacto se sustituyen puestos por referencia min(3,count), margen 15% y al menos un tick mostrado para tiempo; se toma el mayor límite, no su suma. Se excluyen resultados AJENOS inferiores a 0.015 s antes de contar/elegir compiladores y comparar memoria; solo NUESTRO tiempo se limita inferiormente a 0.015 s. Compiladores actuales primero; sin rivales se registra recurso al mismo lenguaje histórico. Ni primer puesto separado ni mejora 30% son ya admisión.

Comparación PyPy anterior: `2068_games_optimized.py`: puesto de tiempo 33/50 y de memoria 1/50 en esta muestra comparable.

Cobertura guardada: C++124 KB cumple tiempo 1/114. Go 1108 KB exige AMBAS métricas aunque su referencia use 1020 KB: DOS rivales exactos Go 1.14 eligen SEGUNDO #9141452 (0.031 s /1020 KB), límites 0.046 s /1173.00 KB; propio 0.031 s /1108 KB cumple. Java optimizado 340 KB cumple tiempo 6/152; base 480 KB tiempo 32/152 falla. CPython optimizado 696 KB cumple tiempo 5/50, base didáctica 388 KB tiempo 20/50 falla. UN rival exacto Rust 1.75 #11232973 (0.046 s /216 KB) da límite temporal 0.062 s; propio 0.015 s /256 KB cumple SOLO TIEMPO. Los puestos ordinarios pequeños no sustituyen estas comparaciones obligatorias. Se reutilizan bases adecuadas sin copias; las didácticas no son objetivos de optimización.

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
| [2068_games_optimized.py](2068_games_optimized.py) | Python 3.12 x64 | games | O(N) | AC | 0.078 s | 696 KB | 11327048 |
| [2068_games_optimized.java](2068_games_optimized.java) | Java 1.8 | games | O(N) time; O(1) space | AC | 0.093 s | 340 KB | 11325849 |

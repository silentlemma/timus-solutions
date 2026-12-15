# 1401. Cubrir un tablero de lado potencia de dos con una casilla ausente

[Timus 1401](https://acm.timus.ru/problem.aspx?space=1&num=1401) · dificultad 159 · constructive

Problema original de Alex Samsonov, del Duodécimo Campeonato por Equipos de Programación para Escolares de la Región de Sverdlovsk, 15 de octubre de 2005.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Hay que cubrir un tablero de 2ⁿ × 2ⁿ, 1 ≤ n ≤ 9, al que le falta una
casilla, con piezas en forma de L de tres casillas. Se imprime el
tablero con 0 en la casilla quitada y el número de la pieza en cada una
de las demás, con las piezas numeradas de 1 a (4ⁿ − 1) / 3, o -1 si no
hay forma de cubrirlo.

Límite de tiempo: 2 segundos. Límite de memoria: 64 MB.

## Entrada

n y luego las coordenadas x (fila) e y (columna) de la casilla
quitada, con 1 ≤ x, y ≤ 2ⁿ; la casilla superior izquierda es (1, 1).

## Salida

2ⁿ líneas de 2ⁿ números. Se acepta cualquier recubrimiento.

## Comprobación

El verificador semántico lee exactamente 4ⁿ tokens enteros por orden de filas, ignorando espacio. Sólo el hueco lleva0; cada etiqueta1..(4ⁿ−1)/3 aparece tres veces formando una L en un cuadrado2×2. Acepta permutar etiquetas y otros recubrimientos válidos. Siempre hay solución, por lo que rechaza−1.

## Ejemplos

### Ejemplo 1

Entrada:

```
2
2 3
```

Salida:

```
2 2 3 3
2 1 0 3
4 1 1 5
4 4 5 5
```

## Solución

Divide el tablero en cuatro cuadrantes iguales. Solo uno contiene el hueco original o heredado. Coloca un trominó en L central que cubra una casilla central de cada uno de los otros tres cuadrantes. Ahora cada cuadrante tiene exactamente una casilla indisponible. Repite hasta celdas individuales en las versiones con pila, o cuadrados de dos por dos en las recursivas. Esto prueba que todo tablero válido admite cobertura y solo el hueco original queda a cero.

Cada pieza recibe una etiqueta nueva. El máximo es (4^9−1)/3=87381, por lo que dieciséis bits solos no bastan. La pila de profundidad mantiene O(n) cuadrantes pendientes. Trabajo y almacenamiento del tablero son O(4^n); con n≤9 cada entero tiene como máximo cinco cifras y el formato decimal tiene el mismo orden en este dominio acotado. Para etiquetas de anchura ilimitada habría que contar además sus cifras.

## Soluciones optimizadas

C++ divide cada etiqueta entre una parte baja de dieciséis bits y una alta de ocho. El tablero máximo estático ocupa768KiB incluso para n pequeño; la recursión tiene profundidadO(n). Un búfer fijo de dieciséisKiB emite bloques decimales sin guardar todo el texto. Java también recurre, cambia Scanner por StreamTokenizer y reutiliza un StringBuilder de una fila mediante BufferedWriter. Visitar cuadrantes en orden inverso conserva las etiquetas de la pila legible, aunque el comprobador admite cualquier numeración válida.

Go mantiene la pila explícita, cambia celdas int por int32 y reutiliza un segmento de bytes con strconv.AppendInt. Rust usa un tablero plano u32 y recursión con caso base directo de dos por dos. Forma cifras decimales en un búfer fijo de dieciséisKiB y escribe bloques por stdout bloqueado, sin formato genérico por número ni String completa. Python usa celdas array("I") de cuatro bytes en la plataforma del juez y un caso base directo de dos por dos; formatea una fila, vacía stdout y termina mediante os._exit(0). Calcula todas las etiquetas en ejecución, sin respuestas pregeneradas.

Los pares registrados de C++ y Go tienen igual tiempo mostrado y menor memoria; Java y Python mejoran ambas métricas. Rust tiene igual tiempo mostrado y menor memoria registrada que su base legible. Se conservan las bases legibles; compiladores, tiempos, memoria e identificadores exactos aparecen solo en las tablas.

## Notas por lenguaje

Los [criterios compartidos](../../RATING_CRITERIA.md) evalúan recibos reales con fuentes coincidentes; se omite memoria solo estrictamente por debajo de1024KB. La base pedagógica no necesita cumplir el objetivo optimizado. La base Rust supera su objetivo de memoria, por lo que sigue haciendo falta una implementación compacta apta.

Las bases C++, Java, Python y Rust conservan todo el texto decimal; Go lo transmite. Todas guardan el tablero. Java/Python recursivos retienen como máximo una fila formateada; Rust compacto transmite bloques acotados y C++ bloques acotados. Con n≤9 el espacio auxiliar total esO(4^n), másO(n) de recorrido. El arreglo máximo C++ es siempre512por512 y no se reduce para tableros pequeños. No se supone una cobertura única.

`tests/test_checker.py` comprueba coberturas pequeñas mediante búsqueda independiente de cobertura exacta, renumeración válida y salidas malformadas. Las suites completas ejecutan también todos los casos grandes generados indicados.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1401_constructive.cpp](1401_constructive.cpp) | G++ 13.2 x64 | constructive | O(4^n) | AC | 0.031 s | 3760 KB | 11286021 |
| [1401_constructive.go](1401_constructive.go) | Go 1.14 x64 | constructive | O(4^n) | AC | 0.031 s | 4732 KB | 11286022 |
| [1401_constructive.java](1401_constructive.java) | Java 1.8 | constructive | O(4^n) | AC | 0.203 s | 13044 KB | 11286024 |
| [1401_constructive.py](1401_constructive.py) | Python 3.12 x64 | constructive | O(4^n) | AC | 0.375 s | 10628 KB | 11286023 |
| [1401_constructive.rs](1401_constructive.rs) | Rust 1.75 x64 | constructive | O(4^n) | AC | 0.031 s | 4276 KB | 11286025 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1401_constructive_optimized.cpp](1401_constructive_optimized.cpp) | G++ 13.2 x64 | constructive | O(4^n) | AC | 0.031 s | 888 KB | 11326640 |
| [1401_constructive_optimized.go](1401_constructive_optimized.go) | Go 1.14 x64 | constructive | O(4^n) | AC | 0.031 s | 2136 KB | 11305934 |
| [1401_constructive_optimized.java](1401_constructive_optimized.java) | Java 1.8 | constructive | O(4^n) | AC | 0.125 s | 5600 KB | 11305935 |
| [1401_constructive_optimized.py](1401_constructive_optimized.py) | Python 3.12 x64 | constructive | O(4^n) board work/storage; O(n) recursion | AC | 0.218 s | 2016 KB | 11341192 |
| [1401_constructive_optimized.rs](1401_constructive_optimized.rs) | Rust 1.75 x64 | constructive | O(4^n) | AC | 0.031 s | 1092 KB | 11341148 |

# 1197. Cuántas casillas ataca un caballo solitario

[Timus 1197](https://acm.timus.ru/problem.aspx?space=1&num=1197) · dificultad 28 · implementation

Problema original del folclore, del Quinto Campeonato por Equipos de Programación para Escolares, 2 de marzo de 2002.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un caballo está solo en un tablero de ajedrez. Para cada una de las
`N ≤ 64` casillas dadas, hay que contar cuántas casillas del tablero
ataca el caballo desde ahí.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

La primera línea contiene N, 1 ≤ N ≤ 64. Cada una de las N líneas siguientes contiene una casilla: letra minúscula de columna a–h y cifra de fila 1–8.

## Salida

Para cada casilla, el número de casillas atacadas en su propia línea.

## Evaluación

Las pruebas comparan exactamente los tokens de respuesta e ignoran blancos y saltos de línea. El enunciado sigue exigiendo una línea por consulta; el comprobador de tokens no impone por sí solo ese formato.

## Ejemplos

### Ejemplo 1

Entrada:

```
4
b1
c2
h8
e5
```

Salida:

```
3
6
2
8
```

## Solución

El caballo tiene ocho saltos posibles: dos casillas en una dirección y
una en la perpendicular. Se prueban los ocho y se cuentan los que caen
dentro del tablero. `O(N)`.

Detalles a tener en cuenta:

- cerca de un borde o de una esquina solo algunos saltos quedan dentro
  del tablero, así que hay que comprobar las dos coordenadas de cada
  salto;
- la letra es la columna y la cifra la fila, pero el tablero es
  simétrico, así que confundirlas no cambia la respuesta.

Las respuestas se compararon con una solución escrita aparte en las 64
casillas.

## Soluciones optimizadas

**Java.** Java cuenta las mismas ocho jugadas de caballo factorizando elecciones independientes por eje. oneX/twoX cuentan los desplazamientos horizontales válidos de una/dos casillas; oneY/twoY hacen lo mismo en vertical. La respuesta es `oneX * twoY + twoX * oneY` y ambas formas son disjuntas. Elimina el bucle de saltos y arreglos bidimensionales sin una tabla de respuestas. Un búfer de 256 bytes lee coordenadas directamente. Cada respuesta tiene una cifra: el arreglo de salida ocupa exactamente 2*N bytes con saltos de línea. Tiempo O(N), almacenamiento de respuesta O(N), resto fijo. Conserva las bases de enumeración.

La solución optimizada en C++ lee con `getchar` en lugar de `iostream` y cuenta los saltos sin tabla. Un salto mueve una coordenada 1 y la otra 2, cada una en cualquier sentido, y las elecciones de las dos coordenadas son independientes; por eso la cuenta es `ways(x, 1) · ways(y, 2) + ways(x, 2) · ways(y, 1)`, donde `ways(p, s)` dice cuántos de `p - s` y `p + s` quedan dentro del tablero.

## Notas por lenguaje

Las bases enumeran las ocho jugadas de caballo. Go optimizado lee cada coordenada en dos bytes y escribe los recuentos con un búfer de bytes.

Las implementaciones básicas legibles ya proporcionan cobertura que cumple los criterios con fuentes verificadas para Python; esas familias no necesitan otro archivo rápido. Las tablas conservan el Accepted propio y las mediciones emparejadas de cada implementación restante.

Los tiempos de Go básico y optimizado en las tablas son iguales tras aplicar el mínimo compartido de 0,015 segundos. La entrega optimizada registra menos memoria, lo que justifica su papel; el tiempo mostrado inferior a un tic no demuestra por sí solo una aceleración.

Comparaciones de pares con el mínimo de tiempo compartido: C++: igual tiempo de comparación y menor memoria registrada; Java: menores tiempo y memoria registrados. Estas observaciones justifican los papeles conservados; el análisis y salida especializados añaden detalles de implementación, y ejecuciones aisladas no demuestran una aceleración causal reproducible.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1197_implementation.cpp](1197_implementation.cpp) | G++ 13.2 x64 | implementation | O(N) | AC | 0.001 s | 396 KB | 11283494 |
| [1197_implementation.go](1197_implementation.go) | Go 1.14 x64 | implementation | O(N) | AC | 0.015 s | 1072 KB | 11283496 |
| [1197_implementation.java](1197_implementation.java) | Java 1.8 | implementation | O(N) | AC | 0.093 s | 1576 KB | 11283500 |
| [1197_implementation.py](1197_implementation.py) | Python 3.12 x64 | implementation | O(N) | AC | 0.046 s | 328 KB | 11283499 |
| [1197_implementation.rs](1197_implementation.rs) | Rust 1.75 x64 | implementation | O(N) | AC | 0.015 s | 216 KB | 11283504 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1197_implementation_optimized.cpp](1197_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(N) | AC | 0.001 s | 84 KB | 11303578 |
| [1197_implementation_optimized.java](1197_implementation_optimized.java) | Java 1.8 | implementation | O(N) time; O(N) answer space | AC | 0.078 s | 192 KB | 11327340 |
| [1197_implementation_optimized.go](1197_implementation_optimized.go) | Go 1.14 x64 | implementation | O(N) | AC | 0.001 s | 908 KB | 11301829 |

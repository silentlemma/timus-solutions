# 1313. Píxeles en orden diagonal

[Timus 1313](https://acm.timus.ru/problem.aspx?space=1&num=1313) · dificultad 34 · implementation

Problema original con idea de Stanislav Vasiliev, preparado por Stanislav Vasiliev y Alexander Klepinin, del Octavo Campeonato Estudiantil por Equipos de Programación de los Urales, Ekaterimburgo, 11–16 de marzo de 2004.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Dada una imagen N × N (1 ≤ N ≤ 100), hay que imprimir sus píxeles por
diagonales: empezando en la esquina superior izquierda, una diagonal
tras otra, cada una desde su extremo inferior izquierdo hasta el
superior derecho. El ejemplo muestra el orden.

Límite de tiempo: 0,5 segundos. Límite de memoria: 64 MB.

## Entrada

Un entero N, 1 ≤ N ≤ 100, y N filas de N enteros entre 1 y 100.

## Salida

Los N² números en orden de diagonales, separados por espacio en blanco. Las implementaciones usan una línea.

## Comprobación

Comparación por tokens (`judging: tokens` en `tests/tests.json`): exactamente
N² píxeles en el orden requerido; los espacios y saltos no afectan la
comparación. Una sola línea es la presentación elegida, no una condición adicional de aceptación.

## Ejemplos

### Ejemplo 1

Entrada:

```
3
5 11 17
23 29 31
37 41 43
```

Salida:

```
5 23 11 37 29 17 41 31 43
```

## Solución

La diagonal s contiene las casillas cuya fila y columna suman s, para s
de 0 a 2N − 2. Recorrer una diagonal desde su casilla más baja hacia
arriba es tomar la fila i desde min(s, N − 1) hasta max(0, s − N + 1),
con columna s − i. `O(N²)`.

Todas guardan la matriz o referencias a sus tokens, sin recorrido en
flujo de espacio constante. Sean I los bytes de entrada, T los bytes
de tokens retenidos, Z la salida, H la línea más larga y B los búferes
acotados. C++ usa `O(N²+B)` y salida en flujo; Go sencillo usa
`O(N²+T+Z+B)`, Java `O(N²+T+Z+H+B)`. Python sencillo guarda tokens de split, la matriz de referencias y la salida unida;
el búfer bruto de read se libera tras split. Ambos Rust conservan además la String
completa de entrada. La cota máxima `O(I+N²+Z+B)` incluye la asignación temporal
de read/split en Python. Go rápido guarda entrada completa, fields y salida:
`O(I+N²+Z+B)`. Java rápido usa `O(N²+B)` con matriz de bytes y búferes
fijos. Python rápido usa O(I+N²+Z+B), incluyendo el pico temporal read/split y empaquetado. Después conserva matriz de bytes, tabla acotada de colores, diagonales y respuesta Unicode final. Con números de ancho
habitual acotado todas usan `O(N²)`. Incluyendo E/S, tiempo `O(I+N²+Z)`.

Detalles a tener en cuenta:

- las diagonales de la mitad inferior derecha son más cortas y terminan
  antes de la fila 0, de ahí la cota max(0, s − N + 1) (prueba 04);
- N = 1 es un solo píxel (prueba 02).

## Soluciones optimizadas

Java rápido sustituye `StringTokenizer` y la matriz String por análisis numérico manual y una matriz plana de bytes, y escribe cifras en un búfer de 1 KB. El recorrido no cambia.

Python rápido empaqueta valores numéricos en bytearray y libera tokens antes de construir la respuesta. Al subir a la derecha el índice baja N-1: un corte de bytes en C recoge una diagonal y una comprensión local selecciona textos Unicode de colores preparados. Unicode join forma cada diagonal y luego la respuesta completa de una línea, sin los descriptores de búfer por píxel de un gran bytes join. Las referencias temporales usan O(N); diagonales y respuesta final O(Z). N=1 se trata aparte. Lee y divide toda la entrada una vez, empaqueta con map(int, ...) y elimina los tokens antes de preparar colores.

**Go.** La base ya usa Scanner, strings de píxeles y strings.Join, no fmt. Esta versión lee todo mediante ioutil.ReadAll/bytes.Fields, convierte solo N, indexa un slice plano de tokens y añade sus bytes a un único búfer de salida. No convierte numéricamente los píxeles y conserva el recorrido.

**Rust.** Solo N pasa del analizador general a parse_integer::<usize>; el N válido es positivo. Los píxeles siguen como &str prestados en ambas versiones. Se conservan la String completa, la matriz de referencias, el vector de salida y join. La rama negativa del analizador genérico no se usa en esta tarea.

## Notas por lenguaje

- Todas convierten N a entero. Solo los píxeles quedan como texto en Go, Java y Python sencillos, ambos Rust y Go rápido. C++ y Java/Python rápidos convierten también los píxeles a números.

Los pares Rust registran un tic mostrado menos de tiempo y algo menos de memoria para la optimizada. Solo cambia la conversión de una dimensión acotada; las observaciones no aíslan su efecto ni demuestran una aceleración general reproducible.

Comparaciones de pares con el mínimo de tiempo compartido: Java: igual tiempo de comparación y menor memoria registrada; Python: igual tiempo de comparación y menor memoria registrada; Go: menores tiempo y memoria registrados. Estas observaciones justifican los papeles conservados; el análisis y salida especializados añaden detalles de implementación, y ejecuciones aisladas no demuestran una aceleración causal reproducible.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1313_implementation.cpp](1313_implementation.cpp) | G++ 13.2 x64 | implementation | O(N^2) | AC | 0.015 s | 244 KB | 11284904 |
| [1313_implementation.go](1313_implementation.go) | Go 1.14 x64 | implementation | O(N^2) | AC | 0.046 s | 1352 KB | 11303290 |
| [1313_implementation.java](1313_implementation.java) | Java 1.8 | implementation | O(N^2) | AC | 0.078 s | 1176 KB | 11284908 |
| [1313_implementation.py](1313_implementation.py) | Python 3.12 x64 | implementation | O(N^2) | AC | 0.046 s | 1744 KB | 11339743 |
| [1313_implementation.rs](1313_implementation.rs) | Rust 1.75 x64 | implementation | O(N^2) | AC | 0.031 s | 588 KB | 11284910 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1313_implementation_optimized.java](1313_implementation_optimized.java) | Java 1.8 | implementation | O(N^2) | AC | 0.078 s | 412 KB | 11335406 |
| [1313_implementation_optimized.py](1313_implementation_optimized.py) | Python 3.12 x64 | implementation | O(N^2) | AC | 0.046 s | 928 KB | 11339774 |
| [1313_implementation_optimized.go](1313_implementation_optimized.go) | Go 1.14 x64 | implementation | O(N^2) | AC | 0.001 s | 1248 KB | 11328649 |
| [1313_implementation_optimized.rs](1313_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(N^2) | AC | 0.015 s | 580 KB | 11328537 |

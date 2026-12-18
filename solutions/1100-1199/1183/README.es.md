# 1183. Completar una secuencia de paréntesis y corchetes con el mínimo de inserciones

[Timus 1183](https://acm.timus.ru/problem.aspx?space=1&num=1183) · dificultad 197 · dp

Problema original de Andrew Stankevich, del concurso regional ACM ICPC del noreste de Europa 2001–2002.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Dados hasta 100 caracteres de `(`, `)`, `[`, `]`, hay que imprimir una
secuencia correcta de paréntesis lo más corta posible que los contenga
como subsecuencia.

Una secuencia regular es vacía, concatenación de secuencias regulares,
o una regular rodeada de () o [] del mismo tipo. Cada apertura
se cierra con su tipo y anidamiento correcto. Una subsecuencia
se obtiene borrando caracteres sin reordenar los retenidos; aquí
solo se insertan caracteres.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

Los paréntesis en una línea, que puede estar vacía.

## Salida

Imprime en una línea cualquier solución válida de longitud mínima. Para una línea vacía de entrada, imprime una línea vacía.

## Evaluación

Tras quitar el espacio en blanco de los extremos, se comprueban el alfabeto, el anidamiento por tipo y la presencia de la subsecuencia original en orden. Solo la longitud debe coincidir con la referencia.

## Ejemplos

### Ejemplo 1

Entrada:

```
][(][
```

Salida:

```
[][()][]
```

## Solución

Sea `d[i][j]` el mínimo de inserciones para regularizar `s[i..j)`.
El intervalo vacío cuesta cero; un símbolo, uno. Para intervalos mayores,
prueba envolver `d[i+1][j−1]` si los extremos forman una pareja de apertura
y cierre, y todas las divisiones `d[i][k]+d[k][j]`, `i<k<j`.

Las parejas de una secuencia regular no se cruzan. Un óptimo no necesita
dos símbolos insertados emparejados entre sí: quitarlos mantiene regularidad
y la subsecuencia original. Si el primer símbolo original no tiene pareja
original, complétalo como singleton y divide. Si la tiene, es el último
original (envolver) o uno anterior (dividir tras él). El no cruce hace
independientes las partes. Inducción por longitud prueba la recurrencia;
guardar la elección reconstruye una supersecuencia óptima sin perder letras.
Tiempo `O(n³)`, espacio `O(n²)`, `n≤100`.

Lee una línea completa, incluida la vacía, cuya salida también es vacía.
Se permite cualquier respuesta regular mínima con la entrada como subsecuencia.
Las cinco bases Accepted guardan decisiones; Python reconstruye con pila
explícita y los otros lenguajes con recursión de profundidad a lo sumo `n`.

## Soluciones optimizadas

C++ almacena los costes en bytes porque completar cada símbolo por separado requiere a lo sumo 100 inserciones. Cuando el coste iguala la longitud del intervalo módulo dos se deja de buscar divisiones, pues el resultado siempre tiene longitud par. La reconstrucción recupera las transiciones solo con los costes. Go conserva ambas tablas y escribe un búfer de bytes sin formato. Ambos registraron menos memoria a igual tiempo.

## Notas por lenguaje

Todas las versiones usan O(n³) tiempo y O(n²) espacio. La reconstrucción produce como máximo 2n caracteres. Las versiones básicas de Java, Python y Rust ya cumplen el objetivo.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1183_dp.cpp](1183_dp.cpp) | G++ 13.2 x64 | dp | O(N^3) time; O(N^2) space | AC | 0.015 s | 460 KB | 11283343 |
| [1183_dp.go](1183_dp.go) | Go 1.14 x64 | dp | O(N^3) time; O(N^2) space | AC | 0.031 s | 1232 KB | 11283344 |
| [1183_dp.java](1183_dp.java) | Java 1.8 | dp | O(N^3) time; O(N^2) space | AC | 0.078 s | 616 KB | 11283347 |
| [1183_dp.py](1183_dp.py) | Python 3.12 x64 | dp | O(N^3) time; O(N^2) space | AC | 0.078 s | 876 KB | 11283345 |
| [1183_dp.rs](1183_dp.rs) | Rust 1.75 x64 | dp | O(N^3) time; O(N^2) space | AC | 0.001 s | 308 KB | 11283349 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1183_dp_optimized.cpp](1183_dp_optimized.cpp) | G++ 13.2 x64 | dp | O(N^3) time; O(N^2) space | AC | 0.015 s | 80 KB | 11308418 |
| [1183_dp_optimized.go](1183_dp_optimized.go) | Go 1.14 x64 | dp | O(N^3) time; O(N^2) space | AC | 0.031 s | 1116 KB | 11331012 |

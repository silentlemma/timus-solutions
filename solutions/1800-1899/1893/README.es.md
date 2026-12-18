# 1893. Clasificar un asiento según su fila

[Timus 1893](https://acm.timus.ru/problem.aspx?space=1&num=1893) · dificultad 60 · implementation

Problema original de Denis Dublennykh, de la subregión oriental del NEERC 2011.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Clasificar un asiento válido mediante su número de fila y su letra.
La distribución depende de la fila:

| Filas | Letras de asientos en orden | Pasillos entre |
| --- | --- | --- |
| 1–2 | A B C D | A/B y C/D |
| 3–20 | A B C D E F | B/C y D/E |
| 21–65 | A B C D E F G H J K | C/D y G/H |

El primer y el último asiento de cada fila están junto a una ventana.
Los asientos a ambos lados de un pasillo están junto a ese pasillo.
Escribir `window` si está junto a una ventana; en otro caso, `aisle`
si está junto a un pasillo, o `neither` para los demás asientos.
La clasificación de ventana tiene prioridad.

Los límites son 1 segundo y 64 MB.

## Entrada

Un identificador de asiento: el número de fila seguido inmediatamente
por su letra mayúscula, por ejemplo `3C`. La fila está entre 1 y 65
y la letra es válida para esa fila. Las filas de clase económica
omiten la letra I.

## Salida

Escribir una sola palabra: `window`, `aisle` o `neither`.

## Evaluación

Las salidas se comparan como secuencias de tokens.

## Ejemplos

### Ejemplo 1

Entrada:

```
4D
```

Salida:

```
aisle
```

### Ejemplo 2

Entrada:

```
18F
```

Salida:

```
window
```

### Ejemplo 3

Entrada:

```
42J
```

Salida:

```
neither
```

## Solución

La fila es el número antes del último carácter, y el asiento es la
última letra. El avión tiene tres disposiciones, y cada una fija qué
asientos dan a una ventana y cuáles a un pasillo:

| Filas | `window` | `aisle` | `neither` |
| --- | --- | --- | --- |
| 1–2 | A D | B C | ninguno |
| 3–20 | A F | B C D E | ninguno |
| 21–65 | A K | C D G H | B E F J |

En las filas 1–2 los asientos A y D tocan una ventana y un pasillo; la
ventana tiene prioridad, así que son `window`. `O(1)`.

Detalles a tener en cuenta:

- la disposición cambia después de las filas 2 y 20;
- en las filas 21–65 no hay asiento I.

La clasificación usa O(1) tiempo y O(1) espacio auxiliar: fila, letra y cadenas fijas no crecen. Una designación canónica válida tiene hasta tres caracteres, por lo que analizarla también tiene cotas constantes. Si L denota todos los bytes de entrada, ambos Python y Rust leen todo en O(L) y retienen O(L) texto/bytes. C++/Go/Java con Scanner guardan un token y búferes de biblioteca: cota total conservadora O(L), datos del clasificador O(1). C++ con scanf y Java byte a byte solo requieren estado escalar. Esto separa dominio fijo del problema de lectura/almacenamiento de entrada.

## Soluciones optimizadas

Las tres versiones optimizadas conservan los planos y la prioridad de ventana. Python lee toda la entrada como bytes, analiza el prefijo numérico y compara el último byte sin decodificar. Usa salida normal del intérprete. Se conserva la base textual legible; son cambios de entrada/salida sin garantía portable de rendimiento.

C++ sustituye iostream y cadenas por scanf("%d%c") y puts. La letra sigue inmediatamente a los dígitos, como garantiza la entrada. Java reemplaza Scanner y cadenas por acumulación escalar byte a byte del número y la letra siguiente. No hay salida anticipada ni generador de tablas.

Go y Rust básicos ya cubren la versión rápida y se reutilizan sin copias optimizadas idénticas. Los C++/Java/Python sencillos distintos quedan por claridad, aunque sus tiempos actuales no superen el umbral rápido.

Comparaciones registradas: C++: menos tiempo y memoria; Java: menos tiempo y memoria; Python: menos tiempo y memoria. Son observaciones de mediciones emparejadas del juez, no garantía de aceleración portable.

## Notas por lenguaje

La [política común](../../RATING_CRITERIA.md) rige todas las familias: solo tiempo bajo 1024 KB estrictos, ambas métricas en otro caso. Se excluyen tiempos ajenos inferiores a 0.015 s antes del recuento; empates comparten puesto. Grupos exactos de 1–10 reemplazan ranking ordinario por referencia seleccionada y la mayor tolerancia relativa/de tick prescrita. Son cohortes completas guardadas, no ranking recién consultado, sin corte por ID/fecha.

C++ y Java optimizados cumplen la política común. Su memoria está bajo el umbral de exención y solo se compara tiempo. Se conservan las bases legibles para enseñanza; esas versiones didácticas separadas no necesitan cumplir el objetivo de rapidez.

Python, Go y Rust tienen cobertura conforme a la política común. Las bases Go y Rust cubren ambos papeles; la base Python legible se conserva junto a la alternativa de bytes que cumple. Los grupos pequeños del mismo compilador usan la referencia definida. Go compara tiempo y memoria; Rust y Python están bajo el umbral que exime memoria.

Puede derivarse una clasificación independiente del dibujo de asientos y pasillos sin copiar los conjuntos de letras del código. Los asientos exteriores priorizan ventana; en turista no hay I y B/E/F/J son neither. El ejecutor por tokens comprueba casos guardados de límites con sus respuestas esperadas; no enumera todos los asientos válidos.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1893_implementation.cpp](1893_implementation.cpp) | G++ 13.2 x64 | implementation | O(1) classification time/space; O(L) total upper bound | AC | 0.031 s | 348 KB | 11291153 |
| [1893_implementation.go](1893_implementation.go) | Go 1.14 x64 | implementation | O(1) classification time/space; O(L) total upper bound | AC | 0.031 s | 1104 KB | 11291155 |
| [1893_implementation.java](1893_implementation.java) | Java 1.8 | implementation | O(1) classification time/space; O(L) total upper bound | AC | 0.156 s | 1580 KB | 11291159 |
| [1893_implementation.py](1893_implementation.py) | Python 3.12 x64 | implementation | O(1) classification time/space; O(L) total upper bound | AC | 0.109 s | 468 KB | 11291157 |
| [1893_implementation.rs](1893_implementation.rs) | Rust 1.75 x64 | implementation | O(1) classification time/space; O(L) total upper bound | AC | 0.046 s | 228 KB | 11291163 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1893_implementation_optimized.cpp](1893_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(1) classification time/space; O(L) read upper bound | AC | 0.015 s | 120 KB | 11303647 |
| [1893_implementation_optimized.java](1893_implementation_optimized.java) | Java 1.8 | implementation | O(1) classification time/space; O(L) read upper bound | AC | 0.109 s | 380 KB | 11303785 |
| [1893_implementation_optimized.py](1893_implementation_optimized.py) | Python 3.12 x64 | implementation | O(1) classification time/space; O(L) total upper bound | AC | 0.078 s | 436 KB | 11302157 |

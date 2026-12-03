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

Las tres optimizaciones conservan planos y prioridad de ventana. Python lee toda entrada en bytes, analiza la fila del prefijo y compara un corte final de un byte sin decodificar. Usa salida normal del intérprete y conserva la base textual. Su Accepted #11302157 (CPython 3.12) es 0.078 s / 436 KB frente a base #11291157 a 0.109 s / 468 KB. Son observaciones emparejadas de fuentes intactos, no nuevo envío ni garantía portátil; decide la política común, sin meta separada de lenguaje.

C++ cambia iostream/string por scanf("%d%c") y puts; la letra sigue inmediatamente a las cifras según formato. Optimizada #11303647: 0.015 s / 120 KB, base #11291153: 0.031 s / 348 KB. Java acumula fila byte a byte y toma la letra siguiente, sustituyendo Scanner/string: #11303785 a 0.109 s / 380 KB frente a #11291159 a 0.156 s / 1580 KB. Cada par procede de un Accepted; reloj/carga no prueban aceleración causal permanente. Sin salida anticipada ni generador de tablas.

Go y Rust básicos ya cubren la versión rápida y se reutilizan sin copias optimizadas idénticas. Los C++/Java/Python sencillos distintos quedan por claridad, aunque sus tiempos actuales no superen el umbral rápido.

## Notas por lenguaje

La [política común](../../RATING_CRITERIA.md) rige todas las familias: solo tiempo bajo 1024 KB estrictos, ambas métricas en otro caso. Se excluyen tiempos ajenos inferiores a 0.015 s antes del recuento; empates comparten puesto. Grupos exactos de 1–10 reemplazan ranking ordinario por referencia seleccionada y la mayor tolerancia relativa/de tick prescrita. No hay primer puesto aparte, meta propia del lenguaje ni dispensa por mejora del 30%. Son cohortes completas guardadas, no ranking recién consultado, sin corte por ID/fecha.

C++ tiene 194 actuales tras excluir 57 registros sub-0.015 s. Compacta tiempo 1/195 pasa, base 141/195 falla. Ambas bajo 1024 KB: la memoria no determina admisión. Java tiene 199: compacta tiempo 26/200 cumple ceil(0.15·200)=30, y sus 380 KB implican solo tiempo. Base 0.156 s / 1580 KB queda docente, sin afirmar cobertura rápida.

Python tiene 90 familiares actuales (61 CPython 3.12, 29 PyPy 3.10): compacta 1/91 pasa, base 52/91 falla en tiempo. Ambas bajo 1024 KB; el puesto de memoria compacto 30/91 es descriptivo, no obligatorio para pasar tiempo. Go tiene cinco exactos: tercero #10183271 a 0.031 s / 1016 KB permite 0.046 s / 1168.40 KB; nuestro 0.031 s / 1104 KB compara ambas y pasa. Rust tiene dos exactos: segundo #11198684 a 0.046 s / 92 KB permite 0.062 s; nuestro 0.046 s / 228 KB pasa solo tiempo. Sin fallback ni excepción cualitativa. No se añaden estrellas a bases docentes separadas; fuentes y pares de métricas/IDs Accepted intactos.

La verificación deriva la respuesta del dibujo físico de asientos/pasillos, sin copiar conjuntos de letras del programa, y cubre los 566 asientos válidos. Los extremos dan ventana incluso junto al pasillo. Turista omite I y B/E/F/J son neither. Se verifican LF/CRLF/sin salto final y todos los casos guardados con este clasificador independiente.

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

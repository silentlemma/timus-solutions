# 1305. Envolvente convexa

[Timus 1305](https://acm.timus.ru/problem.aspx?space=1&num=1305) · dificultad 704 · geometry

Problema original del Segundo Campeonato Estudiantil por Equipos de Programación de los Urales, Ekaterimburgo, 3–4 de abril de 1998.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Dados N puntos, 1 ≤ N ≤ 100 000, con coordenadas enteras de 0 a 1000 (los
puntos pueden repetirse), hay que construir su «envolvente convexa
regular»: el menor conjunto convexo que los contiene cuyo borde es una
poligonal cerrada con cada lado paralelo a un eje o a 45° de los ejes.
Se imprimen sus vértices en sentido antihorario, cada uno una vez,
desde cualquier vértice, sin tres vértices consecutivos (de forma
cíclica) en una recta.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

N y luego N líneas con x seguido de y, separados por espacios.

## Salida

Los vértices, uno por línea: x seguido de y, separados por espacios.
No se imprime la cantidad ni se repite el vértice inicial.

## Evaluación

La envolvente es única, pero su recorrido puede empezar en cualquier
vértice. El verificador acepta la lista esperada de vértices girada
hasta cualquier punto de inicio.

## Ejemplos

### Ejemplo 1

Entrada:

```
5
1 1
5 1
5 4
1 4
3 2
```

Salida:

```
1 1
5 1
5 4
1 4
```

## Solución

Un lado de la envolvente solo puede ir en una de ocho direcciones, así
que su normal exterior es una de (1, 0), (1, 1), (0, 1), (−1, 1) y sus
opuestas. El menor conjunto convexo con esos lados es la intersección
del semiplano más ajustado para cada normal:

minX ≤ x ≤ maxX, minY ≤ y ≤ maxY, minS ≤ x + y ≤ maxS, minD ≤ x − y ≤ maxD.

Una pasada por los puntos halla estos ocho extremos. Yendo en sentido
antihorario desde el lado inferior, cada vértice es donde una recta
paralela a un eje se cruza con una diagonal, por ejemplo
(minS − minY, minY) y (maxD + minY, minY) en los extremos del lado
inferior. Los ocho vértices tienen coordenadas enteras. Cada una de las
ocho rectas toca un punto real, así que los vértices siempre salen en
este orden, pero un lado puede tener longitud cero, y entonces sus dos
vértices coinciden. Los vecinos iguales (también al dar la vuelta) se
funden, y no hace falta limpiar más: los lados que quedan apuntan en
direcciones distintas de las ocho, cada uno girando a la izquierda
respecto al anterior, así que ningún vértice queda en medio de un lado
recto. Un punto o un segmento es lo que queda cuando desaparecen todos
los lados menos ninguno o dos.

El trabajo geométrico tarda `O(N)`; el procesamiento completo tarda
`O(I+N)` para I bytes de entrada con espacios. Hay como máximo ocho
vértices. Sean B los búferes de E/S acotados y H la longitud máxima de
una línea en bytes. C++, Go y Java sencillos usan `O(B)` de espacio
auxiliar. Python sencillo conserva tokens y listas de x, y, sumas y
diferencias: `O(I+N+B)`. Rust sencillo conserva la String de entrada
y el Vec de puntos: `O(I+N+B)`. C++, Go, Java y Rust optimizados usan
`O(B)`. Python optimizado retiene una línea y sus palabras separadas:
`O(H+B)`. Con un punto por línea y números de ancho acotado es `O(1)`;
los espacios arbitrarios pueden aumentar H. La cantidad de esquinas
y el tamaño de salida siempre son acotados.

Detalles a tener en cuenta:

- un solo punto, aunque se repita, se imprime una vez (pruebas 02 y
  03);
- puntos en una recta en una de las ocho direcciones dan un segmento de
  dos vértices (pruebas 04 y 05), pero cualquier otra pendiente se
  ensancha en un polígono de verdad (prueba 06);
- varios vértices seguidos pueden coincidir, como en cada punta del
  rombo de la prueba 09, donde los lados paralelos a los ejes miden 0.

Un oráculo independiente con racionales exactos cruza todos los pares
de las ocho rectas de apoyo, descarta intersecciones inviables y calcula
su envolvente convexa ordinaria. Se ejecutan ambos main reales de Python
sobre los 511 subconjuntos no vacíos de una cuadrícula 3 × 3 y 300
conjuntos con semilla fija. Todos los casos guardados y generados y las
salidas de cada lenguaje se contrastan con esa envolvente, aceptando
rotaciones cíclicas y tratando aparte puntos y segmentos.

## Notas por lenguaje

- Las versiones sencillas en C++, Go y Java guardan solo los ocho extremos al leer; Python y Rust
  leen primero todos los puntos, lo que también cabe de sobra.

## Soluciones optimizadas

Todas las versiones usan los mismos ocho límites de apoyo y eliminan
vecinos cíclicos repetidos. C++ sustituye `scanf` y el vector dinámico
por un lector `fread` de 8192 bytes y un `std::array` de ocho elementos
con `std::unique`. Go sustituye `Scanner`/`Atoi` y `fmt` por lectura
de bytes con búfer y `strconv.AppendInt` sobre un array de salida de
128 bytes. Java sustituye `StreamTokenizer` y `ArrayList<int[]>` por
un lector de 8192 bytes, dos arrays de coordenadas y omisión de
duplicados cíclicos; conserva su `StringBuilder` acotado. Python
sustituye el split completo y cuatro listas de N enteros por un
generador de líneas/palabras, pares en flujo y comparaciones escalares;
retiene la línea actual y sus palabras. Rust sustituye la String de
entrada, el Vec de puntos y las pasadas repetidas por análisis decimal
con `BufReader::bytes`, extremos escalares y un array fijo de esquinas.
La envolvente es la misma, con un posible primer vértice distinto.
La medición de Python usa menos memoria y más tiempo.

Python 3.12 x64, envío 11319476. Tiempo 0,093 → 0,156 s, memoria 25612 → 540 KB.

G++ 13.2 x64, envío 11319478. Tiempo 0,093 → 0,015 s, memoria 180 → 88 KB.

Rust 1.75 x64, envío 11319507. Tiempo 0,015 → 0,015 s, memoria 3692 → 204 KB.

Go 1.14 x64, envío 11319554. Tiempo 0,031 → 0,015 s, memoria 1664 → 908 KB.

Java 1.8, envío 11322001. Tiempo 0,109 → 0,062 s, memoria 492 → 400 KB.

**Envíos de las versiones sencillas en Timus**

G++ 13.2 x64 №11322246 · Go 1.14 x64 №11322247 · Java 1.8 №11322248 · Python 3.12 x64 №11322250 · Rust 1.75 x64 №11322251.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1305_geometry.cpp](1305_geometry.cpp) | G++ 13.2 x64 | geometry | O(N) | AC | 0.093 s | 180 KB | 11322246 |
| [1305_geometry.go](1305_geometry.go) | Go 1.14 x64 | geometry | O(N) | AC | 0.031 s | 1664 KB | 11322247 |
| [1305_geometry.java](1305_geometry.java) | Java 1.8 | geometry | O(N) | AC | 0.109 s | 492 KB | 11322248 |
| [1305_geometry.py](1305_geometry.py) | Python 3.12 x64 | geometry | O(N) | AC | 0.093 s | 25612 KB | 11322250 |
| [1305_geometry.rs](1305_geometry.rs) | Rust 1.75 x64 | geometry | O(N) | AC | 0.015 s | 3692 KB | 11322251 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1305_geometry_optimized.py](1305_geometry_optimized.py) | Python 3.12 x64 | geometry | O(N) | AC | 0.156 s | 540 KB | 11319476 |
| [1305_geometry_optimized.cpp](1305_geometry_optimized.cpp) | G++ 13.2 x64 | geometry | O(N) | AC | 0.015 s | 88 KB | 11319478 |
| [1305_geometry_optimized.rs](1305_geometry_optimized.rs) | Rust 1.75 x64 | geometry | O(N) | AC | 0.015 s | 204 KB | 11319507 |
| [1305_geometry_optimized.go](1305_geometry_optimized.go) | Go 1.14 x64 | geometry | O(N) | AC | 0.015 s | 908 KB | 11319554 |
| [1305_geometry_optimized.java](1305_geometry_optimized.java) | Java 1.8 | geometry | O(N) | AC | 0.062 s | 400 KB | 11322001 |

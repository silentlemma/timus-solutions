# 1301. Cubo en el laberinto

[Timus 1301](https://acm.timus.ru/problem.aspx?space=1&num=1301) · dificultad 720 · bfs

Problema original del Segundo Campeonato Estudiantil por Equipos de Programación de los Urales, Ekaterimburgo, 3–4 de abril de 1998.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un cubo del tamaño de una casilla está sobre un campo X × Y
(2 ≤ X, Y ≤ 10). Cada movimiento lo hace rodar sobre una arista a una
casilla vecina; no puede rodar a través de una pared ni salir del
campo. Hay que hallar el mínimo de movimientos que llevan el cubo de la
casilla (A, B) a la (C, D) con la misma cara arriba que al principio, o
indicar que es imposible.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

X e Y, luego A y B, luego C y D. Después, opcionalmente, una línea `v`
seguida de pares `N M`, cada uno una pared entre las casillas (N, M) y
(N + 1, M), y una línea `h` seguida de pares `N M`, cada uno una pared
entre (N, M) y (N, M + 1).

## Salida

El número de movimientos, o `No solution`.

## Comprobación

Comparación por tokens (`judging: tokens` en `tests/tests.json`). Éxito:
un entero; fracaso: dos tokens con caso exacto `No solution`. Los espacios
entre tokens no afectan la comparación.

## Ejemplos

### Ejemplo 1

Entrada:

```
3 3
1 1
3 3
v
1 2
h
2 1
```

Salida:

```
4
```

## Solución

La orientación completa de un cubo tiene 24 estados, pero solo importa
una cara: la que empieza arriba. Dónde está ahora (arriba, abajo,
norte, sur, este u oeste) cambia con cada vuelta según una regla fija.
Rodar hacia el este, por ejemplo, lleva arriba al este, el este abajo,
abajo al oeste y el oeste arriba, y deja quietos el norte y el sur.

Así que el estado es (casilla, lado de la cara marcada), como mucho
10 · 10 · 6 = 600 estados, y una búsqueda en anchura desde
(A, B, arriba) halla el camino más corto a (C, D, arriba). Cada pared
bloquea el paso en ambos sentidos. Seis estados por celda y cuatro
movimientos dan tiempo y espacio auxiliar de estados/cola `O(X·Y)`.
Capacidad real `S=12`: C++/Go/Java sencillos usan `O(S²+X·Y+B)` con
búferes B; Java retiene además una línea de longitud H. Python retiene
tokens, paredes y BFS: `O(I+X·Y)`, I bytes de entrada. Rust retiene
entrada y referencias a tokens restantes: `O(I+S²+X·Y)`. Java/Go
rápidos tienen colas fijas de `6S²=864` estados: `O(S²+B)`. Java
guarda int codificados; Go uint16, 14 palabras uint64 de visita y
máscaras de pared de bytes. Hay como máximo 600 estados lógicos. Leer
añade `O(I)` tiempo e inicializar la rejilla `O(S²)`; con el formato
acotado indicado, la cota usual al escalar la rejilla es `O(X·Y)`.

Detalles a tener en cuenta:

- el inicio puede ser la meta: 0 movimientos (prueba 02);
- la casilla correcta con la cara equivocada arriba no cuenta. En un
  pasillo recto la cara marcada queda arriba solo si el desplazamiento es
  múltiplo de 4, así que un pasillo de longitud 2 o 3 no tiene solución (pruebas 04 y
  08), y uno de longitud 4 sí (prueba 09);
- incluso una casilla vecina puede exigir un rodeo: 3 movimientos en un
  campo abierto de 2 × 2 (prueba 03);
- cualquiera de las secciones de paredes puede faltar.

Una búsqueda independiente gira normales de seis caras etiquetadas
en 3D, enumera 24 orientaciones y comprueba cada respuesta. El main Python
real coincide además en las 256 configuraciones de paredes/inicio/meta
de 2×2 y 120 campos aleatorios con semilla fija: son pruebas aparte en el host.

## Soluciones optimizadas

La aprobación cualitativa anterior de `1301_bfs_optimized.go` se ha revalidado individualmente frente a `1301_bfs.cpp` con las restricciones y la regla de comprobación actuales. Ambos hashes de fuentes Accepted siguen iguales y candidato y referencia superaron las pruebas actuales del repositorio. El registro privado guarda el vínculo actualizado al enunciado. Esta evidencia corresponde a ese fuente; no asigna un puesto numérico ni aprueba todas las implementaciones distintas.

Go sigue la cara que era la superior y ejecuta BFS por capas. En cada casilla una máscara indica las caras visitadas y otra indica los muros. Go 1.14 x64, envío 11322929. Tiempo 0,015 → 0,015 s, memoria 1160 → 296 KB.

### Nuevas versiones aceptadas

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

`1301_bfs_optimized.java` conserva BFS de seis lados, paredes y objetivo
de distancia mínima. La base usa BufferedReader y StringTokenizer,
no Scanner. GoalInput con 4096 bytes sustituye esa capa, convierte
enteros directamente y crea tokens de cadena para marcadores/coordenadas
cuando se solicitan. También sustituye ArrayDeque<int[]> por int[864],
codificando `(x*SIZE+y)*SIDES+side` y decodificando al extraer, sin
reservar un array de tres int por estado. Ambas versiones aún usan
System.out.println: no se eliminó Formatter. EOF sigue estable sin
salto final; se conserva la base.

Accepted #11328648 (Java 1.8): **0.062 s / 456 KB**. Comparación archivada: `1301_bfs.java` (Java 1.8) — 0.109 s / 528 KB (#11321840).

## Notas por lenguaje

- Las secciones de paredes se leen palabra a palabra, así que la forma
  de la entrada (saltos de línea, espacios de más) no importa.

**Envíos de las versiones sencillas en Timus**

G++ 13.2 x64 №11321838 · Java 1.8 №11321840 · Python 3.12 x64 №11321841 · Rust 1.75 x64 №11321842.

La auditoría guardada ligada a fuentes carece de referencia Go válida.
Su asterisco conservado indica ranking desconocido, no fallo demostrado
ni admisión por ahorro. Ambos Go tienen Accepted exacto. C++ cumple
ranking temporal ordinario; ambos Java el límite `0.109 s` de ocho
rivales del compilador, Python `0.093 s` de cuatro y Rust `0.046 s`
de uno. Los [criterios compartidos](../../RATING_CRITERIA.md) por debajo de 1024 KB
solo exigen tiempo. Una revisión cualitativa futura debe ligarse
aparte; se preservan bytes y pares Accepted.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1301_bfs.cpp](1301_bfs.cpp) | G++ 13.2 x64 | bfs | O(X * Y) | AC | 0.015 s | 184 KB | 11321838 |
| [1301_bfs.go](1301_bfs.go) | Go 1.14 x64 | bfs | O(X * Y) | AC | 0.015 s | 1160 KB | 11322052 |
| [1301_bfs.java](1301_bfs.java) | Java 1.8 | bfs | O(X * Y) | AC | 0.109 s | 528 KB | 11321840 |
| [1301_bfs.py](1301_bfs.py) | Python 3.12 x64 | bfs | O(X * Y) | AC | 0.062 s | 648 KB | 11321841 |
| [1301_bfs.rs](1301_bfs.rs) | Rust 1.75 x64 | bfs | O(X * Y) | AC | 0.015 s | 236 KB | 11321842 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1301_bfs_optimized.go](1301_bfs_optimized.go) \* | Go 1.14 x64 | bfs | O(X * Y) | AC | 0.015 s | 296 KB | 11322929 |
| [1301_bfs_optimized.java](1301_bfs_optimized.java) | Java 1.8 | bfs | O(X * Y) | AC | 0.062 s | 456 KB | 11328648 |

\* Accepted; ranking numérico desconocido por falta de referencia comparable válida.

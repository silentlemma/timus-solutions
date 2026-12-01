# 1486. Cuadrados iguales

[Timus 1486](https://acm.timus.ru/problem.aspx?space=1&num=1486) · dificultad 620 · hashing

Problema original de Vladimir Yakovlev, del Campeonato de la Universidad Estatal de los Urales, 7 de octubre de 2006.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

En una matriz N × M de letras minúsculas (1 ≤ N, M ≤ 500) hay que hallar
el mayor K tal que dos cuadrados K × K distintos (pueden solaparse, pero
no coincidir) sean iguales, y escribir K y sus esquinas superiores
izquierdas, o 0 si no hay dos casillas iguales.

Límite de tiempo: 2 segundos. Límite de memoria: 128 MB.

## Entrada

N y M, y luego N filas de M letras.

## Salida

K y luego las dos esquinas como fila y columna, o solo 0. Las coordenadas empiezan en 1: la casilla superior izquierda es (1, 1). Se acepta cualquier pareja máxima válida.

## Comprobación

El verificador exige el K máximo de la referencia. Para K = 0 solo admite ese entero. En otro caso exige exactamente cinco enteros: K y dos esquinas superiores izquierdas distintas, numeradas desde 1. Ambos cuadrados K por K deben quedar dentro de la matriz y coincidir letra por letra. Se acepta cualquier pareja máxima válida, no necesariamente las coordenadas de referencia.

## Ejemplos

### Ejemplo 1

Entrada:

```
3 5
abcab
defde
abcab
```

Salida:

```
2
1 1
1 4
```

## Solución

Dos cuadrados K × K distintos e iguales contienen dos cuadrados
(K − 1) × (K − 1) distintos e iguales, sus partes superiores
izquierdas. Así que la existencia de una pareja de tamaño K es monótona
en K, y la búsqueda binaria halla el mayor K en unas nueve
comprobaciones.

Una comprobación calcula el hash de todos los cuadrados K × K en
`O(NM)`: un hash rodante sobre cada fila da el hash de cada ventana de K
letras, y un segundo hash rodante, con otra base, recorre cada columna
de esos hashes de fila. Cuadrados iguales dan hashes iguales. Los hashes
se ordenan y las claves iguales se verifican letra a letra. Esto evita
falsas coincidencias, pero las colisiones pueden ocultar una pareja.
Sin colisiones, `O(NM log(NM) log min(N, M))`.

Sean P = NM, L = min(N, M) y Q = (N-K+1)(M-K+1) para un tamaño comprobado. Los hashes rodantes de C++, Go sencillo, Java y Rust usan O(P) palabras auxiliares. Con el coste habitual O(Q log(Q+1)) de ordenación y sin comparaciones fallidas por colisiones, el tiempo total es O(P log(P+1) log(L+1)). Es una cota práctica condicionada, no una garantía determinista del peor caso.

C++, Go sencillo y Rust comprueban como máximo Q parejas de claves adyacentes por tamaño; cada comparación directa puede leer K² celdas. Java vuelve a recorrer el arreglo completo de Q claves para cada clave repetida distinta que investiga. Si investiga D claves, añade O(DQ) a los hashes, la ordenación y O(QK²) de verificación directa. Ambos efectos, incluida la posible ordenación cuadrática de primitivas en Java, caben en la cota conservadora O(P² log(L+1)). Comparar letras impide falsos positivos, pero las colisiones de hashes modulares fijos aún pueden ocultar una pareja verdadera, como se indicó antes.

Go optimizado usa clases exactas de cuatro esquinas, O(P) palabras auxiliares y O(log(L+1)) pasadas de refinamiento/búsqueda. Con O(1) sondeos esperados tarda O(P log(L+1)); la mezcla determinista fija no garantiza esa cota. La agrupación en sondeo lineal puede exigir O(P) sondeos por candidato, dando O(P² log(L+1)) en el peor caso sin alterar la igualdad exacta.

Python también usa clases exactas, pero inicializa una tabla directa de B = 2^20 entradas para bloques de dos por dos y llama a `extend` para ciertas parejas. Sea E el trabajo total de copia/comparación de caracteres en esas llamadas. Con sondeos constantes esperados tarda O(B + P log(L+1) + E); una cota determinista conservadora es O(B + P² log(L+1) + E). Como máximo O(log(L+1)) extensiones requieren cada una O(L² log(L+1)) trabajo de caracteres, por lo que E = O(L² log²(L+1)) es una cota segura. El espacio auxiliar O(B + P) incluye matriz, etiquetas actuales/siguientes, posiciones activas y tablas; los cortes temporales de extensión ocupan como máximo O(L) bytes. Descartar clases únicas y extender antes suele reducir el trabajo real, pero no elimina estos términos.

Detalles a tener en cuenta:

- los dos cuadrados pueden solaparse, como en un tablero de ajedrez,
  donde los mejores cuadrados están a un paso (prueba 07);
- si ninguna letra se repite, la respuesta es solo 0 (pruebas 02, 03,
  05);
- una matriz cuadrada de una sola letra solo admite K = N − 1, porque dos
  cuadrados N × N coincidirían; una alargada admite min(N, M) (gen4,
  prueba 06).

## Soluciones optimizadas

Go clasifica los cuadrados por las clases de sus cuatro esquinas, como Python. La tabla de direccionamiento abierto compara las cuatro etiquetas, de modo que una colisión no mezcla clases distintas. El envío 11317159 tardó 0,062 s y usó 6296 KB frente a 0,734 s y 27468 KB en la base.

## Notas por lenguaje

- Los demás lenguajes juntan dos hashes módulo 10⁹ + 7 y 998244353 en
  una clave de 64 bits.

- Python numera los cuadrados de forma exacta en lugar de hacerles hash.
  Cada cuadrado de 2 × 2 recibe el número de su clase, un cuadrado de
  lado 2s la clase de sus cuatro cuadrados de esquina de lado s, y los
  cuadrados cuya clase tiene un solo miembro se descartan, porque ningún
  cuadrado repetido mayor los tiene como esquina. Tras el mayor lado p =
  2ʲ con repetición, una búsqueda binaria entre p y 2p numera cada
  cuadrado K × K por sus cuatro esquinas de lado p, que se solapan y lo
  cubren. Las clases viven en tablas de direccionamiento abierto sobre
  arreglos planos que comparan los cuatro números, así que ninguna
  colisión puede dar una respuesta errónea. Se ejecuta con PyPy, 0,41 s
  y 21 MB en el juez; versiones anteriores con hashes rodantes excedían
  el límite de 2 s en las pruebas 10 y 23 del juez, y una con un
  diccionario por grupo excedía los 128 MB en la prueba 23.

**Envíos de las versiones sencillas en Timus**

G++ 13.2 x64 №11321843 · Java 1.8 №11321844 · PyPy 3.10 x64 №11322025 · Rust 1.75 x64 №11321847.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1486_hashing.cpp](1486_hashing.cpp) | G++ 13.2 x64 | hashing | O(P log(P+1) log(L+1)) typical; O(P² log(L+1)) worst | AC | 0.234 s | 7908 KB | 11321843 |
| [1486_hashing.go](1486_hashing.go) | Go 1.14 x64 | hashing | O(P log(P+1) log(L+1)) typical; O(P² log(L+1)) worst | AC | 0.734 s | 27468 KB | 11322053 |
| [1486_hashing.java](1486_hashing.java) | Java 1.8 | hashing | O(P log(P+1) log(L+1)) typical; O(P² log(L+1)) worst | AC | 0.656 s | 17868 KB | 11321844 |
| [1486_hashing.py](1486_hashing.py) | PyPy 3.10 x64 | hashing | O(B + P log(L+1) + E) expected; see bounds | AC | 0.421 s | 20876 KB | 11322025 |
| [1486_hashing.rs](1486_hashing.rs) | Rust 1.75 x64 | hashing | O(P log(P+1) log(L+1)) typical; O(P² log(L+1)) worst | AC | 0.156 s | 7960 KB | 11321847 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1486_hashing_optimized.go](1486_hashing_optimized.go) | Go 1.14 x64 | hashing | O(P log(L+1)) expected; O(P² log(L+1)) worst | AC | 0.062 s | 6296 KB | 11317159 |

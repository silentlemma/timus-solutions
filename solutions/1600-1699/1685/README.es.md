# 1685. Descifrar un recorrido por puntos medios

[Timus 1685](https://acm.timus.ru/problem.aspx?space=1&num=1685) · dificultad 184 · strings

Problema original de Eugene Krokhalev, del X Campeonato Abierto Individual de la Universidad Estatal de los Urales, 28 de febrero de 2009.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un texto se cifra escribiendo su carácter central (el número
(1 + n) div 2 de n), luego cifrando la parte a su izquierda y después
la parte a su derecha. Dada la línea cifrada, recuperar el texto.

Límite de tiempo: 0,5 segundos. Memoria: 64 MB. La longitud n puede ser cero; en un intervalo no vacío de longitud par se toma el central izquierdo.

## Entrada

Una línea de a lo sumo 20000 caracteres: letras latinas, espacios y
signos de puntuación.

## Salida

Escribir el texto original seguido de un salto de línea, también para una línea vacía. Conservar todos los espacios originales, incluidos los iniciales y finales.

## Evaluación

El verificador exige una línea ASCII terminada en LF o CRLF. Codifica la respuesta y compara los bytes con la entrada, incluidos los espacios de ambos extremos. Las pruebas cubren la línea vacía, intervalos pares anidados y la longitud máxima.

## Ejemplos

### Ejemplo 1

Entrada:

```
 aRed iths!
```

Salida:

```
Read  this!
```

### Ejemplo 2

Entrada:

```
   A, B! ?
```

Salida:

```
  A, B!  ?
```

## Solución

El cifrado recorre las posiciones del texto en un orden fijo: el centro
de un rango, luego el rango izquierdo, luego el derecho. Ese orden solo
depende de n, así que se reproduce y se coloca el i-ésimo carácter
cifrado en la i-ésima posición visitada. Con rangos lo..hi numerados
desde 0, el centro es (lo + hi) div 2. Una pila explícita sustituye la
recursión, aunque su profundidad es solo de unos log n. `O(n)`.

Espacio auxiliar: entrada y salida contienen O(n) caracteres. La pila didáctica mantiene O(log(n+1)+1) intervalos, no O(n): hermanos derechos pendientes de un camino equilibrado. También apila vacíos, procesando `2n+1` intervalos en total sin tenerlos todos vivos. C++ usa vector de pares enteros, Go pares de int nativo, Rust pares i64. Python añade n referencias de la lista y la cadena join. Java asigna `2n+1` objetos int[] pequeños durante toda la ejecución, con solo un número logarítmico pendiente, además de entrada/salida y String final. Rust `String::from_utf8` consume el Vec de salida sin exigir otra copia del contenido. Tiempo didáctico O(n), espacio auxiliar total O(n+1), incluido el caso vacío.

Trampas:

- la línea puede empezar o acabar con espacios, que son caracteres del
  texto: solo se quita el salto de línea;
- el texto puede contener varios espacios seguidos (test 05).

Las pruebas del verificador admiten tanto LF como CRLF. Rechazan la ausencia del salto final, las líneas adicionales y los cambios en los espacios de los extremos.

## Soluciones optimizadas

Las tres variantes sustituyen la pila de pares por recursión. El centro izquierdo de un intervalo no vacío [lo, hi) es (lo + hi − 1) div 2. Cada hijo tiene como máximo la mitad de la longitud. Incluso con 20000 caracteres hay a lo sumo 16 llamadas simultáneas contando la hoja vacía. El recorrido cuesta O(n+1) tiempo y O(1+log(n+1)) espacio de pila.

C++ usa un búfer estático de entrada de 20003 bytes con sitio para CRLF y el terminador, y escribe la parte ocupada de un arreglo estático de 20000 bytes. Rust usa la biblioteca de C para leer y escribir bytes y decodifica en segmentos del segundo de dos arreglos locales de 20000 bytes cada uno. Java lee una línea y rellena directamente un arreglo de caracteres sin reservar objetos por intervalo.

## Notas por lenguaje

En las mediciones de las tablas C++ usa menos memoria con el mismo tiempo. Java y Rust mejoran ambas cifras. Las versiones básicas de Go y Python ya cumplen los criterios. El alfabeto ASCII del problema permite contar las posiciones en bytes.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1685_strings.cpp](1685_strings.cpp) | G++ 13.2 x64 | strings | O(n) | AC | 0.015 s | 388 KB | 11288861 |
| [1685_strings.go](1685_strings.go) | Go 1.14 x64 | strings | O(n) | AC | 0.031 s | 1228 KB | 11288862 |
| [1685_strings.java](1685_strings.java) | Java 1.8 | strings | O(n) | AC | 0.109 s | 1672 KB | 11288864 |
| [1685_strings.py](1685_strings.py) | Python 3.12 x64 | strings | O(n) | AC | 0.078 s | 536 KB | 11288863 |
| [1685_strings.rs](1685_strings.rs) | Rust 1.75 x64 | strings | O(n) | AC | 0.062 s | 248 KB | 11288865 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1685_strings_optimized.cpp](1685_strings_optimized.cpp) | G++ 13.2 x64 | strings | O(n) | AC | 0.015 s | 112 KB | 11307312 |
| [1685_strings_optimized.java](1685_strings_optimized.java) | Java 1.8 | strings | O(n) | AC | 0.093 s | 668 KB | 11307316 |
| [1685_strings_optimized.rs](1685_strings_optimized.rs) | Rust 1.75 x64 | strings | O(n) | AC | 0.046 s | 88 KB | 11325106 |

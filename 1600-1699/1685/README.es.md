# 1685. Ortografía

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

El manifiesto usa `judging: exact`, implementado como `output.rstrip() == expected.rstrip()`. Compara espacios iniciales e internos, mayúsculas y puntuación, pero ignora todo blanco final: puede omitir espacios finales decodificados o el salto final obligatorio sin fallar. Siguen siendo requisitos del problema y se comprueban aparte con pruebas de ida y vuelta byte a byte. Los dos ejemplos son propios; los anteriores quedan como pruebas 10 y 11.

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
   A,!B  
```

Salida:

```
  A, B!  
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

Pruebas locales aparte codifican independientemente un texto conocido y comparan el resultado byte a byte, incluidos espacios y salto final.

## Soluciones optimizadas

La solución optimizada en C++ lee la línea con `fgets` en un búfer
estático de 20003 bytes, suficiente para 20000 caracteres, un retorno de
carro, un salto de línea y el cero final, y llena un arreglo estático de
salida de 20000 bytes que imprime con `fwrite`, en lugar de
`std::string` e `iostream`. Reproduce el orden con recursión simple
sobre intervalos semiabiertos en lugar de un vector de pares, ya que la
profundidad es como mucho unos 15 niveles para 20000 caracteres:
[1685_strings_optimized.cpp](1685_strings_optimized.cpp).

La solución optimizada en Java reproduce el orden con recursión simple
sobre intervalos semiabiertos, de como mucho unos 15 niveles para
20000 caracteres, en lugar de un `ArrayDeque` que reserva dos rangos
`int[]` por cada carácter: [1685_strings_optimized.java](1685_strings_optimized.java).

Para n≤20000 la recursión equilibrada tiene como máximo 16 llamadas activas, incluida una base vacía. C++ reserva siempre 20003+20000=40003 bytes estáticos de contenido, incluso para líneas cortas, más O(log(n+1)+1) marcos y stdio. Java mantiene String de entrada, arreglo de n caracteres y marcos; println(char[]) evita construir explícitamente otro String de salida. Rust reserva siempre dos arreglos automáticos de 20000 bytes (40000 bytes de contenido) más marcos. Estas capacidades fijas siguen el máximo del enunciado y difieren de memoria dinámica de longitud real. Todas las versiones conservan espacios y añaden salto final.

### Mejora medida

Las mediciones emparejadas describen diferencias históricas de recursos, sin definir admisión actual. Se conservan fuentes sencillas. Una reducción negativa indica mayor coste. La cobertura actual se explica abajo.

- `1685_strings_optimized.cpp`: reducción de tiempo +0.00%; reducción de
  memoria +71.13%; base: `1685_strings.cpp`.

- `1685_strings_optimized.java`: reducción de tiempo +14.68%; reducción
  de memoria +60.05%; base: `1685_strings.java`.

`1685_strings_optimized.rs`. Conserva una línea codificada y reproduce centro-izquierda-derecha por recursión equilibrada sobre secciones de salida. Mantiene espacios iniciales y finales, eliminando solo CR/LF. Dos arreglos fijos de 20000 bytes reemplazan String, salida dinámica y pila explícita de intervalos. Cada carácter se visita una vez: tiempo O(n). Almacenamiento explícito de 40000 bytes y O(log(n+1)) marcos recursivos; el límite del enunciado justifica las capacidades. La versión Rust lee y escribe mediante el entorno de C, sin conservar un String de entrada decodificada ni construir un String de salida con formato. Se conserva la fuente sencilla con Accepted.

Frente a `1685_strings.rs`: tiempo 0.062 s → 0.046 s; memoria 248 KB → 88 KB.

## Notas por lenguaje

Se aplican [criterios comunes](../../RATING_CRITERIA.md), sin primer puesto aparte ni admisión por mejora 30%. Salvo Go y Java didáctico, todas las filas usan menos de 1024 KB y comparan solo tiempo. Ambas C++ cumplen (tiempo 1/68); Java cubre con la alternativa recursiva (4/125). Java didáctico falla la meta conjunta de puestos y queda por claridad/corrección.

Go tiene dos rivales de versión exacta: segundo #10517455 (0.031 s /1292 KB), límites 0.046 s /1485.80 KB; nuestros 0.031 s /1228 KB cumplen ambos. CPython tiene ocho: tercero #11125646 (0.078 s /832 KB), límite temporal 0.093 s; nuestros 0.078 s /536 KB cumplen solo tiempo. El top diez ordinario no sustituye estas comparaciones pequeñas. Rust no tiene rival actual, pero tres de versiones antiguas del mismo lenguaje; ambas versiones cumplen puesto temporal ordinario 4/4, sin excepción por muestra vacía o mejora. Bases C++/Go/Python/Rust cubren sin copias idénticas; alternativas distintas conservadas. Pares Accepted/compilador/tiempo/memoria y marcas intactos.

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

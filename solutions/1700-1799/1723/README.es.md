# 1723. Subcadena más frecuente

[Timus 1723](https://acm.timus.ru/problem.aspx?space=1&num=1723) · dificultad 62 · strings

Problema original de Ivan Burmistrov (preparado por Olga Soboleva), del Concurso Regional de Programación por Equipos de los Urales 2009.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Límite de tiempo: 0.5 segundos. Memoria: 64 MB.

Cada subcadena de una palabra dada es un hechizo, y su fuerza es el
número de veces que aparece en la palabra, contando las apariciones
solapadas. Imprimir un hechizo de fuerza máxima.

## Entrada

Una palabra no vacía de a lo sumo 50 letras latinas minúsculas.

## Salida

Cualquier hechizo de fuerza máxima.

## Comprobación

El manifiesto usa comprobador propio. Se exige un único token no vacío que sea subcadena de entrada. Cuenta apariciones solapadas desde cada posición e iguala el conteo de la respuesta esperada. Cualquier óptimo empatado vale, incluso de varias letras; ignora blancos exteriores, rechaza tokens extra y no usa tolerancia numérica. Confía en la fuerza de la referencia. Los casos fijos usan respuestas guardadas y los generados la base C++ demostrada. Enumerar subcadenas permite validar optimalidad independientemente, pero no es una comprobación adicional de este ejecutor.

## Ejemplos

### Ejemplo 1

Entrada:

```
pqrpqrpqr
```

Salida:

```
pqr
```

## Solución

Cada aparición de una subcadena no vacía empieza en una aparición distinta de su primera letra. Su frecuencia no supera la de esa letra; una letra más frecuente alcanza el máximo entre todas las subcadenas. Contar 26 letras y elegir cualquier máximo. Los solapamientos no rompen esta inyección: tres `aba` en `abababa`, pero cuatro `a`. En nuestro ejemplo `pqr` aparece tres veces, empatando con `p`, `q`, `r`; también es óptima.

n≤50 longitud, A=26 alfabeto fijo, I entrada física. Conteos didácticos O(n+A) tiempo; O(n) en tablas toma A constante y entrada compacta I=O(n). C++/Go guardan palabra y A contadores, O(n+A) espacio. Java Scanner retiene palabra y crea arreglo temporal de n caracteres toCharArray(), pico algorítmico O(n+A), más búferes/biblioteca/runtime. Python Counter se construye desde cadena temporal y guarda hasta A entradas; most_common(1) selecciona un máximo, sin ordenar todo. O(n+A) incluye entrada; contador solo O(A). Rust conserva String completo y A contadores, O(I+A). Una letra más salto requiere salida constante. Cotas de datos, no predicciones RSS del juez.

## Soluciones optimizadas

C++ cuenta durante getchar(), sin guardar palabra: O(I+A) tiempo y O(A) auxiliar, más búferes estándar fijos. Java usa System.in.read(), máximo online y salida de dos bytes. Sus 26 contadores byte con signo son seguros: cada uno≤50<128; O(I+A) tiempo/O(A) espacio, sin Scanner, palabra ni toCharArray(). Python retiene bytes tras strip y hace word.count para las 26 letras: O(I+An) tiempo, pico O(I+n+A) por read/strip; O(n) con entrada compacta y A constante. Sustituye asignaciones Counter por recorridos de bytes en C, sin ser streaming de espacio constante. max elige primer máximo alfabético; otras versiones pueden elegir otro empate.

## Notas por lenguaje

C++/Go entrada de palabra normal; Java base Scanner y arreglo char temporal; Python base Counter, rápido conteo de bytes; Rust guarda stdin completo y recorta extremos. Streaming C++/Java ignora separadores no letras. Equivalentes en palabra ASCII minúscula legal con CRLF/EOF, índices seguros. Un empate puede ser subcadena larga aunque programas impriman una letra. Go/Rust existentes ya cumplen, sin duplicados rápidos.

Los [criterios compartidos](../../RATING_CRITERIA.md) se aplican a todas las familias, con solo tiempo bajo 1024 KB y la referencia/tick en muestras pequeñas del mismo compilador. Java optimizado proporciona cobertura válida y se conserva la base didáctica. Las bases Go y Rust ya cumplen sin copias optimizadas idénticas.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1723_strings.cpp](1723_strings.cpp) | G++ 13.2 x64 | strings | O(n) | AC | 0.015 s | 352 KB | 11303504 |
| [1723_strings.go](1723_strings.go) | Go 1.14 x64 | strings | O(n) | AC | 0.031 s | 1068 KB | 11289348 |
| [1723_strings.java](1723_strings.java) | Java 1.8 | strings | O(n) | AC | 0.125 s | 1556 KB | 11303505 |
| [1723_strings.py](1723_strings.py) | Python 3.12 x64 | strings | O(n) | AC | 0.078 s | 404 KB | 11289349 |
| [1723_strings.rs](1723_strings.rs) | Rust 1.75 x64 | strings | O(n) | AC | 0.031 s | 228 KB | 11289353 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1723_strings_optimized.cpp](1723_strings_optimized.cpp) | G++ 13.2 x64 | strings | O(n) | AC | 0.015 s | 84 KB | 11303635 |
| [1723_strings_optimized.java](1723_strings_optimized.java) | Java 1.8 | strings | O(N) time; 26 byte counters | AC | 0.109 s | 308 KB | 11327830 |
| [1723_strings_optimized.py](1723_strings_optimized.py) | Python 3.12 x64 | strings | O(n) | AC | 0.078 s | 372 KB | 11335678 |

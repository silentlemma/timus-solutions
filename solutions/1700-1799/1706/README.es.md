# 1706. Mensaje cifrado 2

[Timus 1706](https://acm.timus.ru/problem.aspx?space=1&num=1706) · dificultad 674 · strings

Problema original de Dmitry Ivankov, del XIII Campeonato de los Urales de Programación Competitiva, 4 de abril de 2009.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Dada una cadena s de longitud n y una clave k < n, para cada posición
i se toman los k caracteres que empiezan en i, volviendo al principio
de s al llegar al final, y se cuentan las subcadenas no vacías
distintas de esa ventana. Imprimir los n conteos.

Límite de tiempo: 3 segundos. Memoria: 64 MB.

## Entrada

k (1 ≤ k ≤ 1000) en la primera línea y s en la segunda: letras latinas
minúsculas, con longitud n, k < n ≤ 4000.

## Salida

Los n conteos separados por espacios.

## Evaluación

El manifiesto usa `judging: tokens`: compara exactamente n tokens decimales en orden de inicio circular, ignorando blancos separadores y saltos finales. Orden distinto, valores ausentes/extra, ceros iniciales o signos más no coinciden; sin tolerancia flotante. Pruebas independientes enumeran conjuntos de subcadenas pequeñas y usan autómata de sufijos para ventanas grandes. Ejemplo propio; anterior conservado 13.

## Ejemplos

### Ejemplo 1

Entrada:

```
3
aabca
```

Salida:

```
5 6 6 5 3
```

## Solución

Repetimos s para que cada ventana sea un tramo simple [a, a + k).
Cada subcadena distinta de una ventana se cuenta en su inicio j más a
la izquierda. Desde j, la ventana contiene las longitudes
1 … a + k − j, y una longitud ya está tomada justo cuando algún inicio
anterior j′ de la ventana, a ≤ j′ < j, comparte con j al menos esa
cantidad de caracteres. Así, el conteo de la ventana es la suma sobre
j de max(0, a+k-j-best[j]), donde best[j] es el prefijo común más largo
de j con un inicio anterior; se limita el aporte completo a cero.

Fórmula exacta: `sum(max(0, a+k-j-best[j]) for j in range(a,a+k))`. Se limita cada diferencia completa, no best[j]. Un prefijo puede salir de la ventana: queda una letra y best[j]=2, aporte 0, no−1. Equivale a limitar la longitud duplicada al sufijo restante. Primer inicio sin anteriores, best[a]=0.

Espacio didáctico: cuatro copias del texto, common[k], best[n+3 k] y n respuestas: O(n+k) entradas más entrada/salida. C++/Java prefijos 32 bits/respuestas 64; Go/Rust x64 actual prefijos de ancho nativo; Python referencias/enteros de listas, no celdas compactas. Java añade StringBuilders/char[]/salida; Python/Rust didáctico reúnen cadenas, C++/Go escriben con búferes. Total O(n+k+B) con B caracteres de salida; respuesta≤k(k+1)/2≤500500 tiene≤6 dígitos y B≤7 n.

Rust optimizado asigna M=n+2 k−2 bytes de texto, k u16 prefijos, M u16 máximos y n u32 respuestas más entrada/BufWriter. Fusiona actualizar prefijo y contar, sin segunda pasada. Go mismo recorrido corto/fusionado pero reservas fijas:4032 bytes entrada,6000 texto,1000 u16 common,6000 u16 best,4000 int nativos y 28000 salida;84032 bytes de contenido x64 incluso entrada pequeña. M≤5998, actualizaciones por prefijo≤n+k−1≤4999 caben u16; respuesta≤500500 y sin matriz n×k.

Recorremos a de derecha a izquierda. Cuando a pasa a ser el extremo
izquierdo de una ventana, a cada best[j] solo se suma un inicio
anterior nuevo, el propio a, así que best[j] sube hasta lcp(a, j) para
j = a + 1 … a + k − 1. Estos prefijos salen del paso anterior:
lcp(a, a + d) vale lcp(a + 1, a + 1 + d) + 1 si coinciden los
caracteres en a y a + d, y 0 si no, de modo que basta un arreglo
indexado por la distancia d. Cada paso cuesta O(k), y el recorrido
empieza en a = n + 2 k para que los prefijos de hasta longitud k
ya sean exactos. Tiempo `O((n + k) · k)`,
memoria `O(n + k)`.

Trampas:

- las ventanas dan la vuelta al final de s; cuatro copias de s
  mantienen todas las comparaciones del recorrido dentro del texto;
- un autómata de sufijos por ventana también sirve, pero cuesta unos
  n · k pasos del autómata con transiciones por 26 letras;
- k = 1 da un 1 en cada posición (test 02).

Pruebas independientes cuentan conjuntos literales de subcadenas pequeñas y estados de autómata de sufijos para grandes, sin comparar solo dos copias de la misma recurrencia LCP.

## Soluciones optimizadas

PyPy reutiliza los prefijos comunes al desplazar la ventana y resuelve directamente las cadenas constantes y las ventanas de longitud uno. El envío 11318443 tardó 0.171 s y usó 3140 KB frente a 1.703 s y 1112 KB en la base.

Python/PyPy distingue next_equal[position], próxima misma letra, construido al revés con 26 posiciones cercanas. Cada inicio visita solo letras iguales dentro de ventana, no toda distancia. common[d] se prolonga solo si updated[d]==start+1; si no, la diagonal anterior omitida tuvo discrepancia y reinicia en 1. covered_until[j]=j+best[j] guarda extremo absoluto duplicado, inicialmente j; suma max(0,end-covered_until[j]). La suma final aún visita toda posición: peor O((n+k)k), no algoritmo subcuadrático nuevo.

Texto corto M=n+2 k−2 recortado de≤3 copias porque k<n. next_equal/covered_until tienen M entradas, common/updated k, nearest 26 y answer n; quedan objetos/referencias y salida unida B. Cadenas constantes o k=1 devuelven [k]*n: ventana constante tiene exactamente k subcadenas distintas.

Rust reutiliza los prefijos comunes al desplazar la ventana y resuelve directamente las cadenas constantes y las ventanas de longitud uno. El envío 11317312 tardó 0.031 s y usó 264 KB frente a 0.031 s y 396 KB en la base.

**Envíos de las versiones sencillas en Timus**

G++ 13.2 x64 №11318452 · Java 1.8 №11321788.

La versión de Go reutiliza las longitudes de los prefijos comunes al desplazar la ventana. Las longitudes caben en 16 bits y las respuestas se escriben en un solo búfer. Go 1.14 x64, envío 11320883. Tiempo 0,031 → 0,031 s, memoria 1308 → 900 KB.

## Notas por lenguaje

Se usan [criterios comunes](../../RATING_CRITERIA.md). C++260 KB/Java 948 KB solo tiempo, puestos ordinarios 3/32 y 1/12 cumplen. Rust un rival exacto #10716799(1.187 s /652 KB), límite efectivo 1.36505 s; ambas fuentes Rust bajo 1024 KB con 0.031 s cumplen solo tiempo. Antigua afirmación de fallo Rust obsoleta. Bases C++/Java/Rust pueden cubrir sin copias idénticas; alternativas distintas quedan.

Go y Python/PyPy carecen de rivales elegibles aun ampliando versiones del mismo lenguaje: numéricos desconocidos. Go/PyPy optimizados exactos tienen aprobaciones cualitativas frente al C++ Accepted exacto, revalidadas privadamente para esta descripción. Se conservan dos marcas Go/PyPy, desconocido no fallo medido. PyPy/CPython son versiones distintas: históricos 0.171 s /3140 KB PyPy y 1.703 s /1112 KB CPython son ejecuciones emparejadas distintas, no benchmark controlado del mismo runtime. Accepted/compilador/tiempo/memoria intactos.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1706_strings.cpp](1706_strings.cpp) | G++ 13.2 x64 | strings | O((n + k) k) | AC | 0.031 s | 260 KB | 11318452 |
| [1706_strings.go](1706_strings.go) | Go 1.14 x64 | strings | O((n + k) k) | AC | 0.031 s | 1308 KB | 11322038 |
| [1706_strings.java](1706_strings.java) | Java 1.8 | strings | O((n + k) k) | AC | 0.125 s | 948 KB | 11321788 |
| [1706_strings.py](1706_strings.py) | Python 3.12 x64 | strings | O((n + k) k) | AC | 1.703 s | 1112 KB | 11322039 |
| [1706_strings.rs](1706_strings.rs) | Rust 1.75 x64 | strings | O((n + k) k) | AC | 0.031 s | 396 KB | 11322041 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1706_strings_optimized.py](1706_strings_optimized.py) \* | PyPy 3.10 x64 | strings | O((n + k) k) | AC | 0.171 s | 3140 KB | 11318443 |
| [1706_strings_optimized.rs](1706_strings_optimized.rs) | Rust 1.75 x64 | strings | O((n + k) k) | AC | 0.031 s | 264 KB | 11317312 |
| [1706_strings_optimized.go](1706_strings_optimized.go) \* | Go 1.14 x64 | strings | O((n + k) k) | AC | 0.031 s | 900 KB | 11320883 |

\* Accepted. Go/PyPy no tienen rivales elegibles: numéricos desconocidos. Aprobaciones cualitativas privadas ligadas a fuentes; conservar marcas no afirma fallos medidos.

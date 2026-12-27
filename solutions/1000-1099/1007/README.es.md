# 1007. Corregir un error en palabras de código con suma de control

[Timus 1007](https://acm.timus.ru/problem.aspx?space=1&num=1007) · dificultad 406 · math

Problema original del Campeonato de la Universidad Estatal de los Urales 1997.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Cada palabra enviada es una cadena de `N` caracteres `0`/`1`
(`4 ≤ N ≤ 1000`) cuyo **peso** —la suma de las posiciones, contando desde 1,
de sus unos— es divisible entre `N + 1` (el peso 0 también vale). Cada palabra
sufre en el camino como mucho uno de estos cambios:

- un `0` se reemplaza por `1`;
- se borra un carácter;
- se inserta un carácter (`0` o `1`) en cualquier posición.

Dadas las palabras recibidas, imprime las enviadas. La palabra enviada
siempre queda determinada de forma única.

Límite de tiempo: 2 segundos. Límite de memoria: 64 MB.

## Entrada

`N` y luego como mucho 2001 palabras recibidas, una por línea. La entrada
puede contener además espacios y líneas vacías de sobra.

## Salida

Las palabras enviadas en el orden de la entrada, una por línea.

## Evaluación

La comprobación local compara las palabras línea por línea en el orden de entrada. Ignora los espacios alrededor de cada palabra y el espacio en blanco final. Rechaza dos palabras en una misma línea.

## Ejemplos

### Ejemplo 1

Entrada:

```
5
00000
10101
1011
111000
```

Salida:

```
00000
10001
11011
11100
```

### Ejemplo 2

Entrada:

```
6   

001100  
   10101


0100110 
110111

```

Salida:

```
001100
101101
010010
110011
```

## Solución

Sea `m = N + 1`, `w` el peso de la palabra recibida y `L` su longitud.

- `L = N`: o la palabra está intacta (`w ≡ 0`), o un `0` en la posición `p`
  se volvió `1`, lo que sumó exactamente `p`; entonces `p = w mod m` y el
  carácter de la posición `p` vuelve a ser `0`.
- `L = N - 1` (un borrado): insertar un dígito `d` en la posición `i` suma
  `d·i` más uno por cada `1` a su derecha, porque estos se desplazan una
  posición. Se recorre `i = L+1, L, ..., 1`, llevando la cuenta de unos a la
  derecha, y se toman los primeros `i` y `d` con
  `w + ones_right + d·i ≡ 0 (mod m)`.
- `L = N + 1` (una inserción): borrar el carácter `d` de la posición `i` resta
  `d·i` y uno por cada `1` a la derecha. El mismo recorrido de derecha a
  izquierda encuentra `i` con `w - ones_right - d·i ≡ 0 (mod m)`.

Son los códigos de Varshamov–Tenengolts, que corrigen un borrado o una
inserción (y, aquí, un cero convertido en uno): dos palabras enviadas
distintas nunca dan la misma palabra recibida, así que cualquier posición que
deje el peso correcto da la palabra enviada. Cada palabra se procesa en
`O(N)`, toda la entrada en `O(longitud total)`.

Sea `S` la longitud total de entrada. C++ sencillo acumula toda la salida;
Java, Python y Rust conservan toda la entrada y/o salida, con espacio
auxiliar `O(S + N)`. Go sencillo procesa una palabra cada vez, usando
`O(N)` de trabajo más búferes de escáner y E/S de tamaño fijo.

Detalles a tener en cuenta:

- Las palabras se separan por saltos de línea; leer tokens también admite espacios y líneas vacías adicionales.
- en un borrado puede faltar el último carácter: hay que probar también la
  posición tras el final;
- una fuerza bruta que reconstruye y vuelve a pesar cada palabra candidata es
  `O(N^2)` por palabra, hasta `4·10^9` pasos en total.

## Soluciones optimizadas

Las versiones en C++, Go y Rust reutilizan un búfer para leer cada palabra y corregirla en el sitio. Se calcula una sola vez el residuo de la suma de control módulo N + 1. Al probar posiciones de derecha a izquierda, pasar por un uno cambia el residuo ajustado en una unidad, con vuelta al alcanzar el límite del módulo. Así basta comparar y sumar o restar uno. Una vez elegida la corrección, el sufijo se desplaza como máximo una vez. El tiempo es lineal en la longitud total de la entrada y la memoria de trabajo es O(N).

La auditoría en caché confirma la base Go mediante la comparación con un
rival del compilador exacto; las bases Python y Rust cumplen por las reglas
ordinarias de clasificación. Cubren sus lenguajes sin copias idénticas. C++
y Java usan sus versiones optimizadas distintas y conservan las didácticas.
Se aplican los [criterios compartidos](../../../docs/RATING_CRITERIA.md), sin metas
independientes por lenguaje.

Java optimizado. Conserva la misma reparación mediante suma de comprobación. Reutiliza un arreglo de bytes para la palabra y búferes fijos de entrada y salida de 4096 bytes; aplica inserciones y borrados al emitir la palabra corregida, sin subcadenas, concatenaciones ni copias UTF-8 por palabra. El tiempo sigue siendo lineal en la longitud total y el espacio O(n) para la palabra más los búferes fijos. Se conservan las versiones simples.

Java optimizado tiene su propio Accepted y cumple por tiempo con memoria estrictamente inferior a 1024 KB. Sus pares actuales mejoran la versión didáctica Java conservada. Las tablas contienen los envíos actuales; las clasificaciones históricas no los sustituyen.

## Notas por lenguaje

Estas notas describen las implementaciones sencillas.

El mismo recorrido lineal en todos los lenguajes. Python arma la respuesta con
cortes de cadenas; por palabra son dos pasadas `O(N)`, suficiente incluso para
CPython.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1007_math.cpp](1007_math.cpp) | G++ 13.2 x64 | math | O(total length) | AC | 0.015 s | 2420 KB | 11277687 |
| [1007_math.go](1007_math.go) | Go 1.14 x64 | math | O(total length) | AC | 0.015 s | 3336 KB | 11277693 |
| [1007_math.java](1007_math.java) | Java 1.8 | math | O(total length) | AC | 0.109 s | 13200 KB | 11277697 |
| [1007_math.py](1007_math.py) | Python 3.12 x64 | math | O(total length) | AC | 0.281 s | 4516 KB | 11277696 |
| [1007_math.rs](1007_math.rs) | Rust 1.75 x64 | math | O(total length) | AC | 0.015 s | 3104 KB | 11277700 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1007_math_optimized.cpp](1007_math_optimized.cpp) | G++ 13.2 x64 | math | O(total length) | AC | 0.015 s | 404 KB | 11310404 |
| [1007_math_optimized.go](1007_math_optimized.go) | Go 1.14 x64 | math | O(total length) | AC | 0.001 s | 916 KB | 11345876 |
| [1007_math_optimized.rs](1007_math_optimized.rs) | Rust 1.75 x64 | math | O(total length) | AC | 0.015 s | 216 KB | 11345877 |
| [1007_math_optimized.java](1007_math_optimized.java) | Java 1.8 | math | O(total length) | AC | 0.093 s | 380 KB | 11345875 |

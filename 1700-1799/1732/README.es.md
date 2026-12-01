# 1732. Ministerio de la Verdad

[Timus 1732](https://acm.timus.ru/problem.aspx?space=1&num=1732) · dificultad 558 · strings

Problema original de Alex Samsonov (preparado por Dmitry Ivankov), del XIV Campeonato Abierto por Equipos de Programación de la Universidad Estatal de los Urales.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Límite de tiempo: 1.0 segundo. Memoria: 64 MB.

Borrar algunas letras de un dicho, y cada letra borrada se convierte en
un espacio, de modo que se lea como otro dicho dado una vez que las
rachas de espacios se reducen a uno y se recortan los extremos. Mostrar
qué letras borrar.

## Entrada

El dicho original y el deseado, cada uno de hasta 100 000 caracteres:
palabras de letras latinas separadas por espacios simples. Los dos son
distintos.

## Salida

El dicho original con las letras borradas cambiadas por `_`, o
`I HAVE FAILED!!!` si no se puede. Se acepta cualquier respuesta
válida.

## Comprobación

El comprobador semántico lee la primera línea sin recortar su contenido. Una respuesta posible debe tener la longitud del original, conservar cada espacio y conservar cada letra o sustituirla por un guion bajo. Al convertir guiones bajos en espacios y comprimir/recortar espacios debe resultar el objetivo, respetando mayúsculas. Admite cualquier máscara válida. Para un caso imposible exige exactamente I HAVE FAILED!!! en la primera línea; toma la imposibilidad de la referencia guardada/generada. Ahora rechaza líneas adicionales no vacías en ambos casos; ignora líneas finales vacías y admite LF/CRLF o ausencia de salto final. Valida la transformación, no una máscara particular.

## Ejemplos

### Ejemplo 1

Entrada:

```
ABxCD red Blue
AB CD Blue
```

Salida:

```
AB_CD ___ Blue
```

### Ejemplo 2

Entrada:

```
AbCd
Ab Cd
```

Salida:

```
I HAVE FAILED!!!
```

## Solución

Cada palabra deseada debe ser un tramo de letras dentro de una palabra
original, y dos palabras deseadas dentro de la misma palabra original
necesitan al menos una letra borrada entre ellas. Los espacios del
original no se pueden quitar, así que una palabra deseada nunca abarca
dos palabras originales.

Se recorren las palabras originales en orden y se colocan las deseadas
de forma voraz: cada una en su primera aparición en la palabra actual,
al menos dos posiciones después del final de la anterior en ella. Si no
aparece en lo que queda de la palabra, se pasa a la siguiente. La
colocación más temprana deja el mayor espacio para lo que sigue, así
que si al voraz se le acaban las palabras originales, nada funciona.
Toda letra no conservada se convierte en `_`.

Buscar con un `find` de biblioteca puede ser cuadrático, por ejemplo
una palabra de 100 000 aes frente a una palabra deseada de aes que
termina en b. Por eso la búsqueda usa la función de prefijos de la
palabra deseada actual, que se reconstruye solo cuando esa palabra
cambia, y cada búsqueda empieza donde terminó la anterior, así que cada
letra original se examina una sola vez. `O(L)`.

Sea L=|original|+|objetivo| y W la longitud de la mayor palabra objetivo. Las versiones sencillas conservan entrada, referencias/copias de palabras, máscara y salida: espacio auxiliar O(L), no O(1), con tabla de prefijos actual O(W). KMP tarda O(L) en total: los tamaños de prefijos suman como máximo |objetivo|, los índices solo avanzan y los huecos borrados no se solapan. C++/Go/Rust/Java optimizados eliminan la máscara y modifican el original, pero conservan entrada y O(W) prefijos, por tanto O(L) total. Java reserva explícitamente 2·(100000+2) bytes incluso para líneas cortas, suficientes para dos líneas máximas con CRLF. Python retiene un bytearray transformado y restaura coincidencias, también O(L). La búsqueda corresponde a [CPython 3.12](https://github.com/python/cpython/blob/v3.12.0/Objects/stringlib/fastsearch.h), con Two-Way/transición adaptativa para casos largos; la advertencia sobre find ingenuo no afirma que esta implementación optimizada sea cuadrática.

En el primer ejemplo propio, borrar x separa AB y CD y borrar red elimina la palabra intermedia. En el segundo, Ab y Cd son adyacentes: no hay letra que borrar entre ellas para crear el separador.

Trampas:

- `abab` no puede convertirse en `ab ab`: el espacio tiene que salir de
  una letra borrada, y por la misma razón `AbCd` no da
  `Ab Cd` en el segundo ejemplo;
- las letras distinguen mayúsculas y minúsculas;
- una palabra deseada no puede unir dos palabras originales: `to Me`
  nunca da `toMe`.

Las pruebas independientes de cadenas cortas enumeran todas las máscaras de borrado y comparan factibilidad y propiedades, no una máscara particular. Las ejecuciones largas cubren prefijos repetidos, muchas palabras cortas, mayúsculas y ambas líneas máximas. Correctitud local y tiempo Accepted son evidencias distintas.

## Soluciones optimizadas

La versión Python busca en toda la secuencia de bytes con la búsqueda de subcadenas de
CPython. Una palabra no puede cruzar un espacio original. Después de cada coincidencia se
salta un byte como separador. El búfer empieza con todas las letras borradas y luego se
restauran los fragmentos encontrados. La búsqueda avanza y el búfer ocupa O(L). El envío
11316946 tardó 0,093 s y usó 2168 KB frente a 0,156 s y 6212 KB en la base.

La variante C++ aplica KMP al texto fuente completo. Un espacio original interrumpe
cualquier coincidencia parcial. Reutiliza la tabla de prefijos para las palabras siguientes
y borra los huecos en la misma cadena. El tiempo y el espacio son O(L). El envío 11316951
tardó 0,031 s y usó 1000 KB frente a 0,046 s y 2660 KB en la base.

Rust ejecuta KMP sobre un único búfer de entrada y borra los huecos en el mismo búfer. Reutiliza una tabla de prefijos de 32 bits y escribe directamente el segmento resultante. El envío 11317256 tardó 0,031 s y usó 1096 KB frente a 0,046 s y 2188 KB en la base.

Go también modifica la entrada en el mismo búfer y amplía la tabla de prefijos reutilizable de 32 bits solo cuando hace falta. El envío 11317266 tardó 0,031 s y usó 1836 KB frente a 0,031 s y 3248 KB en la base.

Java guarda las dos líneas de entrada en un búfer de bytes, borra los huecos en ese mismo búfer y reutiliza la tabla de prefijos de KMP. El envío 11317268 tardó 0,125 s y usó 1036 KB frente a 0,125 s y 6420 KB en la base.

**Envíos de las versiones sencillas en Timus**

G++ 13.2 x64 №11318250 · Java 1.8 №11318255 · Rust 1.75 x64 №11318260.

## Notas de los lenguajes

Las cinco familias usan los [criterios comunes](../../RATING_CRITERIA.md), incluida comparación solo de tiempo si nuestra memoria es menor de 1024 KB. Cada pareja Accepted sigue ligada a su fuente exacta. C++ compacto #11316951 usa 1000 KB frente a 2660 KB de la base actual #11318250: 1660 KB menos; el texto antiguo de 2676 KB no correspondía a esa base. Go/Java empatan tiempo; un tick de C++/Rust no demuestra aceleración fiable. Se conservan las bases.

En caché C++ tiene 28 rivales actuales: base falla tiempo 16/29, compacto de 1000 KB pasa solo tiempo 10/29. Java tiene 11 rivales actuales y usa puestos ordinarios: ambos tiempo 2/12, base memoria 4/12 y compacto 1/12, todos aptos. Go no tiene rivales del compilador actual, pero al ampliar a la misma familia aparece un Go 1.3: ambas fuentes pasan con 1/2 en las dos métricas aplicables. No es ausencia total de rivales.

CPython tiene cinco rivales exactos; tercero #11150346 (0.125 s/9160 KB) fija límites 0.14375 s/10534 KB. Base 0.156 s/6212 KB falla tiempo, compacto 0.093 s/2168 KB pasa ambos. El puesto ordinario 5/6 no anula la regla de muestra escasa. Rust carece de resultados ajenos elegibles incluso tras ampliar versiones: rango numérico desconocido, con aprobación cualitativa individual del compacto intacto frente al C++ compacto Accepted intacto. Su estrella previa representa desconocimiento, no fallo medido; la revisión privada se renueva para el contrato actual. Tablas, IDs, compiladores, veredictos y parejas no cambian.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1732_strings.cpp](1732_strings.cpp) | G++ 13.2 x64 | strings | O(L) | AC | 0.046 s | 2660 KB | 11318250 |
| [1732_strings.go](1732_strings.go) | Go 1.14 x64 | strings | O(L) | AC | 0.031 s | 3248 KB | 11322033 |
| [1732_strings.java](1732_strings.java) | Java 1.8 | strings | O(L) | AC | 0.125 s | 6420 KB | 11318255 |
| [1732_strings.py](1732_strings.py) | Python 3.12 x64 | strings | O(L) | AC | 0.156 s | 6212 KB | 11322034 |
| [1732_strings.rs](1732_strings.rs) | Rust 1.75 x64 | strings | O(L) | AC | 0.046 s | 2188 KB | 11318260 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1732_strings_optimized.cpp](1732_strings_optimized.cpp) | G++ 13.2 x64 | strings | O(L) | AC | 0.031 s | 1000 KB | 11316951 |
| [1732_strings_optimized.go](1732_strings_optimized.go) | Go 1.14 x64 | strings | O(L) | AC | 0.031 s | 1836 KB | 11317266 |
| [1732_strings_optimized.java](1732_strings_optimized.java) | Java 1.8 | strings | O(L) | AC | 0.125 s | 1036 KB | 11317268 |
| [1732_strings_optimized.py](1732_strings_optimized.py) | Python 3.12 x64 | strings | O(L) | AC | 0.093 s | 2168 KB | 11316946 |
| [1732_strings_optimized.rs](1732_strings_optimized.rs) \* | Rust 1.75 x64 | strings | O(L) | AC | 0.031 s | 1096 KB | 11317256 |

\* Rust tiene rango numérico desconocido y aprobación cualitativa individual aparte; se conserva la marca previa.

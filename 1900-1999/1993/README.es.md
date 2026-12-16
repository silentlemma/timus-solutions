# 1993. Reordenar frases marcadas y corregir mayúsculas

[Timus 1993](https://acm.timus.ru/problem.aspx?space=1&num=1993) · dificultad 204 · parsing, strings

Problema original de Denis Dublennykh, preparado por Eugene Kurpilyansky.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Reordene una oración marcada. Cada cláusula contiene exactamente un
objeto en `{llaves}`, un sujeto en `(paréntesis)` y una frase verbal en
`[corchetes]`, en orden arbitrario. Cada grupo tiene una o más palabras.
Hay una cláusula o dos separadas por una única coma. Después de la coma
puede haber una conjunción de una palabra sin marcar; es la única
palabra posible fuera de grupos.

Ordene cada cláusula como objeto, sujeto, verbo, suprima los signos de
agrupación y conserve el orden interno de cada frase. Mantenga la
conjunción antes de la segunda cláusula reordenada. Solo la primera
letra de la primera palabra de toda la salida es mayúscula; las demás
son minúsculas, también después de la coma.

Longitud máxima: 100 caracteres. Las palabras contienen letras latinas.
Al principio solo la primera letra de la primera palabra es mayúscula.
Los grupos no se anidan y sus signos están en límites de palabras. Hay
un espacio entre palabras, ninguno antes de comas o cierres ni después
de aperturas. Tiempo: 1 segundo; memoria: 64 MB.

## Entrada

Una línea completa con la oración marcada.

## Salida

Una línea reordenada. Un espacio entre palabras, ninguno antes de la
coma y uno después. No añada puntuación.

## Evaluación

La comprobación local normaliza los saltos de línea y descarta el espacio en blanco final. Los espacios iniciales y los tokens adicionales cuentan.

## Ejemplos

Entrada:

```
(We) [will visit] {the island}, if (you) [can find] {a boat with blue sails}
```

Salida:

```
The island we will visit, if a boat with blue sails you can find
```

Entrada:

```
{Two lanterns} (the keeper of the lighthouse) [lit]
```

Salida:

```
Two lanterns the keeper of the lighthouse lit
```

## Solución

Convierta primero toda la entrada a minúsculas: la palabra inicial puede
pasar al medio y debe perder su mayúscula. Separe por la coma, que no
puede estar dentro de una frase compuesta únicamente por palabras.

Recorra cada cláusula de izquierda a derecha. Al encontrar `{`, `(` o
`[`, busque su cierre, guarde el interior en la casilla de objeto,
sujeto o verbo y salte al final del grupo. Las letras exteriores forman
la conjunción opcional; omita espacios. Una la conjunción, si existe, y
las tres casillas en orden objeto–sujeto–verbo. Una las cláusulas
mediante `, ` y convierta a mayúscula solo el primer carácter del
resultado completo.

La ausencia de anidamiento hace que el cierre termine exactamente la
frase actual. El tipo de apertura determina unívocamente su función y
hay una frase por función. Guardar el interior conserva las palabras y
su orden interno. Como se saltan grupos completos, las letras exteriores
leídas son precisamente la conjunción opcional.

La reconstrucción emite cada frase una vez en el orden requerido y deja
la conjunción delante de la segunda cláusula. La coma sigue separando
las mismas cláusulas. Convertir primero a minúsculas y capitalizar
únicamente el primer carácter final corrige tanto la antigua como la
nueva palabra inicial. Por ello palabras, orden, puntuación y mayúsculas
son correctos.

En el primer ejemplo el objeto pasa al inicio y la conjunción sigue tras
la coma. En el segundo el objeto ya estaba primero y conserva su orden
interno.

## Soluciones optimizadas

Los analizadores optimizados localizan las tres funciones en la línea y emiten sus fragmentos en el orden pedido. Solo la primera palabra emitida lleva inicial mayúscula. C++ y Go usan búferes fijos para el límite de 100 caracteres. Java usa búferes de bytes y Rust las funciones de caracteres de C. Para una línea de longitud L, el análisis y la salida llevan O(L) tiempo y como máximo O(L) espacio incluida la línea.

## Notas por lenguaje

Python separa el texto en minúsculas en cláusulas y copia cada frase a su posición. Con dos cláusulas como máximo y tres funciones por cláusula, las copias cuestan O(L). C++ redujo la memoria a igual tiempo. Go y Rust mejoraron ambas medidas. Java tardó menos y usó más memoria.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1993_parsing.cpp](1993_parsing.cpp) | G++ 13.2 x64 | parsing | O(L) | AC | 0.015 s | 388 KB | 11292395 |
| [1993_parsing.go](1993_parsing.go) | Go 1.14 x64 | parsing | O(L) | AC | 0.031 s | 1184 KB | 11292397 |
| [1993_parsing.java](1993_parsing.java) | Java 1.8 | parsing | O(L) | AC | 0.109 s | 472 KB | 11309216 |
| [1993_parsing.py](1993_parsing.py) | Python 3.12 x64 | parsing | O(L) | AC | 0.062 s | 504 KB | 11292399 |
| [1993_parsing.rs](1993_parsing.rs) | Rust 1.75 x64 | parsing | O(L) | AC | 0.046 s | 224 KB | 11292401 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1993_parsing_optimized.cpp](1993_parsing_optimized.cpp) | G++ 13.2 x64 | parsing | O(L) time and space | AC | 0.015 s | 76 KB | 11308436 |
| [1993_parsing_optimized.go](1993_parsing_optimized.go) | Go 1.14 x64 | parsing | O(L) time and space | AC | 0.015 s | 332 KB | 11328330 |
| [1993_parsing_optimized.java](1993_parsing_optimized.java) | Java 1.8 | parsing | O(L) | AC | 0.078 s | 528 KB | 11325023 |
| [1993_parsing_optimized.rs](1993_parsing_optimized.rs) | Rust 1.75 x64 | parsing | O(L) time; O(L) space | AC | 0.015 s | 80 KB | 11325535 |

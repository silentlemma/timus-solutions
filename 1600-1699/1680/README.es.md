# 1680. El primero que no clasifica

[Timus 1680](https://acm.timus.ru/problem.aspx?space=1&num=1680) · dificultad 224 · strings

Problema original de Dmitry Ivankov, preparado por Alexander Ipatov, del X Campeonato Abierto Individual de la Universidad Estatal de los Urales, 28 de febrero de 2009.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Una semifinal envía q equipos a la final, como mucho uno por
universidad: todo equipo que quedó por debajo de otro equipo de su
misma universidad se tacha de la clasificación. Imprimir el equipo que
queda en el puesto q + 1 tras tachar.

Límite de tiempo: 0,5 segundos. Límite de memoria: 64 MB.

## Entrada

El año, n (n ≤ 201) y q (3 ≤ q ≤ 12), y luego los n equipos en orden de
puestos. Un equipo se escribe como el nombre de la universidad, un
espacio, '#' y su número de 1 a 8; una universidad con un solo equipo
puede escribirse sin número. Los nombres constan de letras latinas,
espacios, '.', '-' y '&', con 36 caracteres como mucho, y dos
universidades nunca difieren solo en mayúsculas. La respuesta existe.

El año es entero de 1996 a 2008 inclusive y no afecta la selección. Cada uno de los n equipos ocupa su propia línea. La garantía de respuesta implica al menos q+1 universidades distintas.

## Salida

El nombre de ese equipo tal como aparece en la clasificación.

## Evaluación

El repositorio usa `judging: exact`, implementado como `output.rstrip() == expected.rstrip()`. Quita todo el espacio en blanco al final de la salida completa: salto final, espacios/tabulaciones finales y líneas vacías finales adicionales no importan. Los caracteres restantes deben coincidir: espacio inicial, espacios internos (también dobles), saltos internos, mayúsculas, puntuación y número del equipo. No divide la salida en palabras ni normaliza la escritura de la universidad. La clasificación del ejemplo es propia; la muestra publicada anterior queda como prueba 09.

## Ejemplos

### Ejemplo 1

Entrada:

```
2008 8 3
North Inst. #8
North  Inst. #1
NORTH INST. #2
Arts&Tech #4
north  inst. #7
Harbor-State #8
Harbor-State #1
Unused U
```

Salida:

```
Harbor-State #8
```

## Solución

Se recorre la clasificación guardando el conjunto de universidades que
ya tienen un equipo en la lista. La universidad de un equipo es el
texto antes de su último '#', sin el espacio final, o la línea entera
si no hay '#'. Como dos universidades nunca difieren solo en
mayúsculas, los nombres se comparan en minúsculas. Un equipo de una
universidad ya presente se salta; si no, cuando el conjunto ya tiene q
universidades este equipo es la respuesta, y si no, su universidad
entra en el conjunto. `O(n · L)` para nombres de longitud L.

Memoria auxiliar: cada versión guarda como máximo q claves universitarias normalizadas, O(qL) caracteres más cabeceras, y O(L) para equipo/clave actual. C++/Go/Java didácticos leen por registros; C++ usa std::set ordenado y Go/Java contenedores hash. Python/Rust didácticos además retienen todo el texto de entrada, I caracteres; Python crea lista de líneas y slice de referencias a los primeros n registros. Total O(I+qL+L), frente a O(qL+L) más búferes en las versiones por flujo. Pasar a minúsculas puede crear otra cadena temporal O(L). La existencia de respuesta permite parar en la primera universidad nueva tras guardar q claves.

El set C++ tiene O(nL log(q+1)) comparaciones en el peor caso; las variantes hash procesan en O(nL) esperado, con la salvedad habitual de colisiones. Como q≤12 está fijado por la entrada, las cotas O(nL) de las tablas usan ese límite pequeño. Las alternativas de búsqueda lineal cuestan O(nqL) en el peor caso y no requieren hashing.

Trampas:

- la misma universidad puede aparecer con distintas mayúsculas
  («Ural SU» y «URAL SU», test 02), así que se compara sin distinguir
  mayúsculas;
- se comparan nombres completos: «Ural SU» y «Ural SU State» son
  universidades distintas (test 03);
- el equipo se imprime exactamente como viene, con su número.

Las respuestas coinciden con una implementación aceptada independiente.

## Soluciones optimizadas

`1680_strings_optimized.rs`. Lee equipos línea a línea y guarda solo primeras q universidades normalizadas. Para q≤12, búsqueda en vector corto sustituye asignación/hash de HashSet; conserva minúsculas ASCII, quitar espacios finales antes de # y línea original de respuesta. O(nqL) peor tiempo, O(qL+L) espacio para longitud L. Conserva versión sencilla con conjunto hash.

Frente a `1680_strings.rs`: tiempo 0.015 s → 0.015 s; memoria 432 KB → 72 KB.

Detalles: C++ `1680_strings_optimized.cpp` siempre reserva seen[12][37], línea de 64 bytes y clave de 37 bytes, más escalares/stdio. Caben nombre de 36 caracteres, " #8", CRLF y terminador en 64 bytes. Examina como máximo q cadenas. Rust `1680_strings_optimized.rs` llama C getchar/putchar por FFI explícita y entra por C main, no Rust BufRead; guarda un vector corto de claves de bytes, lee un equipo, convierte ASCII a minúsculas y quita espacios antes de #. Conserva comentarios SAFETY. Python `1680_strings_optimized.py` usa input() y set de claves de texto lower, preservando operaciones Unicode sin retener todas las líneas. Los nombres especificados usan letras latinas y puntuación, sin sustituir Unicode por bytes fijos.

Las mediciones emparejadas siguen intactas. CPython/PyPy son intérpretes distintos: 0,078 s frente a 0,125 s no prueba una comparación controlada de velocidad algorítmica.

- `1680_strings_optimized.cpp`: 0.001 s / 100 KB; base `1680_strings.cpp`: 0.001 s / 400 KB; cambio respecto a la base: tiempo -0.0%, memoria -75.0%.
- `1680_strings_optimized.py`: 0.125 s / 244 KB; base `1680_strings.py`: 0.078 s / 364 KB; cambio respecto a la base: tiempo +60.3%, memoria -33.0%.

## Notas por lenguaje

La cobertura sigue los [criterios comunes](../../RATING_CRITERIA.md), sin admisión aparte por primer puesto ni mejora del 30%. Estrictamente bajo 1024 KB solo tiempo; en otro caso ambas métricas. Se excluyen rivales menores de 0,015 s antes de elegir grupo; nuestros Accepted C++ brutos de 0,001 s se conservan en la tabla y elevan a 0,015 al comparar. La muestra anterior de abajo es histórica y no define archivos actuales.

Cubren ahora los didácticos C++/Go/Java/CPython/Rust; también cumplen las alternativas distintas C++/Rust. No se necesitan copias idénticas. CPython #11308839 a 0,078 s / 364 KB tiene siete rivales exactos y toma tercero #11125661 a 0,078 s / 712 KB, límite 0,093 s: pasa. PyPy conservado #11309387 a 0,125 s / 244 KB tiene diez rivales exactos y toma tercero #10895047 a 0,093 s / 3164 KB, límite 0,109 s: falla, conserva asterisco y no cubre Python.

Go #11288810 usa 1088 KB y compara ambas. Su único rival exacto Go 1.14 #10224321 a 0,031 s / 1040 KB da límites 0,046 s / 1196,00 KB: pasa sin argumento de muestra vacía. Rust no tiene rival actual elegible, pero al ampliar versiones del mismo lenguaje hay un Rust 1.9; los puestos ordinarios permiten ambas versiones. C++ tiene tiempo 1/48 y Java 1/46; su memoria bajo 1024 KB no necesita rango. No cambian ocho fuentes, comentarios sustanciales ni pares Accepted/compilador/tiempo/memoria.

### Muestra histórica: 1–2 de noviembre de 2026

Los puntos conservan el informe original y sus archivos entonces llamados de cobertura. Exigía primer puesto fuera de C++, ambas métricas siempre y llamaba cobertura formal a muestras vacías. Esas reglas y etiquetas son obsoletas; se aplica el mapa actual anterior.

- C++: base didáctica preferida `1680_strings.cpp`; versión que cubre `1680_strings_optimized.cpp`; puestos tiempo/memoria 1/1, registros de otros autores 47/47.

- Go: base didáctica preferida `1680_strings.go`; versión que cubre `1680_strings.go`; puestos tiempo/memoria 1/1, registros de otros autores 0/0.

- Java: base didáctica preferida `1680_strings.java`; versión que cubre `1680_strings.java`; puestos tiempo/memoria 1/1, registros de otros autores 3/3.

- Python/PyPy: base didáctica preferida `1680_strings.py`; versión que cubre `1680_strings_optimized.py`; puestos tiempo/memoria 11/1, registros de otros autores 12/12.

- Rust: base didáctica preferida `1680_strings.rs`; versión que cubre `1680_strings.rs`; puestos tiempo/memoria 1/1, registros de otros autores 0/0.

## Soluciones

La tabla sencilla incluye las fuentes didácticas preferidas y las alternativas Accepted conservadas. Las notas identifican la base preferida de cada familia.

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1680_strings.cpp](1680_strings.cpp) | G++ 13.2 x64 | strings | O(n · L) | AC | 0.001 s | 400 KB | 11308838 |
| [1680_strings.go](1680_strings.go) | Go 1.14 x64 | strings | O(n · L) | AC | 0.015 s | 1088 KB | 11288810 |
| [1680_strings.java](1680_strings.java) | Java 1.8 | strings | O(n · L) | AC | 0.078 s | 472 KB | 11288813 |
| [1680_strings.py](1680_strings.py) | Python 3.12 x64 | strings | O(n · L) | AC | 0.078 s | 364 KB | 11308839 |
| [1680_strings.rs](1680_strings.rs) | Rust 1.75 x64 | strings | O(n · L) | AC | 0.015 s | 432 KB | 11288816 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1680_strings_optimized.cpp](1680_strings_optimized.cpp) | G++ 13.2 x64 | strings | O(input size) | AC | 0.001 s | 100 KB | 11308250 |
| [1680_strings_optimized.py](1680_strings_optimized.py) \* | PyPy 3.10 x64 | strings | O(input size) | AC | 0.125 s | 244 KB | 11309387 |
| [1680_strings_optimized.rs](1680_strings_optimized.rs) | Rust 1.75 x64 | strings | O(nqL) time; O(qL+L) space | AC | 0.015 s | 72 KB | 11325550 |

\* Accepted; aún no se alcanza la meta de clasificación. Esta versión admite más optimización.

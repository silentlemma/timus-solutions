# 1680. El primer equipo fuera del corte tras elegir uno por universidad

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

La primera línea contiene los tres enteros en ese orden.

Solo el espacio inmediatamente anterior a # pertenece al separador. Se conservan todos los demás espacios, incluso en los extremos del nombre. Así, los nombres en `A #1` y `A  #1` difieren en un espacio.

## Salida

El nombre de ese equipo tal como aparece en la clasificación.

## Evaluación

La comprobación local normaliza los saltos de línea y descarta el espacio en blanco final. Los espacios iniciales y los tokens adicionales cuentan.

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

Solo importan las q universidades anteriores. C++ guarda los nombres en un arreglo fijo y Rust en un vector corto. Ambos leen una línea por equipo y comparan el nombre normalizado con cada clave guardada. Con nombres de longitud máxima L la búsqueda lineal cuesta O(nqL), o bien O(nL) dado que q ≤ 12. El espacio es O(qL + L).

## Notas por lenguaje

Ambas versiones usaron menos memoria. C++ tardó menos y Rust igualó el tiempo de su versión básica. Se conserva el nombre original del equipo para la salida y se usa la clave en minúsculas solo para comparar.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1680_strings.cpp](1680_strings.cpp) | G++ 13.2 x64 | strings | O(n · L) | AC | 0.031 s | 404 KB | 11341811 |
| [1680_strings.go](1680_strings.go) | Go 1.14 x64 | strings | O(n · L) | AC | 0.015 s | 1092 KB | 11341812 |
| [1680_strings.java](1680_strings.java) | Java 1.8 | strings | O(n · L) | AC | 0.093 s | 456 KB | 11341815 |
| [1680_strings.py](1680_strings.py) | Python 3.12 x64 | strings | O(n · L) | AC | 0.078 s | 404 KB | 11341817 |
| [1680_strings.rs](1680_strings.rs) | Rust 1.75 x64 | strings | O(n · L) | AC | 0.031 s | 428 KB | 11341823 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1680_strings_optimized.cpp](1680_strings_optimized.cpp) | G++ 13.2 x64 | strings | O(input size) | AC | 0.015 s | 120 KB | 11341826 |
| [1680_strings_optimized.rs](1680_strings_optimized.rs) | Rust 1.75 x64 | strings | O(nqL) time; O(qL+L) space | AC | 0.031 s | 72 KB | 11341829 |

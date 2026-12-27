# 1262. Número pseudorromano

[Timus 1262](https://acm.timus.ru/problem.aspx?space=1&num=1262) · dificultad 390 · strings

Problema original de Alexander Ipatov, de la Competición Abierta por Equipos de Programación para Escolares de la Región de Sverdlovsk, 11 de octubre de 2003.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Los símbolos valen 10ᵏ o 5·10ᵏ para k≥0. Dado N decimal,1≤N≤10²⁰⁰³, contar símbolos de su forma canónica por posiciones. Reglas impresas: prohibidos cuatro símbolos iguales consecutivos de potencias de diez y aun dos iguales consecutivos de otros valores. Vecinos a, b: a≥b, o a<b≤10 a con a potencia de diez. Antes de un símbolo como máximo uno menor, después como máximo uno mayor. Cada terna consecutiva a, b, c: a≥b≥c, o c<a<b, o b<c≤a. Se resta un símbolo anterior a vecino mayor; los demás, incluido último, se suman. Las reglas literales tienen ambigüedad de unicidad explicada abajo; fuentes Accepted conservadas usan convención canónica por posiciones.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

Un entero decimal N,1≤N≤10²⁰⁰³, máximo 2004 cifras; único valor permitido de 2004 cifras es 1 seguido de 2003 ceros. Leer caracteres sin convertir a entero nativo.

## Salida

El número de cifras.

## Evaluación

`tests/tests.json` usa `tokens` exactos: un token decimal de cantidad de símbolos. Ignora blancos alrededor; tokens extra u otra escritura fallan. Respuesta de forma canónica por posiciones, no longitud arbitrariamente mayor permitida por reglas locales impresas.

## Ejemplos

### Ejemplo 1

Entrada:

```
2468
```

Salida:

```
10
```

## Solución

La definición recursiva impresa usa ramas estrictas < y > y omite la igualdad. Según la convención canónica adoptada aquí, los símbolos adyacentes iguales se suman; el ejemplo original MCMXXXIX exige sumar las X iguales. Esta omisión es distinta de la falta de unicidad ilustrada por VIV más abajo.

Como las cifras siguen más allá de M (5000, 10 000, …), cada posición
decimal de N se escribe por separado, igual que las unidades, decenas
o centenas en los números romanos de siempre: los dígitos decimales del
0 al 9 ocupan 0, 1, 2, 3, 2, 1, 2, 3, 4, 2 letras (nada, I, II, III,
IV, V, VI, VII, VIII, IX). La respuesta es la suma de esos valores sobre
los dígitos decimales de N, leído como cadena. `O(log N)`.

Detalles a tener en cuenta:

- N tiene hasta 2004 dígitos, así que hay que leerlo como cadena;
- las reglas tal como están impresas permiten escribir algunos números
  de forma más larga: VIV es 5 + 4 = 9 y las cumple todas. La forma de
  siempre es la más corta de las válidas. El ejemplo corresponde a la prueba 01;
  la prueba 05 comprueba IX canónico para 9;
- los ceros no cuestan nada, así que 10²⁰⁰³ es una sola letra
  (prueba 03).

Corrección de repetición sustancial: VV está prohibido, no permitido como par de cincos. VIV muestra otra ambigüedad: vale 9 y cumple restricciones impresas, mientras IX canónico mide 2. El archivo usa interpretación canónica avalada por Accepted exactos; no afirma que las reglas impresas solas prueben unicidad.

D cifras decimales, I bytes consumidos. O(D) sumas más lectura, sin construir cadena romana. Bases C++/Go retienen número O(D+B), lector B acotado; Java añade char[] O(D+B); Python cadena/generador O(D); Rust String completo O(I). C++ rápido por flujo O(1) auxiliar acotado; Go rápido entrada 64 bytes, salida 8, tabla 10, O(1). Máximo 4 D símbolos, cota holgada 8016, enteros nativos bastan; máximo exacto 8012 con 2003 ochos.

## Soluciones optimizadas

C++ y Go suman las longitudes romanas de los dígitos mediante una tabla fija de diez entradas. C++ lee caracteres en flujo; Go procesa bloques de 64 bytes y formatea la respuesta en ocho bytes, reintentando interrupciones y completando escrituras parciales. No conservan la cadena romana ni el número completo. El trabajo es O(D) y el espacio auxiliar acotado O(1). Go se admite por su revisión cualitativa ligada al código; las demás familias tienen evidencia numérica. Se conservan ambas versiones Go, pero la aprobación cualitativa corresponde específicamente a la versión optimizada en flujo.

Las clasificaciones completas guardadas no contienen envíos ajenos elegibles para las familias sin rivales indicadas, incluidas versiones antiguas del compilador. Sus puestos numéricos son desconocidos. Las revisiones cualitativas existentes, ligadas al código exacto, comparan los candidatos optimizados sin cambios con sus referencias C++ Accepted y aprueban los algoritmos bajo el contrato actual. Es admisión cualitativa, no un puesto inventado ni una exención de un fallo numérico conocido. Las tablas conservan los envíos actuales de código exacto y se mantienen las bases legibles.

## Notas por lenguaje

Estas notas describen las implementaciones sencillas.

- Todos los lenguajes suman una tabla sobre los caracteres de la
  entrada.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1262_strings.cpp](1262_strings.cpp) | G++ 13.2 x64 | strings | O(log N) | AC | 0.031 s | 384 KB | 11284141 |
| [1262_strings.go](1262_strings.go) | Go 1.14 x64 | strings | O(log N) | AC | 0.031 s | 1096 KB | 11284146 |
| [1262_strings.java](1262_strings.java) | Java 1.8 | strings | O(log N) | AC | 0.078 s | 456 KB | 11284150 |
| [1262_strings.py](1262_strings.py) | Python 3.12 x64 | strings | O(log N) | AC | 0.078 s | 400 KB | 11284147 |
| [1262_strings.rs](1262_strings.rs) | Rust 1.75 x64 | strings | O(log N) | AC | 0.015 s | 240 KB | 11284151 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1262_strings_optimized.cpp](1262_strings_optimized.cpp) | G++ 13.2 x64 | strings | O(log N) | AC | 0.015 s | 84 KB | 11310628 |
| [1262_strings_optimized.go](1262_strings_optimized.go) | Go 1.14 x64 | strings | O(log N) | AC | 0.015 s | 272 KB | 11311217 |

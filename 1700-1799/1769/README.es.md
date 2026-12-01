# 1769. Vieja leyenda de los Urales

[Timus 1769](https://acm.timus.ru/problem.aspx?space=1&num=1769) · dificultad 206 · strings

Problema original de Daniil Ayzenshteyn, del XIV Campeonato de los Urales de Programación Competitiva, 10 de abril de 2010.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Dada una línea no vacía de cifras decimales, hallar el menor entero
positivo cuya notación decimal no aparece en la línea.

Límite de tiempo: 1.0 segundo. Memoria: 64 MB.

## Entrada

La línea, de a lo sumo 10⁵ cifras.

## Salida

Ese entero.

## Evaluación

Comparación exacta de tokens: imprimir un solo entero positivo ausente mínimo en notación decimal canónica. Se ignora espacio exterior; valor incorrecto, ceros iniciales, signos, fracciones y tokens extra/ausentes fallan. Sin tolerancia numérica.

## Ejemplos

### Ejemplo 1

Entrada:

```
0123456789101112131415
```

Salida:

```
16
```

## Solución

Una cadena de n≤100000 dígitos tiene como mucho n ventanas de cada longitud, menos que los900000 enteros positivos de seis cifras. Falta alguno, por lo que el mínimo ausente A tiene a lo sumo D=6 cifras. Se omiten ventanas con cero inicial; el número tras ese cero aún se examina desde la posición siguiente. Marcar todas las subcadenas legales de longitudes1..D y probar positivos crecientes demuestra minimalidad y cota finita.

Las bases C++/Go/Java/Rust ya construyen códigos numéricos desde cada comienzo no nulo: no crean cadenas por subcadena ni conjuntos de cadenas. Inicializan M=1000001 banderas, hacen O(Dn) marcas y hasta A≤999999 pruebas de respuesta. Tiempo completo O(Dn+M), incluida inicialización/búsqueda; espacio de entrada más O(M) banderas. C++ vector<bool> está empaquetado; Go/Java/Rust guardan una casilla booleana por código (Rust Vec<bool> no comprime bits).

Python base conserva todos los comienzos no nulos y un conjunto de cadenas para todas las longitudes. Cortar/hashear longitud l cuesta O(l): tiempo esperado de tabla hash O(D²n+D·A), hasta O(Dn) entradas y O(D²n) caracteres, más O(n) comienzos/entrada. La tabla explicita estos costes, en vez de O(6n) común; D y M son constantes aquí.

Nuestro ejemplo comienza por cero y concatena1..15: todos aparecen,16 no. Cero no es candidato. Las pruebas incluyen ceros iniciales, repetición, longitud máxima y un ciclo decimal de Bruijn de orden5 rotado: contiene los90000 códigos positivos de cinco cifras, obligando seis cifras de respuesta. Comprobaciones independientes del lenguaje de subcadenas verifican el mínimo; se distingue de tiempos del juez.

## Soluciones optimizadas

Probar longitudes crecientes. Para l, first=10^(l−1), count=9·first, modulus=10^l. C++/Go/Rust/Python mantienen value=(10·value+dígito) mod modulus, código del sufijo incluso con ceros iniciales. Marcar solo tras l cifras y con value≥first; probar códigos crecientes da el mínimo global al haberse agotado longitudes menores. Cada longitud asigna un nuevo contenedor: no reutiliza literalmente la misma asignación ni retiene conjuntos de todas las longitudes.

C++/Go/Java/Rust guardan ceil(count/64) palabras de64bits. Python usa bytearray(count), UN BYTE por candidato y seen.find(0), no bitmap empaquetado. Solo la base Python usa conjunto de cadenas; las otras bases ya marcan números. Tiempo completo O(Dn+10^D), incluida inicialización/búsqueda. Marcadores empaquetados O(10^D) bits, Python O(10^D) bytes, más entrada; los factores de palabra/byte no deben ocultar la representación.

Java lee dígitos numéricos en100000bytes mediante bloques de4096. Tras value=10·value+text[i], resta text[i−l]·10^l si i≥l, en lugar de módulo: elimina exactamente la cifra saliente. Intermedio menor de10^7 cabe en signed32; las otras actualizaciones numéricas también son seguras. Una revisión optimizada anterior Java usaba556KB; el Accepted exacto actual #11326952 es0.109s/588KB y no reduce memoria frente a aquella revisión.

## Notas por lenguaje

Entrada: C++ compacto reserva siempre100001char en pila; Java100000bytes numéricos más4096deentrada. Go/Rust compactos retienen I bytes físicos y recortan por vistas; Python lee/recorta línea entera: añadir O(I). Las bases retienen entrada; Python añade comienzos y cadenas del conjunto descritos arriba. Bits se redondean hacia arriba a64: último acceso en límites. Código válido≤999999, dominio1000001 suficiente; máscara Java bit63 puede ser negativa sin alterar prueba bit a bit.

Los pares medidos de tablas no cambian: C++ compacto0.031s/376KB frente a base0.015s/612KB; Go0.046s/1444KB frente0.031s/2740KB; Java0.109s/588KB frente0.156s/2124KB; Python0.250s/1452KB frente0.312s/23740KB; Rust0.031s/468KB frente0.031s/1472KB. Observaciones, no aceleración universal. Se conservan fuentes simples; bases aptas no necesitan copia rápida idéntica.

[Criterios comunes](../../RATING_CRITERIA.md): top10 O top15% para todos, solo tiempo bajo1024KB;1–10rivales exactos sustituyen puestos por referencia escasa con mayor límite temporal relativo/de un tick. Excluir tiempos ajenos menores0.015s; sin rivales no significa primer puesto. Caché: C++72rivales,base tiempo1/73 pasa,compacto22/73 falla pese376KB y conserva estrella. Go un exacto#10215115(0.171s/36488KB),límites0.19665s/41961.20KB:ambos pasan ambas métricas. Java41:base tiempo13/42 falla(memoria2/42),compacto588KB tiempo5/42 pasa. CPython11exactos:ranking normal entre20Python/PyPy,base tiempo16/21 memoria20/21 falla,compacto tiempo10/21 memoria1/21 pasa. Rust0actuales amplía a cincoRust1.9/1.25/1.45/1.58:base tiempo4/6 memoria3/6 pasa,compacto468KB solo tiempo4/6 pasa. No revisión cualitativa sin pares necesaria. Instantáneas1–2noviembre históricas; no se exige primer puesto ni mejora30%.

## Soluciones

La tabla sencilla incluye las fuentes didácticas preferidas y las alternativas Accepted conservadas. Las notas identifican la base preferida de cada familia.

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1769_strings.cpp](1769_strings.cpp) | G++ 13.2 x64 | strings | O(Dn+M) | AC | 0.015 s | 612 KB | 11308926 |
| [1769_strings.go](1769_strings.go) | Go 1.14 x64 | strings | O(Dn+M) | AC | 0.031 s | 2740 KB | 11289655 |
| [1769_strings.java](1769_strings.java) | Java 1.8 | strings | O(Dn+M) | AC | 0.156 s | 2124 KB | 11308927 |
| [1769_strings.py](1769_strings.py) | Python 3.12 x64 | strings | O(D^2*n+D*A) | AC | 0.312 s | 23740 KB | 11308928 |
| [1769_strings.rs](1769_strings.rs) | Rust 1.75 x64 | strings | O(Dn+M) | AC | 0.031 s | 1472 KB | 11289658 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1769_strings_optimized.cpp](1769_strings_optimized.cpp) \* | G++ 13.2 x64 | strings | O(Dn+10^D) | AC | 0.031 s | 376 KB | 11308082 |
| [1769_strings_optimized.go](1769_strings_optimized.go) | Go 1.14 x64 | strings | O(Dn+10^D) | AC | 0.046 s | 1444 KB | 11308083 |
| [1769_strings_optimized.java](1769_strings_optimized.java) | Java 1.8 | strings | O(Dn+10^D) | AC | 0.109 s | 588 KB | 11326952 |
| [1769_strings_optimized.py](1769_strings_optimized.py) | Python 3.12 x64 | strings | O(Dn+10^D) | AC | 0.250 s | 1452 KB | 11308079 |
| [1769_strings_optimized.rs](1769_strings_optimized.rs) | Rust 1.75 x64 | strings | O(Dn+10^D) | AC | 0.031 s | 468 KB | 11308085 |

\* Accepted; todavía no se alcanza el objetivo de clasificación. Esta versión admite mejoras.

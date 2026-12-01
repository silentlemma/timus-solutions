# 1683. Nevera

[Timus 1683](https://acm.timus.ru/problem.aspx?space=1&num=1683) · dificultad 137 · greedy

Problema original de Stanislav Vasilyev, del X Campeonato Abierto Individual de la Universidad Estatal de los Urales, 28 de febrero de 2009.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Una tira de papel de 1 cm de ancho y n cm de largo se dobla hasta un
cuadrado de 1 × 1 cm con n capas. Cada doblez mide un número entero de
centímetros desde el extremo izquierdo y dobla esa parte hacia la
derecha, de modo que el extremo izquierdo se desplaza esa longitud.
Hallar el menor número de dobleces y las longitudes medidas.

Límite de tiempo: 0,5 segundos. Límite de memoria: 64 MB.

## Entrada

n (1 ≤ n ≤ 10⁹).

## Salida

El número de dobleces y luego las longitudes medidas en orden. Se
acepta cualquier secuencia más corta.

## Evaluación

El repositorio usa `judging: checker`: convierte tokens separados por blancos a enteros. El primero es la cuenta, igual al primer entero de la referencia, seguido de exactamente tantas longitudes. No usa el resto de la secuencia de referencia. Para x exige 1≤x≤current−x y resta x; al terminar debe quedar uno. Acepta cualquier secuencia mínima legal sin exigir saltos; conversión int admite signo más y ceros iniciales. Rechaza longitudes ausentes/sobrantes, más de media tira, cero/negativas o longitud final mayor que uno. Con n=1 basta token 0, segunda línea vacía opcional. Nuestro n=11 muestra una alternativa a las mitades del programa; la muestra publicada queda 09.

## Ejemplos

### Ejemplo 1

Entrada:

```
11
```

Salida:

```
4
4 3 2 1
```

## Solución

Doblar x cm de una tira de longitud L solo es posible si la solapa cabe
sobre el resto, x ≤ L − x, y entonces queda una tira de
L − x ≥ ⌈L / 2⌉. Así que ningún doblez reduce la tira a menos de la
mitad redondeada hacia arriba, y doblar ⌊L / 2⌋ cada vez lo consigue
exactamente: el número de dobleces es el menor m con 2ᵐ ≥ n.
`O(log n)`.

Espacio auxiliar: m=ceil(log₂ n)≤30, B tamaño de respuesta formateada. C++ didáctico guarda m long long en vector; Python m enteros y cadenas para join; Go/Rust m cadenas, Java StringJoiner componentes formateados. Son O(m) entradas y O(B) caracteres, más búferes de entrada/runtime. Con n≤10⁹ cada longitud tiene como máximo nueve cifras: B=O(m), espacio usual O(log n). Con n=1 no hay longitudes.

La alternativa C++ reserva 30 long long,240 bytes de elementos: elimina el contenedor dinámico, no búferes stdio. Java tiene entrada rellenable 64 bytes y respuesta fija 384:30 longitudes de nueve cifras,29 espacios, cuenta de dos cifras y dos saltos necesitan como máximo 303 bytes; int es seguro con n≤10⁹. Rust cuenta y emite en dos pasadas, O(1) escalares y 20 bytes de dígitos, más E/S C. Python optimizado aún guarda/une m cadenas: O(m+B), no O(1). Go de parser retiene entrada I con ioutil.ReadAll y cadenas, O(I+m+B); especializar E/S no elimina contenedores.

Trampas:

- n = 1 no necesita dobleces: se imprime 0 y una lista vacía;
- el 4 3 2 1 del ejemplo es una de muchas respuestas, así que un
  verificador compara la cantidad y reproduce los dobleces.

El verificador reproduce cada doblez y compara la cantidad con la del
voraz.

## Soluciones optimizadas

`1683_greedy_optimized.java`. Conserva medias plegadas óptimas. Para 1≤N≤10^9, ceil(log₂ N)=32−numberOfLeadingZeros(N−1); N=1 da cero. Longitudes int y hasta treinta valores caben en respuesta completa de 384 bytes. Codifica cifras in situ, escribe una vez y vacía antes de System.exit(0), sin construir strings ni salida long general. O(log N) plegados, espacio auxiliar acotado. Par actual 0.078 s / 452 KB separado del viejo 0.093 s / 452 KB; un tick no prueba mejora del 30%. Bases y evidencia de runtime Python intactas.

Accepted exacto Java 1.8 #11327867: 0.078 s / 452 KB. Comparación guardada del grupo de compiladores del 2026-11-20: tiempo 1/62, memoria 5/62. Bajo 1024 KB la admisión estricta solo usa tiempo: diez primeros o 15% superior, con empates compartidos y corte porcentual redondeado hacia arriba. No hay meta aparte: esta fila Java que cumple no necesita asterisco. El registro optimizado documentado antes #11304448 era 0.093 s / 452 KB; es un par histórico distinto, no la medición actual de este fuente. Las bases didácticas permanecen intactas.

- `1683_greedy_optimized.java`: 0.078 s / 452 KB; base didáctica conservada `1683_greedy.java`: 0.125 s / 1664 KB.

`1683_greedy_optimized.py` se reutiliza byte por byte, sin otro archivo ni un algoritmo nuevo. Su Accepted de fuente exacto en CPython 3.12 #11327033 mide 0.062 s / 620 KB. En el grupo guardado de compiladores actuales de la familia Python, 2026-11-20: puesto temporal 1/21, memoria 21/21. Bajo 1024 KB solo necesita tiempo. La admisión actual usa nueve rivales exactos CPython y tercera referencia, no alternativa diez primeros/15%; puestos familiares son históricos descriptivos. Sin objetivo aparte ni asterisco para esta fila válida. El mismo archivo tiene también el Accepted anterior en PyPy 3.10 #11324922, 0.125 s / 208 KB. Son pares medidos en ejecuciones distintas: se elige el tiempo y puesto de CPython, mientras PyPy usa menos memoria. Las observaciones anteriores sobre ahorro de memoria en esta sección se refieren a esa medición PyPy, no a la fila CPython. Todos los fuentes didácticos siguen intactos.

`1683_greedy_optimized.py`. Conserva doblar floor(length/2) desde la izquierda, dejando ceil(length/2). Ningún pliegue legal reduce más deprisa: el mínimo es ceil(log₂ n), cero para n=1. Hace O(log n) pasos enteros acotados con n<=10^9. Calcula la cuenta con (n-1).bit_length() antes de generar longitudes. Aún guarda y une las cadenas de todos los pliegues: espacio de salida O(log n). El programa independiente para el juez vacía stdout antes de os._exit(0), omitiendo la finalización normal del intérprete. Su propio Accepted acredita la mejora de memoria. El cambio de salida por sí solo no mejora la complejidad asintótica y su beneficio de ejecución no se garantiza en otras plataformas. La versión sencilla no cambia.

Frente a `1683_greedy.py`: tiempo 0.125 s → 0.125 s; memoria 372 KB → 208 KB.

`1683_greedy_optimized.rs`. Conserva doblar floor(length/2) desde la izquierda, dejando ceil(length/2). Ningún pliegue legal reduce más deprisa: el mínimo es ceil(log₂ n), cero para n=1. Hace O(log n) pasos enteros acotados con n<=10^9. Una pasada cuenta y otra repite los mismos pasos al emitir longitudes, sin Vec<String> ni salida unida: estado auxiliar O(1), dos pasadas O(log n). La versión Rust lee y escribe mediante el entorno de C, sin conservar un String de entrada decodificada ni construir un String de salida con formato. Se conserva la fuente sencilla con Accepted.

Frente a `1683_greedy.rs`: tiempo 0.015 s → 0.062 s; memoria 244 KB → 52 KB.

La alternativa C++ guarda longitudes en array fijo de pila de30 long long (240 bytes), no `std::vector` creciente. Con n≤10⁹<2³⁰ bastan treinta medias plegadas. No reserva contenedor dinámico de longitudes; stdio puede usar sus propios búferes runtime. Fuente: [1683_greedy_optimized.cpp](1683_greedy_optimized.cpp).

### Mejora medida

Cada versión optimizada tiene Accepted y reduce el tiempo o la memoria
al menos un 30% frente a la versión básica del mismo lenguaje. Se
conservan los fuentes básicos. Una reducción negativa indica mayor
coste. El asterisco solo se refiere al objetivo de clasificación.

- `1683_greedy_optimized.cpp`: reducción de tiempo +0.00%; reducción de
  memoria +47.92%; base: `1683_greedy.cpp`.

### Nuevas versiones aceptadas

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

`1683_greedy_parsing_optimized.go`. Se especializan la conversión de tokens y la salida numérica para los tipos usados, eliminando ramas generales innecesarias y conservando algoritmo y comentarios.

Accepted #11328881 (Go 1.14 x64): **0.015 s / 916 KB**. Comparación archivada: `1683_greedy.go` (Go 1.14 x64) — 0.031 s / 1096 KB (#11288848).

## Notas por lenguaje

La cobertura sigue los [criterios comunes](../../RATING_CRITERIA.md), sin objetivo aparte de primer puesto ni admisión por mejora 30%. Bajo 1024 KB solo tiempo; si no, ambas métricas. Cubren didácticos C++/Rust, Go de parser, Java/CPython optimizados. Se conservan alternativas distintas y bases sin copias idénticas.

Go tiene dos rivales exactos: segundo #9779484 a 0,015 s / 952 KB da límites 0,031 s / 1094,80 KB. Base 0,031 s / 1096 KB pasa tiempo pero excede memoria 1,20 KB; parser #11328881 a 0,015 s / 916 KB solo compara tiempo y pasa. Java #11327867 a 0,078 s / 452 KB tiene tiempo 1/62 y pasa sin asterisco; base Java falla rangos ordinarios. CPython tiene NUEVE rivales exactos: tercero #10900142 a 0,078 s / 412 KB fija 0,093 s. Optimizado #11327033 a 0,062 s / 620 KB pasa esa referencia; base 0,125 s / 372 KB no. Puesto histórico familiar 1/21 no crea alternativa de ranking ordinario.

Rust no tiene rival actual elegible, pero uno Rust 1.9 tras ampliar versiones; puestos ordinarios admiten base y alternativa C de menor memoria. Su 0,062 s sigue más lento que 0,015 s básico, sin requerir regla aparte de mejora. Ambas C++ cumplen tiempo. La muestra PyPy debajo es histórica, no cobertura actual. Diez fuentes, comentarios y pares Accepted/compilador/tiempo/memoria intactos.

### Muestra histórica PyPy: 18 de noviembre de 2026

Se conserva comparación anterior de otro intérprete, no fundamento actual CPython.

Comparación PyPy anterior: `1683_greedy_optimized.py`: puesto de tiempo 18/21 y de memoria 1/21 en esta muestra comparable.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1683_greedy.cpp](1683_greedy.cpp) | G++ 13.2 x64 | greedy | O(log n) | AC | 0.015 s | 192 KB | 11288846 |
| [1683_greedy.go](1683_greedy.go) | Go 1.14 x64 | greedy | O(log n) | AC | 0.031 s | 1096 KB | 11288848 |
| [1683_greedy.java](1683_greedy.java) | Java 1.8 | greedy | O(log n) | AC | 0.125 s | 1664 KB | 11288850 |
| [1683_greedy.py](1683_greedy.py) | Python 3.12 x64 | greedy | O(log n) | AC | 0.125 s | 372 KB | 11288849 |
| [1683_greedy.rs](1683_greedy.rs) | Rust 1.75 x64 | greedy | O(log n) | AC | 0.015 s | 244 KB | 11288851 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1683_greedy_optimized.cpp](1683_greedy_optimized.cpp) | G++ 13.2 x64 | greedy | O(log n) | AC | 0.015 s | 100 KB | 11304447 |
| [1683_greedy_optimized.java](1683_greedy_optimized.java) | Java 1.8 | greedy | O(log N) time; bounded 384-byte answer | AC | 0.078 s | 452 KB | 11327867 |
| [1683_greedy_optimized.py](1683_greedy_optimized.py) | Python 3.12 x64 | greedy | O(log n) | AC | 0.062 s | 620 KB | 11327033 |
| [1683_greedy_optimized.rs](1683_greedy_optimized.rs) | Rust 1.75 x64 | greedy | O(log n) | AC | 0.062 s | 52 KB | 11325142 |
| [1683_greedy_parsing_optimized.go](1683_greedy_parsing_optimized.go) | Go 1.14 x64 | greedy, parsing | O(log n) | AC | 0.015 s | 916 KB | 11328881 |

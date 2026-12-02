# 2001. Masa sin recipientes

[Timus 2001](https://acm.timus.ru/problem.aspx?space=1&num=2001) · dificultad 22 · math

Problema original de Oleg Merkurev, preparado por Kirill Devyatkin; Concurso Regional por Equipos de Programación de los Urales 2013.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Accepted actuales verificados.** Estos archivos revisados tienen Accepted propios con fuentes cotejadas: `2001_math_optimized.java` — #11334947, 0.078 s / 364 KB. Las tablas toman tiempo y memoria de una sola entrega indicada. Las comparaciones y posiciones marcadas como históricas se refieren a entregas anteriores y no sustituyen las tablas actuales. Se conservan las versiones básicas legibles.

**Comprobación de ranking actual con tablas guardadas.** Familias cubiertas: cpp, go, java, python, rust. Por debajo de 1024 KB se omite memoria; desde 1024 KB se comprueban ambas métricas. Se conservan las bases didácticas aunque sean lentas si otro archivo cubre el lenguaje.

## Tarea

Se pesan dos cestas tres veces. Al principio cada una contiene sus
propias bayas. Después se pasan todas las bayas de la segunda a la
primera y se pesan ambas. Finalmente se pasa todo el contenido de la
primera a la segunda y se repite. Recuperar las masas iniciales de
bayas, con masas constantes de las cestas.

## Entrada

Las tres líneas de entrada contienen, respectivamente, `a1 b1`, `a2 b2`
y `a3 b3`, en orden cronológico. Cada lectura es un entero de 0 a 10000.
Los datos corresponden a las transferencias descritas. Tiempo 0,5 segundos
y memoria 64 MB.

## Salida

Imprime una línea con dos enteros separados por un espacio: las masas
iniciales de bayas de la primera y segunda cesta, en ese orden.

## Evaluación

Las salidas se comparan token a token.

## Ejemplos

```
10 7
12 5
3 14
```

```
7 2
```

En el ejemplo propio las cestas vacías pesan 3 y 5, con masas iniciales de bayas 7 y 2: las primeras lecturas son 10 y 7. Pasar todas las bayas a la primera da 12 y 5, y pasarlas a la segunda da 3 y 14. Restar los pesos de cestas vacías de las lecturas iniciales recupera 7 y 2. Cada pesada suma 17.

## Solución

Sean c y d los pesos de las cestas vacías, y x e y los de las bayas. La
primera pesada da a1 = c + x y b1 = d + y. Después de vaciar la segunda
cesta en la primera, b2 = d; después de vaciar la primera en la segunda,
a3 = c. Así x = a1 − a3 e y = b1 − b2; las lecturas a2 y b3 no hacen
falta. `O(1)`.

## Soluciones optimizadas

`2001_math_optimized.java`. Lee los seis valores y conserva diferencias exactas a1−a3 y b1−b2. O(1) aritmética y búferes fijos. Consume todos los campos numéricos usados antes de emitir. Reutiliza un arreglo de 256 bytes primero para entrada y luego salida, reservando doce bytes por int con signo y revirtiendo solo los dígitos nuevos. Elimina arreglos separados sin sobrescribir datos aún necesarios. Análisis/salida lineales en bytes consumidos, búfer fijo.

**Mediciones históricas.** Accepted exacto Java 1.8 #11327769: 0.078 s / 364 KB. La comparación del compilador guardada el 20 de noviembre de 2026 da tiempo 3/1109 y memoria 7/1109. Bajo 1024 KB solo se exige tiempo: el puesto 3 cumple la regla compartida de los diez primeros o el 15% superior y la fila correctamente no tiene asterisco. No hay meta separada de primer puesto. El anterior optimizado #11303655 (0.125 s / 344 KB) sigue como par histórico distinto, no la medición de entonces de este fuente. Las bases didácticas se conservan.

- `2001_math_optimized.java`: 0.078 s / 364 KB; base didáctica conservada `2001_math.java`: 0.156 s / 1608 KB.

Descripción y mediciones históricas de la revisión anterior: Las soluciones optimizadas (C++, Java) calculan las mismas dos
diferencias. C++ salta las lecturas a2 y b3 con `%*d` en `scanf` en
lugar de usar `iostream`: 124 KB en lugar de 396 KB, con el mismo
tiempo. Java analiza los números a mano desde `System.in` en lugar de
usar `Scanner`: 0.125 s en lugar de 0.156 s y 344 KB en lugar de
1608 KB.

`2001_math_optimized.go` conserva las dos diferencias, reemplazando fmt por un bufio.Reader de 64 bytes y conversión decimal manual; escribe mediante un slice de 32 bytes y strconv.AppendInt. Lee los seis campos y descarta las dos lecturas combinadas. Accepted #11301801: 0.015 s / 916 KB; Go sencillo conservado: 0.031 s / 1088 KB. Son pares observados, no otro algoritmo asintótico.

`2001_math_optimized.py` y `2001_math.py` usan el mismo sys.stdin.buffer.read().split(), map(int, ...) y desempaquetado de seis valores. El optimizado imprime directamente a1−a3 y b1−b2 a nivel de módulo; el sencillo llama a main y a una función que devuelve las diferencias. Entrada y aritmética son iguales. Accepted #11301805: 0.078 s / 364 KB frente a 0.093 s / 384 KB del sencillo; una diferencia observada de un tick no demuestra que quitar esas llamadas causara el cambio.

## Notas por lenguaje

C++ sencillo usa iostream y una función que devuelve un par; el optimizado usa scanf con %*d para a2 y b3, consumiendo los campos sin asignarlos. Go sencillo usa fmt con lector almacenado en búfer; su parser de bytes y slice de salida se describen arriba. Java sencillo usa Scanner; el optimizado lee seis valores antes de reutilizar el mismo arreglo de entrada de 256 bytes para salida, reservando doce bytes por int con signo e invirtiendo solo dígitos nuevos. Ambos Python leen/dividen/convierten/desempaquetan igual; imprimir directamente cambia trabajo constante. Rust lee una String, analiza los cuatro campos útiles como i32 y omite los dos tokens restantes; el mismo Rust sencillo cubre el conjunto rápido sin copia. Cada lectura y masa válida de bayas es como máximo 10000, segura para estos enteros.

Siempre hay seis lecturas y dos restas, con trabajo y almacenamiento aritmético O(1). Si I cuenta bytes de entrada, incluidos espacios, leer cuesta O(I); Python y Rust retienen toda la entrada, mientras los búferes de bytes Go/Java optimizados tienen tamaño fijo. El O(1) de la tabla se refiere al número fijo de lecturas acotadas, no a coste nulo de E/S.

La admisión actual sigue los [criterios compartidos](../../RATING_CRITERIA.md), incluida la exención de memoria menor de 1024 KB, referencia de muestra pequeña del compilador exacto y límite temporal que contempla ticks. Se conservan fuentes sencillos separados por claridad aunque no cubran el conjunto rápido. Las mediciones históricas anteriores no definen otra regla de admisión.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [2001_math.cpp](2001_math.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 396 KB | 11292438 |
| [2001_math.go](2001_math.go) | Go 1.14 x64 | math | O(1) | AC | 0.031 s | 1088 KB | 11292439 |
| [2001_math.java](2001_math.java) | Java 1.8 | math | O(1) | AC | 0.156 s | 1608 KB | 11303362 |
| [2001_math.py](2001_math.py) | Python 3.12 x64 | math | O(1) | AC | 0.093 s | 384 KB | 11292440 |
| [2001_math.rs](2001_math.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.015 s | 228 KB | 11292442 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [2001_math_optimized.cpp](2001_math_optimized.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 124 KB | 11303653 |
| [2001_math_optimized.java](2001_math_optimized.java) | Java 1.8 | math | O(1) | AC | 0.078 s | 364 KB | 11334947 |
| [2001_math_optimized.go](2001_math_optimized.go) | Go 1.14 x64 | math | O(1) | AC | 0.015 s | 916 KB | 11301801 |
| [2001_math_optimized.py](2001_math_optimized.py) | Python 3.12 x64 | math | O(1) | AC | 0.078 s | 364 KB | 11301805 |

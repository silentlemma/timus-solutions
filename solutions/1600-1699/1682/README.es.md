# 1682. El profesor chiflado

[Timus 1682](https://acm.timus.ru/problem.aspx?space=1&num=1682) · dificultad 537 · dsu

Problema original de Pavel Egorov, del X Campeonato Abierto Individual de la Universidad Estatal de los Urales, 28 de febrero de 2009.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Se escriben uno a uno los números 1, 2, 3, … Un número nuevo a se une
con cada número anterior b tal que b + a² ≡ 0 o a + b² ≡ 0 (mod k).
Imprimir el número tras el cual el grafo tiene un ciclo por primera
vez, o −1 si nunca lo tiene.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

k (1 ≤ k ≤ 100000).

## Salida

Ese número.

## Evaluación

El repositorio usa `judging: tokens`: exactamente un token debe coincidir con el entero esperado como texto. Espacios y salto final no importan; ceros iniciales, signo más, tokens ausentes o sobrantes no coinciden. Se imprime el número del vértice tras añadir sus aristas hacia anteriores, no número de aristas ni longitud del ciclo. Ambas congruencias a la vez representan una sola arista no dirigida, no dos paralelas. El formato permite −1, pero el triángulo k, 2 k, 3 k prueba un ciclo para todo k legal. Nuestro ejemplo usa k=7; el publicado k=2 se conserva como prueba 14.

## Ejemplos

### Ejemplo 1

Entrada:

```
7
```

Salida:

```
10
```

## Solución

Que dos números estén unidos depende solo de sus restos. Cada resto r
tiene la pareja s = −r² mod k, y todos los números de resto r están
unidos a todos los de resto s. Si s ≠ r, dos números de cada resto ya
forman un 4-ciclo; si s = r, tres números de resto r forman un
triángulo. Ambas cosas ocurren a más tardar en el número 3 k, así que
siempre aparece un ciclo y nunca se imprime −1.

Así que se simula. Se guardan los números escritos agrupados por resto
y una unión-búsqueda sobre los números. Para un número nuevo a de resto
r, los vecinos anteriores son los números de resto −r² mod k y los de
resto s con s² ≡ −r; los restos s con un −s² mod k dado se listan de
antemano. Las aristas se añaden una a una: una arista entre dos números
del mismo árbol cierra el primer ciclo, y a es la respuesta. Cualquier
otra arista une dos árboles, lo que ocurre menos de 3 k veces en total,
así que el trabajo es `O(k log k)`.

Trampas:

- las dos condiciones pueden señalar el mismo resto; hay que tomarlo
  una sola vez, o la misma arista cuenta dos veces y crea un ciclo
  falso;
- con k = 1 todo par está unido y la respuesta es 3;
- r · r se acerca a 10¹⁰, más de 32 bits, así que los restos se elevan al
  cuadrado en aritmética de 64 bits.

Las respuestas coinciden con una implementación aceptada independiente
para todo k ≤ 299 y para 34 valores de k mayores.

## Soluciones optimizadas

C++, Go y Rust conservan simulación por residuos con cadenas planas. Precalcular F(s)=−s² mod k, cabecera por destino y siguiente por residuo; otras cabeceras/siguientes enumeran números escritos. Para a, procesar primero F(a mod k) y después clases de cuadrados inversos hacia a mod k, omitiendo la repetida. Es la unión exacta de condiciones sin copiar/ordenar ni duplicar aristas. Índices 32 y padres DSU firmados 32, tamaño negativo en raíces, compresión y unión por tamaño. Arreglos de vértices crecen según se escriben. Cuadrados 64 pues (k−1)² excede 32. El código usa la cota 3 k del triángulo k, 2 k, 3 k. Si k ≥ 3, F(1) = k − 1. Al llegar a 2 k − 1 ya hay dos números de residuo 1 y dos de residuo k − 1, que forman un ciclo de cuatro. Antes del primer ciclo cada arista une árboles, menos de 3 k uniones exitosas; cada lista inversa se recorre como máximo tres veces. Tiempo O(k α(k)), memoria O(k+a), a≤3 k. Rust usa también C runtime/entrada C. Se conservan bases; Java/Python reutilizan las admitidas.

Java/CPython didácticos cubren sus familias sin copias optimizadas idénticas, pero por métodos distintos: Java por puestos ordinarios y CPython por referencia pequeña del intérprete exacto. Los límites y la decisión cualitativa de Go aparecen debajo. Se conservan las fuentes didácticas distintas por claridad y corrección.

## Notas por lenguaje

Las bases usan listas/vectores anidados y compresión sin unión por tamaño: se mantiene O(k log k) conservador. C++ copia/ordena/deduplica clases; Go copia solo al añadir la clase directa ausente; Java/Rust copian y buscan pertenencia; Python crea unión de conjuntos. Cada lista inversa se visita como máximo tres veces: trabajo temporal O(k log k) o mejor. Padres/vértices escritos O(a), clases inversas O(k), a≤3 k, total O(k+a)=O(k), con cabeceras. Java reserva 3 k+2 padres; otras bases crecen. Find iterativo evita recursión profunda.

C++/Go/Rust planos guardan cuatro arrays de k elementos de 32 bits (cuadrado, cabecera inversa, siguiente inverso, cabecera escrita), padres firmados 32 y enlaces unsigned 32 crecientes. Nodo inverso s se codifica s+1, cero nulo; vértices desde uno. Se omite la clase directa repetida en la lista inversa, una visita por clase/vértice. Las listas escritas solo incluyen anteriores, sin bucles propios. Cuadrados 64: (k−1)²≤9999800001; índices/tamaños≤3 k≤300000 caben 32. Antes del cierre todas las aristas unen componentes, O(k) intentos; cada lista inversa hasta tres veces. Tamaño+compresión dan O(k α(k)) y espacio O(k+a), igual al C++ aceptado. Rust C I/O conserva comentarios SAFETY.

Se usan [criterios comunes](../../RATING_CRITERIA.md); todas las filas desde 1024 KB necesitan ambas métricas. C++ lo cubre el plano (tiempo 1/48, memoria 3/48), la base falla límites ordinarios. Java didáctico #11328289 a 0,203 s / 26420 KB tiene tiempo 3/12 y memoria 6/12, ambos diez primeros: se quita asterisco obsoleto. Python didáctico #11288840 a 0,359 s / 27804 KB tiene CUATRO rivales exactos CPython; tercero #10762000 a 0,453 s / 41132 KB, límites max(0,52095 s,tick 0,468 s)=0,52095 s y 47301,80 KB. Pasa esa regla, no alternativa de diez primeros; puesto familiar 1/7 no sustituye comparación pequeña. Un rival exacto Rust #10760819 a 0,031 s / 8080 KB da 0,046 s / 9292,00 KB: plano 0,015 s / 3380 KB pasa, base 0,109 s / 12944 KB queda didáctica.

Go no tiene rivales elegibles tras ampliar versiones del mismo lenguaje: ranking numérico desconocido, no fallo medido ni pase vacío. Fuente rápida Accepted #11315699 aprobada individualmente frente a C++ #11315690 por mismo algoritmo de cadenas y cotas. Se vincula revisión a hashes actuales de código/enunciado; no ranking de tiempo/memoria entre lenguajes. Queda asterisco Go por desconocimiento numérico y aprobación cualitativa aplicada cubre la familia. Fuentes y pares Accepted/compilador/tiempo/memoria intactos.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1682_dsu.cpp](1682_dsu.cpp) | G++ 13.2 x64 | dsu | O(k log k) | AC | 0.062 s | 7344 KB | 11288833 |
| [1682_dsu.go](1682_dsu.go) | Go 1.14 x64 | dsu | O(k log k) | AC | 0.062 s | 15044 KB | 11288837 |
| [1682_dsu.java](1682_dsu.java) | Java 1.8 | dsu | O(k log k) | AC | 0.203 s | 26420 KB | 11328289 |
| [1682_dsu.py](1682_dsu.py) | Python 3.12 x64 | dsu | O(k log k) | AC | 0.359 s | 27804 KB | 11288840 |
| [1682_dsu.rs](1682_dsu.rs) | Rust 1.75 x64 | dsu | O(k log k) | AC | 0.109 s | 12944 KB | 11288844 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1682_dsu_optimized.cpp](1682_dsu_optimized.cpp) | G++ 13.2 x64 | dsu | O(k α(k)) | AC | 0.015 s | 3076 KB | 11315690 |
| [1682_dsu_optimized.go](1682_dsu_optimized.go) \* | Go 1.14 x64 | dsu | O(k α(k)) | AC | 0.031 s | 6364 KB | 11315699 |
| [1682_dsu_optimized.rs](1682_dsu_optimized.rs) | Rust 1.75 x64 | dsu | O(k α(k)) | AC | 0.015 s | 3380 KB | 11315696 |

\* Accepted; ranking numérico desconocido sin rivales Go elegibles. Cubre la posición una revisión cualitativa de algoritmo aplicada.

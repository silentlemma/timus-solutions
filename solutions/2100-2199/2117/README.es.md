# 2117. Sumas de dos raíces cuadradas iguales a una raíz dada

[Timus 2117](https://acm.timus.ru/problem.aspx?space=1&num=2117) · dificultad 544 · number_theory

Problema original de Pavel Klimov, de la Olimpiada Académica Universitaria de Informática 2019.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Para un entero C, contar los pares de enteros no negativos A ≤ B con
√A + √B = √C. Los límites son 1 segundo y 256 MB.

## Entrada

C, 0 ≤ C ≤ 10¹⁸.

## Salida

El número de pares.

## Evaluación

Las pruebas del repositorio comparan todo el texto de salida, ignorando solo el espacio en blanco final. Conserva los espacios significativos, los saltos de línea, las mayúsculas y la puntuación.

## Ejemplos

### Ejemplo 1

Entrada:

```
28
```

Salida:

```
2
```

### Ejemplo 2

Entrada:

```
42
```

Salida:

```
1
```

## Solución

Se escribe C = s² q con q libre de cuadrados. Elevar al cuadrado
√A = √C − √B muestra que √(BC) es entero, y de ahí que A y B son a² q y
b² q con a + b = s; a la inversa, toda división así sirve. Así que la
respuesta es el número de pares a ≤ b con a + b = s, es decir ⌊s/2⌋ + 1
(C = 0 tiene el único par 0, 0).

Hallar s,raíz del mayor cuadrado divisor de C. Bases prueban d mientras d≤10⁶ Y d²≤residuo decreciente R. Cada d² eliminado multiplica s por d;ocurrencia impar restante se quita sin cambiar s. Si se agota tope fijo,primos restantes lo exceden y quedan como máximo dos con multiplicidad. Si termina antes por d²>R,R es 1 o primo,pudiendo ser MENOR al tope:C=6 quita 2 y deja 3. En ambos casos solo un residuo cuadrado no trivial aporta su raíz entera;no todos los residuos primos deben superar 10⁶.

Sean I bytes,D=1+min(10⁶,isqrt(C)),K=1+floor(cuberoot(C)),L=1+floor(log2(max(1,C))). Tiempo completo conservador base O(I+D+L),incluye 0/1 y eliminar factores repetidos. Aritmética O(1)palabras acotadas. Python base asigna temporalmente la línea al analizarla, O(W) de memoria máxima, con W bytes en la línea más larga;Rust String entero O(I). C++/Go/Java tienen entrada acotada para campo decimal dado. Habitualmente un entero de hasta 19 dígitos,todas bases O(1)espacio auxiliar. Ruedas O(I+K+L)tiempo/constantes enteros acotados;Python open().read() también asigna temporalmente O(I) bytes al analizar la entrada. Modelo fijoC≤10¹⁸,no operaciones unitarias de enteros ilimitados.

Ejemplo propio 1:28=2²·7,s=2,pares(0,28),(7,7). Segundo 42=2·3·7 libre de cuadrados,s=1,solo(0,42). C=0 aparte tiene único(0,0).

## Soluciones optimizadas

`2117_number_theory_optimized.py`. Sigue extrayendo parte cuadrada de C, terminando cuando d³ supera el residuo decreciente. Quita exponentes completos y multiplica la raíz por d^(exponente//2). Tras 2 y 3 visita solo candidatos 6k±1. Quedan a lo sumo dos factores primos contando multiplicidad: una prueba exacta con isqrt extrae el único factor cuadrado posible. Conserva C=0 y root//2+1. A lo sumo O(C^(1/3)) divisiones y un número constante de enteros acotados; conserva el barrido sencillo.

Frente a `2117_number_theory.py`: tiempo 0.531 s → 0.218 s; memoria 464 KB → 752 KB.

Los nuevos C++/Go mantienen C=s²q libre de cuadrados y floor(s/2)+1. Para C>0, al cuadrar √A = √C − √B se obtiene 2√(BC) = B + C − A. El lado derecho es par porque su cuadrado es múltiplo de cuatro. Por tanto BC es un cuadrado. Si B>0, los exponentes primos de B y C tienen la misma paridad, así que B=b²q y A=(s−b)²q. Esto da las particiones enteras de s, incluida A=0.

Un cuadrado perfecto, incluido cero, termina con s=sqrt(C). En otro caso eliminan pares y una aparición impar de2 y3, y prueban solo divisores6k±1. Terminan al superar d³ el residuo decreciente R: todos sus factores primos son≥d, de modo que quedan como máximo dos con multiplicidad. Hay otro factor cuadrado exactamente si R es cuadrado. Las estimaciones flotantes de raíz se corrigen por productos enteros exactos; C≤10^18 y el primer cubo fallido caben en uint64. La rueda reduce divisiones y el límite adaptativo suele terminar antes que probar todos los enteros hasta10^6. El peor tiempo es O(C^(1/3)) y el espacio adicional es O(1). Go lee por los descriptores estándar en un búfer de 64 bytes. La respuesta no supera 500 000 001, así que nueve dígitos y un salto de línea caben en diez bytes. Se conservan bases; cobertura actual se explica aparte.

Los pares actuales usan su evidencia de fuente verificada. Las cinco bases revisadas y el native Rust renovado tienen Accepted nuevos de sus bytes exactos. La rueda C++ intacta conserva su confirmación archivada de fuente. Las observaciones Rust simple/native de 0.062 s / 232KB y 0.031 s / 72KB son históricas. Las bases se conservan independientemente del ranking.

### Nuevas versiones aceptadas

`2117_number_theory_math_optimized.py`. Se eliminan factores primos pequeños, se detectan cuadrados pronto y se enumeran candidatos con una rueda módulo 210 hasta la raíz cúbica del resto reducido. Quedan como máximo dos factores primos; una prueba exacta de cuadrado recupera su contribución. Se mantiene la fórmula de pares con aritmética entera. El programa independiente vacía la salida estándar antes de os._exit(0), evitando la limpieza del intérprete tras escribir la respuesta completa. Cambia el cierre del proceso, no el algoritmo matemático; se conserva la versión sencilla.

Accepted #11328682 (Python 3.12 x64): **0.109 s / 976 KB**. Comparación archivada: `2117_number_theory_optimized.py` (Python 3.12 x64) — 0.218 s / 752 KB (#11325465).

`2117_number_theory_parsing_optimized.rs`. Conserva la fórmula exacta de la parte cuadrada, doce bases Miller-Rabin deterministas y descomposición Brent/Pollard por lotes. Para módulos impares usa Montgomery con base 2^64, sustituyendo división en productos modulares repetidos por multiplicación y desplazamientos. El módulo es menor de 10^18<2^60, por lo que la suma de reducción cabe en u128. Las unidades Montgomery son coprimas con el módulo, conservando las pruebas gcd por lotes. Mantiene E/S native acotada y escritura completa antes de _exit. Mejora constantes aritméticas, sin afirmar una cota determinista de peor tiempo Pollard.

El native Rust renovado tiene Accepted #11334128: 0.046 s / 64 KB y cumple la política común. #11329541 conserva su par histórico 0.031 s / 72KB; no se asigna a la nueva fuente Montgomery.



## Notas por lenguaje

La política común rige todos los lenguajes. La referencia Rust del mismo compilador permite 0.046 s, alcanzado por el native renovado con memoria menor de 1024KB. La base separada necesita corrección, no otra optimización. Go carece de rivales aptos y utiliza la revisión cualitativa vinculada a fuentes, sin inventar puesto numérico. Las tablas documentan pares actuales. [RATING_CRITERIA.md](../../RATING_CRITERIA.md).

Las cinco bases solo aclaran la explicación de salida del residual y conservan la aritmética. Rust native optimizado también cambia la multiplicación modular descrita arriba; conserva comentarios de seguridad y E/S acotada. La evidencia actual se distingue de las medidas históricas.

Rust native usa 12 bases primas y producto modular exacto u128.[Sorenson–Webster,teorema 1.1](https://arxiv.org/html/1509.00864v1) sitúa primer compuesto que pasa 12 por encima de 10¹⁸;apoya primalidad,no peor tiempo Pollard.Brent/Pollard por lotes y reintentos siguen heurísticos en tiempo.Hasta 59 factores primos con multiplicidad,recursión/lista O(L)palabras;entrada/salida de descriptor 256 bytes cada una.Acumulación con signo cabe i64,productos modulares u128.

Estimaciones sqrt C++/Go se corrigen con productos enteros;raíces≤10⁹/siguiente cuadrado caben 64 bits,igual primer cubo fallido.Go entrada 64 bytes/salida 10:respuesta≤500000001,nueve dígitos y salto.Rust completa escritura native antes de_exit;ruedas Python vacían stdout antes deos._exit(0),no ambos flujos.Ni fórmula ni algoritmo cambia por cierre.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2117_number_theory.cpp](2117_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(I+D+L) | AC | 0.031 s | 116 KB | 11333982 |
| [2117_number_theory.go](2117_number_theory.go) | Go 1.14 x64 | number_theory | O(I+D+L) | AC | 0.046 s | 1116 KB | 11333397 |
| [2117_number_theory.java](2117_number_theory.java) | Java 1.8 | number_theory | O(I+D+L) | AC | 0.125 s | 1584 KB | 11333983 |
| [2117_number_theory.py](2117_number_theory.py) | Python 3.12 x64 | number_theory | O(I+D+L) | AC | 0.484 s | 484 KB | 11333514 |
| [2117_number_theory.rs](2117_number_theory.rs) | Rust 1.75 x64 | number_theory | O(I+D+L) | AC | 0.046 s | 216 KB | 11333990 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2117_number_theory_optimized.cpp](2117_number_theory_optimized.cpp) | G++ 13.2 x64 | number_theory | O(I+K+L) | AC | 0.015 s | 112 KB | 11315748 |
| [2117_number_theory_optimized.go](2117_number_theory_optimized.go) \* | Go 1.14 x64 | number_theory | O(I+K+L) | AC | 0.046 s | 276 KB | 11315923 |
| [2117_number_theory_optimized.py](2117_number_theory_optimized.py) \* | Python 3.12 x64 | number_theory | O(I+K+L) | AC | 0.218 s | 752 KB | 11325465 |
| [2117_number_theory_math_optimized.py](2117_number_theory_math_optimized.py) | Python 3.12 x64 | number_theory, math | O(I+K+L) | AC | 0.109 s | 976 KB | 11328682 |
| [2117_number_theory_parsing_optimized.rs](2117_number_theory_parsing_optimized.rs) | Rust 1.75 x64 | number_theory, parsing | Heuristic factoring + O(I); O(L) words | AC | 0.046 s | 64 KB | 11334128 |

\* Antigua rueda Python falla tope de tiempo.Go sin cohorte numérica:se conserva marcador existente de ranking desconocido;revisión cualitativa separada puede aprobar algoritmo.Estrella no es veredicto Accepted;evidencia de nuevos bytes separada.

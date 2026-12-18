# 1602. El ascensor

[Timus 1602](https://acm.timus.ru/problem.aspx?space=1&num=1602) · dificultad 457 · implementation

Problema original de Vladimir Yakovlev, del IX Campeonato Abierto Individual de la Universidad Estatal de los Urales, 1 de marzo de 2008.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Una persona parte del piso n, elige f para bajar andando y llama allí al ascensor para ir al 1; también puede andar hasta el 1. El ascensor inicialmente baja desde k al 1, debe detenerse 15 segundos y solo sube tras finalizar la parada y recibir la llamada elegida. Nadie más lo llama. El ascensor tarda v segundos por piso, caminar requiere u segundos por piso y entrar tarda 5 segundos. Se busca la llegada más temprana al piso 1; entre empates se elige el piso más alto, con menos camino a pie.

Cotas: 1 < k < n < 100 y 0.1 < v < u < 100. Ambos tiempos tienen como máximo dos decimales.

Límite de tiempo: 0.5 segundos. Memoria: 64 MB.

## Entrada

Una línea con enteros n, k y tiempos decimales u, v: 3 ≤ n ≤ 99 y 2 ≤ k ≤ n−1. Las cotas/precisión temporales son las anteriores. Leer u antes que v.

## Salida

Imprimir el piso f, con 1 ≤ f ≤ n. A igual llegada es obligatorio el mayor f.

## Evaluación

`exact` compara toda la salida quitando solo blancos finales. Se pide un entero decimal; blancos iniciales o tokens extra son significativos. La regla de empate hace único el piso.

## Ejemplos

### Ejemplo 1

Entrada:

```
10 3 5 1
```

Salida:

```
7
```

El ascensor está listo en (3−1)·1+15=17 segundos. Llegar a pie al 7 tarda 15 segundos; subida, entrada y vuelta terminan en 17+6+5+6=34. El piso 6 tarda 35 segundos y andar hasta abajo tarda 45 segundos. El ejemplo anterior queda como prueba 19.

## Solución

Convertir u, v a centésimas enteras exactas, completando con cero una cifra decimal ausente. Para f=1 el tiempo es (n−1)u sin entrada al ascensor. Para f≥2 se llama en (n−f)u y el ascensor está listo en R=(k−1)v+1500; sale hacia arriba en max((n−f)u,R). Total: `max((n−f)u,R)+2(f−1)v+500`. Enumerar pisos, conservando el mayor a igual tiempo. Cada opción permitida se evalúa con su verdadera llamada/salida, por lo que el mínimo global es correcto. Centésimas enteras preservan empates exactos.

Las cinco bases usan O(n) operaciones y O(1) estado numérico, sin array de pisos. Leer I bytes añade O(I) tiempo. Python retiene línea y cuatro tokens; ambos Rust guardan texto completo y referencias, O(I) espacio. C++/Go/Java analizan tokens incrementales con búferes de biblioteca; C++ optimizado usa 8192 bytes de entrada, Go 128 y Java 1024 más token actual. Ninguno reserva memoria por número de pisos enumerados. La tabla cuenta trabajo aritmético; aquí se separa entrada textual.

Detalles: no añadir ascensor/entrada a f=1; la llamada no cancela descenso/parada inicial; empates eligen piso alto (prueba 09, pisos 3/4; prueba 10, andar/piso 2); los decimales son centésimas exactas, no aproximaciones binarias.

## Soluciones optimizadas

C++ y Go matemáticos prueban cuatro candidatos. Para f≥2 hay dos rectas alrededor de f=n−R/u: pendiente 2 v−u a la izquierda y 2 v>0 a la derecha. El mínimo entero está en un extremo o en los enteros adyacentes al quiebre. Sea q=n−floor(R/u); limitar 2, n, q−1, q a [2,n] y comparar con andar al 1. La pendiente nula también exige el mayor óptimo. Aritmética y estado O(1), lectura con búfer O(I).

Java optimizado conserva barrido O(n), constantes, centésimas y empate. `FastInput` de 1024 bytes sustituye `Scanner`: n, k se leen como enteros, u, v siguen siendo cadenas para la misma rutina de centésimas. #11324820: 0.109 s / 500 KB, frente a base #11288121: 0.125 s / 1680 KB. Mejora análisis, no transforma el algoritmo en O(1).

Rust optimizado conserva O(n) y texto completo, cambiando análisis general de n, k y subcadenas decimales por acumulación directa de dígitos. Aquí basta el dominio positivo acotado; el auxiliar también admite acumulación con signo. #11328574: 0.015 s / 252 KB frente a base #11288123: 0.062 s / 236 KB. Son parejas separadas; menos tiempo no implica menos memoria.

## Notas de lenguaje

La auditoría actual guardada confirma Accepted exactos de los nueve archivos. Bases C++, Go y Python cumplen los [criterios compartidos](../../RATING_CRITERIA.md); bases Java/Rust no cubren actualmente el conjunto rápido numérico: cada una se cubre con su parser optimizado. C++/Go además tienen las matemáticas de cuatro candidatos, Python solo necesita su base. Las bases Java/Rust se conservan por claridad/corrección, sin exigirles clasificación rápida. Solo se ignora memoria si el candidato usa menos de 1024 KB; Go base con 1096 KB mantiene ambas métricas aplicables. No hace falta copia idéntica Python. Bytes, comentarios y cada pareja propia fuente/compilador/Accepted/tiempo-memoria quedan intactos.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1602_implementation.cpp](1602_implementation.cpp) | G++ 13.2 x64 | implementation | O(n) | AC | 0.015 s | 416 KB | 11288118 |
| [1602_implementation.go](1602_implementation.go) | Go 1.14 x64 | implementation | O(n) | AC | 0.015 s | 1096 KB | 11288119 |
| [1602_implementation.java](1602_implementation.java) | Java 1.8 | implementation | O(n) | AC | 0.125 s | 1680 KB | 11288121 |
| [1602_implementation.py](1602_implementation.py) | Python 3.12 x64 | implementation | O(n) | AC | 0.078 s | 464 KB | 11288120 |
| [1602_implementation.rs](1602_implementation.rs) | Rust 1.75 x64 | implementation | O(n) | AC | 0.062 s | 236 KB | 11288123 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1602_math.cpp](1602_math.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 76 KB | 11315439 |
| [1602_math.go](1602_math.go) | Go 1.14 x64 | math | O(1) | AC | 0.015 s | 268 KB | 11315443 |
| [1602_implementation_optimized.java](1602_implementation_optimized.java) | Java 1.8 | implementation | O(n) | AC | 0.109 s | 500 KB | 11324820 |
| [1602_implementation_optimized.rs](1602_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(n) | AC | 0.015 s | 252 KB | 11328574 |

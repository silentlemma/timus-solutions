# 1794. Obras maestras de la arquitectura mundial

[Timus 1794](https://acm.timus.ru/problem.aspx?space=1&num=1794) · dificultad 197 · implementation

Problema original de Vladislav Isenbaev (preparado por Oleg Dolgorukov), del Concurso Regional de Programación por Equipos de los Urales 2010.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

n estudiantes se sientan en círculo, numerados de 1 a n en sentido
horario, y hablarán uno tras otro en sentido horario. El estudiante i
quiere hablar en el turno aᵢ. Elegir quién habla primero para que el
mayor número posible de estudiantes hable justo en el turno que quiere.
Se acepta cualquier mejor elección.

Límite de tiempo: 1.0 segundo. Memoria: 64 MB.

## Entrada

n (2 ≤ n ≤ 10⁵), luego a₁, …, aₙ (1 ≤ aᵢ ≤ n).

## Salida

El número del estudiante que empieza.

## Evaluación

El verificador real exige un token entero no negativo de solo dígitos en 1..n. Recalcula puntuaciones de todos los inicios y acepta el elegido si alcanza el máximo. Cualquier empate óptimo pasa, incluso la etiqueta mayor; permite ceros iniciales y espacios, rechaza signos/fracciones/tokens extra o ausentes. Ignora el archivo esperado. Hay exactamente n deseos, no se exige el menor índice único.

## Ejemplos

### Ejemplo 1

Entrada:

```
5
3 4 3 4 2
```

Salida:

```
4
```

### Ejemplo 2

Entrada:

```
6
6 1 2 6 1 2
```

Salida:

```
5
```

## Solución

Si empieza k, el estudiante i habla en ((i−k) mod n)+1. Resolver para turno aᵢ da un único voto k=((i−aᵢ) mod n)+1. Un deseo satisfecho corresponde exactamente a su voto y viceversa; contar y elegir máximo es óptimo. Leer n deseos es necesario: O(n) tiempo y O(n) contadores, sin ordenar inicios o probar todas las rotaciones.

Las bases usan n+1 contadores 1..n. C++/Go/Java normalizan dos veces un resto posiblemente negativo; Rust usa rem_euclid sobre diferencias con signo; Python ya da módulo no negativo. C++ vector<int> y Java int[] son con signo, Go []int son enteros nativos, Python lista de objetos int y Rust base infiere contadores con signo de vec![0; …]. Python/Rust retienen entrada física O(L); Python añade tokens y segmento de preferencias, las otras bases leen incrementalmente. Go Scanner usa ScanWords: el límite es por número de hasta seis cifras, no por toda la línea larga.

Cada contador≤n≤100000: 32 bits con o sin signo bastan, 16 bits no. Índices previos a normalizar llegan como máximo a 2 n−1 y caben en tipos ordinarios. Salida hasta seis cifras y salto. Primer ejemplo propio: inicio 4 recibe tres votos e inicio 1 dos. Segundo: 2 y 5 reciben tres cada uno; salida 5 es válida aunque todas fuentes eligen menor empate 2.

Pruebas independientes recorren explícitamente turnos para cada inicio en clases pequeñas. Las grandes usan predecesores en círculo duplicado y ordenación/agrupación, cruzado con oráculo directo en pequeñas. El máximo da 100000 votos al inicio 100000 y comprueba anchura del contador, corrección negativa y etiqueta final.

## Soluciones optimizadas

Distinguir tres compactas. C++ usa n contadores int CON SIGNO, búfer fread 4096 bytes y start=i−(want−1) con índice cero. Por 1−n≤start≤n−1 basta añadir n si negativo, sin módulo. #11308385, 0.015 s /520 KB, frente a #11308931, 0.078 s /568 KB (tiempo−80.8%, memoria−8.5%).

Python también suma condicionalmente, pero almacena array('I'), enteros C sin signo empaquetados (cuatro bytes en plataforma del juez), no lista ni vector<int>. Su generador lee bloques 8192 bytes, conserva dígitos entre bloques y emite el último número en EOF; no retiene preferencias. Elige primer máximo. #11309462, 0.187 s /912 KB, frente a #11308935, 0.125 s /8004 KB: más lenta, mucha menos memoria (tiempo+49.6%, memoria−88.6%). Se conserva alternativa Accepted con estrella; Python sencillo cubre rapidez.

Rust usa n `u32` explícitos y getchar/putchar de C, pero SÍ módulo: (index+n+1−want)% n, numerador sin signo en 1..2 n−1, sin desbordamiento inferior. Solo mejora estricta conserva menor empate, sin String completo/lista de deseos. #11325113, 0.062 s /452 KB, frente a #11308936, 0.031 s /2124 KB: más lento con menos memoria. Todos O(n) tiempo/contadores, distinta E/S fija. Fuentes docentes y comentarios sustantivos conservados.

## Notas por lenguaje

Aplicar [criterios comunes](../../RATING_CRITERIA.md): diez primeros O 15% para toda familia, solo tiempo bajo 1024 KB; 1–10 rivales exactos usan referencia escasa y mayor límite relativo/de un tick. Excluir tiempos ajenos bajo 0.015 s. Una muestra vacía no prueba puesto o cobertura rápida, sin meta separada de primer puesto/mejora 30%.

Caché C++96 rivales: optimizada 1/97 pasa, docente 42/97 falla, memoria ignorada. Java 40: única fuente docente 2/41 pasa (792 KB), sin duplicado optimizado. Go tiene DOS exactos, segundo #9273559, 0.078 s /3224 KB, límites 0.093 s /3707.60 KB admiten base única 0.031 s /2400 KB en AMBAS. Es evidencia numérica escasa, no muestra vacía 1/1.

CPython tiene DIEZ exactos, no los 18 de familia(10 CPython, 8 PyPy). Tercero #11168575, 0.14 s /12656 KB, límite max(relativo 0.1610, tick 0.156)=0.1610 s y 14554.40 KB. Base 0.125 s /8004 KB pasa AMBAS y cubre rapidez Python. Alternativa empaquetada 0.187 s /912 KB falla tiempo y conserva estrella aunque bajo 1024 KB ignore memoria; no es la cobertura rápida.

Rust no tiene actual, pero ampliación da tres Rust 1.25, 1.45, 1.58. Base tiempo 1/4 y memoria 3/4 pasan ambas por puesto; compacta 4/4 pasa solo tiempo con 452 KB. La referencia escasa exacta no aplica a ampliación histórica. Estas observaciones numéricas en caché sustituyen viejas muestras vacías sin cambiar pares Accepted.

## Soluciones

La tabla sencilla incluye las fuentes didácticas preferidas y las alternativas Accepted conservadas. Las notas identifican la base preferida de cada familia.

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1794_implementation.cpp](1794_implementation.cpp) | G++ 13.2 x64 | implementation | O(n) | AC | 0.078 s | 568 KB | 11308931 |
| [1794_implementation.go](1794_implementation.go) | Go 1.14 x64 | implementation | O(n) | AC | 0.031 s | 2400 KB | 11289873 |
| [1794_implementation.java](1794_implementation.java) | Java 1.8 | implementation | O(n) | AC | 0.093 s | 792 KB | 11308933 |
| [1794_implementation.py](1794_implementation.py) | Python 3.12 x64 | implementation | O(n) | AC | 0.125 s | 8004 KB | 11308935 |
| [1794_implementation.rs](1794_implementation.rs) | Rust 1.75 x64 | implementation | O(n) | AC | 0.031 s | 2124 KB | 11308936 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1794_implementation_optimized.cpp](1794_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(N) | AC | 0.015 s | 520 KB | 11308385 |
| [1794_implementation_optimized.py](1794_implementation_optimized.py) \* | Python 3.12 x64 | implementation | O(N) | AC | 0.187 s | 912 KB | 11309462 |
| [1794_implementation_optimized.rs](1794_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(N) | AC | 0.062 s | 452 KB | 11325113 |

\* Accepted; aún no se alcanza la meta de clasificación. Esta versión admite más optimización.

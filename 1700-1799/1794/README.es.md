# 1794. Elegir quién empieza en un círculo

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

La primera línea contiene n (2 ≤ n ≤ 10⁵). La segunda contiene n enteros a₁, …, aₙ (1 ≤ aᵢ ≤ n) en el sentido de las agujas del reloj.

## Salida

El número del estudiante que empieza.

## Evaluación

El verificador lee un índice decimal entre 1 y n y vuelve a contar los votos. Acepta cualquier máximo aunque la muestra elija otro inicio. El segundo ejemplo ilustra un empate.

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

## Soluciones optimizadas

C++ lee bloques de bytes e indexa los contadores desde cero. La diferencia i−aᵢ está estrictamente entre −n y n, por lo que basta sumar n una vez si es negativa, ahorrando dos operaciones de resto. Bajaron tanto el tiempo como la memoria registrados.

## Notas por lenguaje

Python ya calcula un resto no negativo y Rust usa rem_euclid. Python y Rust conservan la entrada, Go lee palabras y Java lee bytes. Con números de anchura acotada, todas las versiones usan O(n) de espacio y eligen el primer máximo.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1794_implementation.cpp](1794_implementation.cpp) | G++ 13.2 x64 | implementation | O(n) | AC | 0.078 s | 572 KB | 11341612 |
| [1794_implementation.go](1794_implementation.go) | Go 1.14 x64 | implementation | O(n) | AC | 0.031 s | 2436 KB | 11341610 |
| [1794_implementation.java](1794_implementation.java) | Java 1.8 | implementation | O(n) | AC | 0.093 s | 796 KB | 11341609 |
| [1794_implementation.py](1794_implementation.py) | Python 3.12 x64 | implementation | O(n) | AC | 0.125 s | 8248 KB | 11341608 |
| [1794_implementation.rs](1794_implementation.rs) | Rust 1.75 x64 | implementation | O(n) | AC | 0.046 s | 2128 KB | 11341611 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1794_implementation_optimized.cpp](1794_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(N) | AC | 0.015 s | 520 KB | 11308385 |

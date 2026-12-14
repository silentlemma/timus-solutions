# 1496. Nombres de equipo repetidos

[Timus 1496](https://acm.timus.ru/problem.aspx?space=1&num=1496) · dificultad 49 · implementation

Problema original de Sergey Pupyrev, del Decimotercer Campeonato por Equipos de Programación para Escolares de la Región de Sverdlovsk, 14 de octubre de 2006.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

En los últimos 10 minutos de un concurso llegaron N envíos
(0 ≤ N ≤ 100), cada uno de un equipo con un nombre de hasta 30 letras
minúsculas y cifras. Hay que escribir, en cualquier orden, todos los
equipos que enviaron más de una vez.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

La primera línea contiene N. Cada una de las N líneas siguientes contiene un nombre de equipo de hasta 30 caracteres a–z y 0–9.

## Salida

Los equipos con más de un envío, uno por línea.

## Comprobación

El verificador divide la salida en nombres separados por espacio en blanco y compara el conjunto con los equipos repetidos esperados. Cada nombre debe aparecer exactamente una vez; se rechazan duplicados, omisiones y nombres extra. El orden y el formato de espacios son libres. Sin equipos repetidos, la salida vacía es válida.

## Ejemplos

### Ejemplo 1

Entrada:

```
8
alpha
beta
alpha
gamma
beta
beta
delta
alpha
```

Salida:

```
alpha
beta
```

## Solución

Se cuentan los envíos de cada equipo y se imprime una sola vez cada nombre con contador superior a uno. El orden de primera aparición es opcional, pero hace estable la salida. Los contadores C++ usan map ordenado; los demás mapas hash. Las cotas detalladas de tiempo y memoria se indican debajo.

Sean L <= 30 la longitud máxima del nombre, D <= N los equipos distintos e I los bytes de entrada.

Espacio de las implementaciones conservadas, incluyendo entrada y salida: C++/Go/Java/Python/Rust (básicas): `O(D*L+I+N)`; Go optimizado: `O(N*Lmax+B)`, pues el mapa reserva capacidad para N envíos, Lmax=30 es la anchura fija de la clave y B representa los búferes fijos de E/S; solo se ocupan D claves; C++ optimizado: `O(D*L+L)`; Java optimizado: `O(D*L+L+B)`. C++ imprime cada nombre repetido inmediatamente; Java guarda como máximo una entrada de respuesta por equipo distinto. Aquí L es la longitud del nombre más largo y D el número de equipos distintos. I indica bytes de entrada; N/n es el número de elementos, D el número de dígitos o nombres distintos definido arriba, L la longitud de texto/línea correspondiente y B un búfer fijo o del token más largo. Los campos canónicos acotados pueden hacer constante la parte de entrada. El algoritmo matemático y las cotas temporales de las tablas no cambian.

Con longitud de nombre L<=30, contar con un mapa ordenado cuesta O(N*L*log(N+1)). El conteo hash es O(N*L) esperado con operaciones habituales; una cota conservadora sin asumir ausencia de colisiones es O(N^2*L). Esto no demuestra un fallo adversarial concreto.

Detalles a tener en cuenta:

- un equipo que envió muchas veces se escribe una sola vez (prueba 01);
- los nombres son texto, así que «0» y «00» son equipos distintos
  (prueba 04);
- si ningún equipo se repite, la salida queda vacía (pruebas 02, 03,
  05).

## Soluciones optimizadas

Las soluciones optimizadas (C++, Java) no guardan la lista de primeras
apariciones: un equipo entra en la respuesta en cuanto se lee su segundo
envío. C++ lo imprime en ese momento; Java lo añade a un `StringBuilder`
e imprime toda la respuesta al final. El orden de la salida difiere del
de las soluciones sencillas, lo que el enunciado permite.

C++ optimizado lee nombres con `scanf` en un búfer de 31 bytes en lugar de `iostream`. Java optimizado lee bloques de 256 bytes y extrae a mano cada nombre, de hasta 30 caracteres, en lugar de usar `Scanner`.

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

La alternativa Go usa claves de valor fijas: 30 bytes de nombre y su longitud, sin crear un slice temporal y una cadena por envío. Un estado uint8 distingue no visto, visto una vez y ya emitido; la segunda aparición añade los bytes del nombre y un salto al búfer fijo. El orden es libre, por lo que no hace falta lista de primeras apariciones. Con Lmax=30, trabajo hash esperado O(N·Lmax), conservador O(N²·Lmax); se guardan claves distintas y búferes fijos limitados por los 100 envíos máximos.

## Notas por lenguaje

Las implementaciones básicas legibles ya proporcionan cobertura que cumple los criterios con fuentes verificadas para Python; esas familias no necesitan otro archivo rápido. Las tablas conservan el Accepted propio y las mediciones emparejadas de cada implementación restante.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1496_implementation.cpp](1496_implementation.cpp) | G++ 13.2 x64 | implementation | O(NL log(N+1)) | AC | 0.015 s | 412 KB | 11287227 |
| [1496_implementation.go](1496_implementation.go) | Go 1.14 x64 | implementation | O(NL) expected; O(N²L) conservative worst | AC | 0.015 s | 1116 KB | 11287228 |
| [1496_implementation.java](1496_implementation.java) | Java 1.8 | implementation | O(NL) expected; O(N²L) conservative worst | AC | 0.156 s | 3944 KB | 11287230 |
| [1496_implementation.py](1496_implementation.py) | Python 3.12 x64 | implementation | O(NL) expected; O(N²L) conservative worst | AC | 0.062 s | 336 KB | 11287229 |
| [1496_implementation.rs](1496_implementation.rs) | Rust 1.75 x64 | implementation | O(NL) expected; O(N²L) conservative worst | AC | 0.031 s | 412 KB | 11287231 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1496_implementation_optimized.cpp](1496_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(NL log(N+1)) | AC | 0.015 s | 184 KB | 11303613 |
| [1496_implementation_optimized.java](1496_implementation_optimized.java) | Java 1.8 | implementation | O(NL) expected; O(N²L) conservative worst | AC | 0.093 s | 428 KB | 11303755 |
| [1496_implementation_optimized.go](1496_implementation_optimized.go) | Go 1.14 x64 | implementation | O(NL) expected; O(N²L) conservative worst | AC | 0.015 s | 836 KB | 11339605 |

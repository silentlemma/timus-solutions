# 1457. Posición media para distancias al cuadrado

[Timus 1457](https://acm.timus.ru/problem.aspx?space=1&num=1457) · dificultad 69 · math

Problema original de Nikita Rybak, Dmitry Kovalioff e Ilya Grebnov, de Timus Top Coders: Second Challenge.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Dadas N coordenadas enteras P[i] en una recta (1≤N≤1000, 0≤P[i]≤10⁶), halle una coordenada real x que minimice la distancia cuadrática media (1/N)·Σ(x−P[i])². Imprima x con al menos seis cifras fraccionarias.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

La primera línea contiene N (1≤N≤1000). La segunda contiene las N coordenadas enteras P[i], con 0≤P[i]≤1000000.

## Salida

El mejor punto.

## Evaluación

El comprobador local específico calcula la suma entera A y N a partir de la entrada. Acepta un único token numérico finito con al menos seis cifras fraccionarias si |N·x−A|≤N/(2·10⁶). Es un error absoluto fijo de hasta 0.0000005 y permite ambos redondeos en un punto medio exacto a seis decimales. La multiplicación decimal por N evita depender del redondeo de la referencia almacenada.

## Ejemplos

### Ejemplo 1

Entrada:

```
4
0 2 7 10
```

Salida:

```
4.750000
```

## Solución

La media de (x − P[i])² es una parábola en x cuya derivada
2 (x − media) se anula en la media aritmética de las posiciones, así
que la respuesta es la suma dividida entre N. La suma es como mucho 10⁹
y cabe en un entero de 32 bits con signo. `O(N)`.

Detalles a tener en cuenta:

- el redondeo a seis cifras puede variar entre lenguajes cuando la media
  termina justo en un cinco, como 1/128 (prueba 05); se acepta cualquier
  respuesta dentro de la precisión pedida.

## Soluciones optimizadas

versión optimizada en Python. Lee todos los enteros de la entrada binaria en una lista. El primer elemento es el número de posiciones N. La suma comienza en −N para cancelar la cabecera y obtener exactamente la suma de las coordenadas. Así, la función sum recorre la lista sin copiar una porción. Divide el total por N e imprime seis decimales. Tanto el tiempo como el espacio auxiliar son O(N).

Java optimizado analiza enteros a mano en lugar de Scanner y formatea la media sin un formateador general. Redondea con aritmética entera exacta, (sum*10^6+N/2)/N, y escribe la parte entera y exactamente seis cifras decimales.

Comparaciones registradas: Java: igual tiempo con menos memoria; Python: menos tiempo y memoria. Son observaciones de mediciones emparejadas del juez, no garantía de aceleración portable.

## Notas por lenguaje

Rigen los [criterios comunes](../../RATING_CRITERIA.md): diez primeros o 15% en muestras normales, sustituidos por referencia/fluctuación/tick con 1–10 rivales del compilador exacto. Memoria se ignora sólo estrictamente bajo 1024 KB. Rivales menores de 0.015 s se excluyen; sólo nuestro tiempo usa suelo.

Las implementaciones básicas legibles ya proporcionan cobertura que cumple los criterios con fuentes verificadas para Rust; esas familias no necesitan otro archivo rápido. Las tablas conservan el Accepted propio y las mediciones emparejadas de cada implementación restante.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1457_math.cpp](1457_math.cpp) | G++ 13.2 x64 | math | O(N) | AC | 0.001 s | 144 KB | 11286425 |
| [1457_math.go](1457_math.go) | Go 1.14 x64 | math | O(N) | AC | 0.015 s | 1120 KB | 11286427 |
| [1457_math.java](1457_math.java) | Java 1.8 | math | O(N) | AC | 0.109 s | 2612 KB | 11286431 |
| [1457_math.py](1457_math.py) | Python 3.12 x64 | math | O(N) | AC | 0.078 s | 504 KB | 11286429 |
| [1457_math.rs](1457_math.rs) | Rust 1.75 x64 | math | O(N) | AC | 0.015 s | 252 KB | 11286434 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1457_math_optimized.java](1457_math_optimized.java) | Java 1.8 | math | O(N) | AC | 0.109 s | 412 KB | 11303608 |
| [1457_math_optimized.py](1457_math_optimized.py) | Python 3.12 x64 | math | O(N) | AC | 0.062 s | 432 KB | 11328147 |

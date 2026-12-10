# 1787. Cola tras el servicio

[Timus 1787](https://acm.timus.ru/problem.aspx?space=1&num=1787) · dificultad 25 · simulation

Problema original de Bulat Zaynullin, del Concurso Regional por Equipos de Programación de los Urales 2010.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un semáforo deja girar k coches por minuto. Durante el minuto i llegan
aᵢ coches nuevos al giro, que al principio estaba vacío. ¿Cuántos
coches esperan al cabo de n minutos?

Límite de tiempo: 1.0 segundo. Memoria: 64 MB.

## Entrada

La primera línea contiene k y n (1 ≤ k, n ≤ 100). La segunda contiene
n cantidades de llegadas a₁, …, aₙ (0 ≤ aᵢ ≤ 100), separadas por espacios.

## Salida

El número de coches que esperan.

## Evaluación

Exactamente un token entero no negativo en escritura canónica: la cola tras el minuto n. Se ignoran espacios; valores o escrituras distintos, fracciones y tokens extra o ausentes fallan. La respuesta es única, sin tolerancia numérica.

## Ejemplos

### Ejemplo 1

Entrada:

```
4 5
1 8 2 0 10
```

Salida:

```
6
```

### Ejemplo 2

Entrada:

```
3 4
9 0 0 5
```

Salida:

```
2
```

## Solución

Partir de q₀=0. En el minuto i hay qᵢ₋₁+aᵢ coches y salen min(k, qᵢ₋₁+aᵢ), por lo que qᵢ=max(0, qᵢ₋₁+aᵢ−k). Es conservación exacta y la inducción prueba el contador final. La capacidad sin usar desaparece; no se acumula. Debe leerse cada aᵢ: O(n) tiempo y O(1) estado de cola.

El almacenamiento de entrada difiere.

Espacio de las implementaciones conservadas, incluyendo entrada y salida: C++/Go/Java (todas las conservadas): `O(1)`; Python (básicas): `O(I+n)`; Rust (básicas): `O(I)`. I indica bytes de entrada; N/n es el número de elementos, D el número de dígitos o nombres distintos definido arriba, L la longitud de texto/línea correspondiente y B un búfer fijo o del token más largo. Los campos canónicos acotados pueden hacer constante la parte de entrada. El algoritmo matemático y las cotas temporales de las tablas no cambian.

Con aᵢ≤100 y k≥1, 0≤qᵢ≤99 i≤9900; antes del servicio qᵢ₋₁+aᵢ≤9901. int con signo basta y la salida ocupa hasta cuatro cifras más salto de línea. Los ejemplos propios tienen colas 0, 4, 2, 0, 6 y 6, 3, 0, 2. En el primero suma(aᵢ)−nk=1, no 6; invertir llegadas deja 1, no 6. El ejecutor publicado usa la referencia C++ del manifiesto para los casos generados y respuestas guardadas para los fijos. Una cola FIFO y la máxima suma de sufijo son comprobaciones matemáticas alternativas, no oráculos adicionales de la suite publicada.

## Soluciones optimizadas

Toda fuente optimizada conserva la recurrencia y se mantienen las cinco bases. C++ sustituye iostream por scanf/printf. Java usa 256 bytes de entrada, 128 de salida y 20 de cifras.

Go analiza dígitos con cursor local en búfer recargable de 256 bytes; un token puede cruzar recargas. Acumulación negativa, signos opcionales y EOF conservan la entrada legal no negativa, sin reflexión ni entrada completa. La salida decimal usa 24 bytes temporales/de almacenamiento y escrituras completas; aquí necesita como máximo cinco bytes. Go y Java usan O(1) espacio auxiliar y O(n) procesamiento numérico (O(I) con relleno físico).

## Notas por lenguaje

Las implementaciones básicas legibles ya proporcionan cobertura que cumple los criterios con fuentes verificadas para Python; esas familias no necesitan otro archivo rápido. Las tablas conservan el Accepted propio y las mediciones emparejadas de cada implementación restante.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1787_simulation.cpp](1787_simulation.cpp) | G++ 13.2 x64 | simulation | O(n) | AC | 0.015 s | 392 KB | 11303509 |
| [1787_simulation.go](1787_simulation.go) | Go 1.14 x64 | simulation | O(n) | AC | 0.031 s | 1076 KB | 11289817 |
| [1787_simulation.java](1787_simulation.java) | Java 1.8 | simulation | O(n) | AC | 0.125 s | 1680 KB | 11289820 |
| [1787_simulation.py](1787_simulation.py) | Python 3.12 x64 | simulation | O(n) | AC | 0.078 s | 420 KB | 11289819 |
| [1787_simulation.rs](1787_simulation.rs) | Rust 1.75 x64 | simulation | O(n) | AC | 0.046 s | 248 KB | 11303511 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1787_simulation_optimized.cpp](1787_simulation_optimized.cpp) | G++ 13.2 x64 | simulation | O(n) | AC | 0.015 s | 124 KB | 11303637 |
| [1787_simulation_optimized.java](1787_simulation_optimized.java) | Java 1.8 | simulation | O(N) time; O(1) auxiliary space | AC | 0.093 s | 352 KB | 11334942 |
| [1787_parsing_optimized.go](1787_parsing_optimized.go) | Go 1.14 x64 | parsing | O(n) | AC | 0.031 s | 792 KB | 11334927 |

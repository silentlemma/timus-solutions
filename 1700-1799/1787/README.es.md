# 1787. Cola tras el servicio

[Timus 1787](https://acm.timus.ru/problem.aspx?space=1&num=1787) · dificultad 25 · simulation

Problema original de Bulat Zaynullin, del Concurso Regional por Equipos de Programación de los Urales 2010.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Accepted actuales verificados.** Estos archivos revisados tienen Accepted propios con fuentes cotejadas: `1787_parsing_optimized.go` — #11334927, 0.031 s / 792 KB; `1787_simulation_optimized.java` — #11334942, 0.093 s / 352 KB; `1787_simulation_optimized.py` — #11334954, 0.14 s / 256 KB. Las tablas toman tiempo y memoria de una sola entrega indicada. Las comparaciones y posiciones marcadas como históricas se refieren a entregas anteriores y no sustituyen las tablas actuales. Se conservan las versiones básicas legibles.

**Comprobación de ranking actual con tablas guardadas.** Familias cubiertas: cpp, go, java, python, rust. Por debajo de 1024 KB se omite memoria; desde 1024 KB se comprueban ambas métricas. Se conservan las bases didácticas aunque sean lentas si otro archivo cubre el lenguaje.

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

El almacenamiento de entrada difiere. Las bases C++/Go/Java leen un valor cada vez con estado acotado de bibliotecas. Python base read().split() y el desempaquetado con estrella retienen todos los tokens/enteros; cars[: n] añade un segmento: O(n) datos más O(I) entrada física. Rust base retiene todo String, O(I). Python optimizado cambia la lista entera por map, pero read().split() aún crea todos los tokens byte de inmediato y su iterador los retiene. La conversión es perezosa, no el almacenamiento de tokens: sigue siendo O(n) tokens más O(I), no O(1) total.

Con aᵢ≤100 y k≥1, 0≤qᵢ≤99 i≤9900; antes del servicio qᵢ₋₁+aᵢ≤9901. int con signo basta y la salida ocupa hasta cuatro cifras más salto de línea. Los ejemplos propios tienen colas 0, 4, 2, 0, 6 y 6, 3, 0, 2. En el primero suma(aᵢ)−nk=1, no 6; invertir llegadas deja 1, no 6. El ejecutor publicado usa la referencia C++ del manifiesto para los casos generados y respuestas guardadas para los fijos. Una cola FIFO y la máxima suma de sufijo son comprobaciones matemáticas alternativas, no oráculos adicionales de la suite publicada.

## Soluciones optimizadas

**Mediciones históricas.** Toda fuente optimizada conserva la recurrencia y se mantienen las cinco bases. C++ sustituye iostream por scanf/printf: #11303637, 0.015 s /124 KB, frente a base #11303509, 0.015 s /392 KB. Java usa 256 bytes de entrada, 128 de salida y 20 de cifras: Accepted exacto #11327468, 0.109 s /316 KB, frente a #11289820, 0.125 s /1680 KB. Java histórico #11303638, 0.125 s /364 KB, es otro par, no la medida de entonces.

**Mediciones históricas.** Go analiza dígitos con cursor local en búfer recargable de 256 bytes; un token puede cruzar recargas. Acumulación negativa, signos opcionales y EOF conservan la entrada legal no negativa, sin reflexión ni entrada completa. La salida decimal usa 24 bytes temporales/de almacenamiento y escrituras completas; aquí necesita como máximo cinco bytes. #11329124, 0.015 s /796 KB, frente a #11289817, 0.031 s /1076 KB. Go y Java usan O(1) espacio auxiliar y O(n) procesamiento numérico (O(I) con relleno físico).

**Mediciones históricas.** La fuente Python con iterador aún retiene tokens split creados de inmediato. Su PyPy 3.10 Accepted #11324248 es 0.125 s /244 KB frente a base CPython 3.12 #11289819, 0.078 s /420 KB: más lenta, con menos memoria. Se conserva como alternativa Accepted con estrella; la base CPython ya cubre velocidad. No mezclar pares de ejecuciones, y menor memoria por sí sola no implica admisión de entonces.

## Notas por lenguaje

Los [criterios comunes](../../RATING_CRITERIA.md) usan diez primeros O 15% superior para toda familia, solo tiempo bajo 1024 KB; con 1–10 rivales exactos se usa referencia escasa y mayor límite relativo/de un tick. Se excluyen tiempos ajenos bajo 0.015 s; no hay meta de primer puesto ni mejora 30% separada.

**Mediciones históricas.** Caché C++: 518 rivales, ambas fuentes tiempo 1/519 pasan. Java: 754, optimizada 65/755 pasa 15%, se ignoran 316 KB. No hay estrella Java en la tabla: la afirmación antigua de conservarla era contradictoria. Base docente falla tiempo 308/755 y memoria 327/755 pero permanece. Python: 428 rivales de entonces de familia(380 CPython, 48 PyPy), base 50/429 pasa 15%; alternativa PyPy 400/429 falla y conserva estrella pese a memoria 1/429, pues ambas están bajo 1024 KB.

Go tiene NUEVE rivales exactos: tercera referencia #10940693, 0.015 s /1136 KB, límites 0.031 s /1306.40 KB. Base 0.031 s /1076 KB pasa ambas; optimizada #11334927 con 0.031 s /792 KB solo tiempo. Rust tiene CUATRO: tercera #11199552, 0.046 s /96 KB, límite temporal efectivo 0.062 s. Su única fuente legible 0.046 s /248 KB pasa solo tiempo, sin duplicado optimizado. Son datos numéricos en caché, no puestos en vivo ni excepciones manuales.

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
| [1787_simulation_optimized.py](1787_simulation_optimized.py) \* | PyPy 3.10 x64 | simulation | O(n) | AC | 0.14 s | 256 KB | 11334954 |
| [1787_parsing_optimized.go](1787_parsing_optimized.go) | Go 1.14 x64 | parsing | O(n) | AC | 0.031 s | 792 KB | 11334927 |

\* Accepted; aún no se alcanza el objetivo de [RATING_CRITERIA.md](../../RATING_CRITERIA.md). Esta versión puede optimizarse más.

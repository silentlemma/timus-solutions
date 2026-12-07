# 1494. Comprobar el orden de extracción de una pila

[Timus 1494](https://acm.timus.ru/problem.aspx?space=1&num=1494) · dificultad 90 · simulation

Problema original de Alex Samsonov, del Decimotercer Campeonato por Equipos de Programación para Escolares de la Región de Sverdlovsk, 14 de octubre de 2006.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Las bolas 1, 2, …, N (1 ≤ N ≤ 100000) deben meterse en la única
tronera en este orden. De vez en cuando un inspector sacaba de la
tronera la última bola que había entrado, y al final las sacó todas.
Dado el orden en que el inspector sacó las bolas, hay que escribir
«Cheater» si no pudieron meterse en el orden correcto, y «Not a proof»
en otro caso.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

La primera línea contiene N. Cada una de las N líneas siguientes contiene
el número de una bola, en el orden en que el inspector las sacó.

## Salida

«Cheater» o «Not a proof».

## Comprobación

El repositorio compara toda la salida tras quitar solo el espacio en blanco final. Los espacios iniciales, cambios del espaciado interno y tokens extra son significativos: es comparación exacta de texto, no de tokens.

## Ejemplos

### Ejemplo 1

Entrada:

```
4
2
1
4
3
```

Salida:

```
Not a proof
```

### Ejemplo 2

Entrada:

```
4
3
1
4
2
```

Salida:

```
Cheater
```

## Solución

La tronera es una pila: las bolas entran como 1, 2, …, N y el inspector
siempre saca la de arriba. Se repite la partida: se meten las bolas en
orden y, tras cada una, se sacan bolas mientras la de arriba sea la
siguiente de la lista del inspector. Esperar nunca ayuda, porque una
bola que no está arriba sigue tapada hasta que se va todo lo que tiene
encima. Si así se saca toda la lista, el orden era posible. `O(N)`.

Las versiones sencillas usan O(N) memoria algorítmica auxiliar para el orden observado y una pila de hasta N bolas. En particular, Python sencillo conserva los tokens completos, la lista ordinaria de enteros `taken` y la lista dinámica `pocket`; no usa un arreglo compacto sin signo. Rust también conserva la cadena completa y valores analizados. Los lectores completos retienen I bytes además de O(N) entradas. Cada bola se apila y desapila como máximo una vez, por lo que el tiempo es O(N).

Detalles a tener en cuenta:

- una bola tapada por otra posterior no puede salir antes: 3, 4, 1, 2
  es imposible (pruebas 02, 05);
- sacar todas las bolas al final invierte el orden, y sacar cada una al
  momento lo mantiene; ambos son posibles (gen4, gen5);
- un solo intercambio en una partida real suele bastar para hacerla
  imposible (gen3).

## Soluciones optimizadas

Las variantes optimizadas comprueban las extracciones al leerlas, sin guardar todo su orden. C++ usa getchar; Go, un lector fijo y una pila int32; Java y Rust, bloques de bytes fijos. Cada bola entra y sale como máximo una vez: O(N) de tiempo y O(N) elementos. Python también comprueba cada extracción con una lista preasignada y conserva la línea actual y sus tokens. Las bases guardan el orden observado y lo reproducen.

La variante Python por paquetes guarda palabras no vacías de32 bits ordenadas. Un máximo nuevo introduce las bolas consecutivas omitidas. Una bola anterior debe ser el bit más alto de la última palabra; al quitarlo se descarta la palabra vacía. Cada entrada combina índice y máscara en como máximo44 bits para N≤100000. No copia un entero de N bits por extracción ni recorre palabras vacías. Tiempo total O(N), O(ceil(N/32)) paquetes y lector fijo de4096 bytes. Todo se calcula desde la entrada, sin tabla de respuestas generada.

La pila CPython y los paquetes PyPy son implementaciones distintas con recibos propios. Las tablas mantienen el paquete opcional y su marcador; la variante CPython admisible cubre Python. Las mediciones entre intérpretes no aíslan una aceleración algorítmica.

## Notas por lenguaje

La auditoría actual del código exacto confirma Java y Rust sencillos y sus versiones optimizadas. C++, Go y Python sencillos se conservan como docentes; los archivos optimizados válidos cubren esas posiciones. Admisión y marcas siguen los [criterios comunes](../../RATING_CRITERIA.md), incluido solo tiempo por debajo de 1024 KB. Los dos Python optimizados usan pila y paquetes distintos y conservan por separado sus recibos CPython/PyPy reales.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1494_simulation.cpp](1494_simulation.cpp) | G++ 13.2 x64 | simulation | O(N) | AC | 0.093 s | 1540 KB | 11287211 |
| [1494_simulation.go](1494_simulation.go) | Go 1.14 x64 | simulation | O(N) | AC | 0.062 s | 7684 KB | 11303301 |
| [1494_simulation.java](1494_simulation.java) | Java 1.8 | simulation | O(N) | AC | 0.109 s | 1300 KB | 11303468 |
| [1494_simulation.py](1494_simulation.py) | Python 3.12 x64 | simulation | O(N) | AC | 0.140 s | 15568 KB | 11287213 |
| [1494_simulation.rs](1494_simulation.rs) | Rust 1.75 x64 | simulation | O(N) | AC | 0.031 s | 2704 KB | 11287216 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1494_simulation_optimized.cpp](1494_simulation_optimized.cpp) | G++ 13.2 x64 | simulation | O(N) | AC | 0.031 s | 512 KB | 11303751 |
| [1494_simulation_optimized.go](1494_simulation_optimized.go) | Go 1.14 x64 | simulation | O(N) | AC | 0.031 s | 1304 KB | 11336006 |
| [1494_simulation_optimized.java](1494_simulation_optimized.java) | Java 1.8 | simulation | O(N) | AC | 0.125 s | 844 KB | 11303752 |
| [1494_simulation_optimized.py](1494_simulation_optimized.py) | Python 3.12 x64 | simulation | O(N) time and space | AC | 0.14 s | 4160 KB | 11326685 |
| [1494_bitmask_simulation.py](1494_bitmask_simulation.py) \* | PyPy 3.10 x64 | bitmask, simulation | O(N) time; O(ceil(N/32)) packets + fixed buffer | AC | 0.171 s | 3748 KB | 11336064 |
| [1494_simulation_optimized.rs](1494_simulation_optimized.rs) | Rust 1.75 x64 | simulation | O(N) | AC | 0.015 s | 604 KB | 11303754 |

\* Accepted; esta alternativa PyPy no alcanza la meta actual de clasificación. La cobertura Python corresponde a versión optimizada en Python en CPython, que cumple tiempo y memoria. La implementación distinta con paquetes se conserva con su propio par de mediciones.

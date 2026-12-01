# 1494. Monobillar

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

N y luego las N bolas en el orden en que las sacó el inspector.

## Salida

«Cheater» o «Not a proof».

## Comprobación

El repositorio compara toda la salida tras quitar solo el espacio en blanco final. Los espacios iniciales, cambios del espaciado interno y tokens extra son significativos: es comparación exacta de texto, no de tokens.

## Ejemplos

### Ejemplo 1

Entrada:

```
2
2
1
```

Salida:

```
Not a proof
```

### Ejemplo 2

Entrada:

```
3
3
1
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

`1494_bitmask_simulation.py`. Representa la pila pendiente con paquetes no vacíos ordenados de 32 bits, no una celda entera por bola. Un máximo nuevo inserta solo el intervalo omitido; una bola antigua debe ser el bit mayor del último paquete antes de quitarlo. Índice y máscara van juntos: sin copiar un entero de N bits ni recorrer palabras vacías. N<=100000 limita cada paquete a 44 bits; O(N) trabajo total, O(ceil(N/32)) paquetes más lector de 4096 bytes. bitmask_simulation determinista difiere de las pilas explícitas conservadas. Métrica actual PyPy, par previo CPython separado.

Fuente exacto: PyPy 3.10 x64 Accepted #11327514: 0.14 s / 3764 KB. Puestos guardados del grupo de compilador del 2026-11-20, tiempo y luego memoria: 20/164; 1/164. Admisión estricta usa tiempo y memoria con 1024 KB o más: diez primeros o 15% superior, empates comparten puesto y corte se redondea arriba. Ambas implementaciones Python cumplen el criterio común actual y no llevan asterisco; no hay otra meta lingüística de primer puesto. La variante anterior conservada tiene su par propio #11326685 (Python 3.12 x64): 0.14 s / 4160 KB; no mezclar métricas ni runtimes. Bases didácticas intactas.

- `1494_bitmask_simulation.py`: 0.14 s / 3764 KB; base didáctica conservada `1494_simulation.py` (Python 3.12 x64): 0.14 s / 15568 KB.

`1494_simulation_optimized.py` procesa cada bola del generador de tokens por líneas, apila las consecutivas todavía no vistas hasta ella y exige que esté en la cima. La tronera es una lista Python preasignada de N entradas; termina con la primera contradicción. A diferencia de `1494_simulation.py`, no conserva el orden para reproducirlo después; la sencilla también usa listas Python ordinarias. La antigua ejecución optimizada #11303753 con arreglo compacto es otra versión histórica. Tiempo O(N), espacio O(N) entradas de pila más la línea actual y sus tokens.

Accepted exacto CPython 3.12 #11326685: 0.14 s / 4160 KB. Comparación guardada 2026-11-20 de compiladores actuales: tiempo 20/164, memoria 1/164. Ambas métricas exigidas pasan diez primeros o 15% superior, redondeando el corte porcentual hacia arriba. Ambas implementaciones Python cumplen el criterio común actual y no llevan asterisco; no hay otra meta lingüística de primer puesto.

El envío optimizado documentado antes #11303753 (Python 3.12 x64) registró 0.171 s / 832 KB. El actual CPython 3.12 registra menor tiempo y mayor memoria. Son medidas emparejadas de ejecuciones distintas; la comparación incluye elección de intérprete y variabilidad del juez.

- `1494_simulation_optimized.py`: 0.14 s / 4160 KB; base didáctica conservada `1494_simulation.py` (Python 3.12 x64): 0.14 s / 15568 KB.

Los archivos de pila optimizados C++, Go, Java y Rust procesan observaciones mientras simulan, sin guardar el orden completo. C++ usa `getchar`; Go un lector de 4 KiB, pila int32 y salida literal; Java sustituye StreamTokenizer por análisis de bytes de 4 KiB; Rust evita retener toda la entrada con un lector de 4 KiB. Las parejas actuales muestran C++ 0.093 s / 1540 KB → 0.031 s / 512 KB; Go 0.062 s / 7684 KB → 0.046 s / 1312 KB; Java 0.109 s / 1300 KB → 0.125 s / 844 KB; Rust 0.031 s / 2704 KB → 0.015 s / 604 KB. Java registra más tiempo y menos memoria; los otros tres muestran menos tiempo. Son ejecuciones emparejadas del juez, no experimentos causales aislados.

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
| [1494_simulation_optimized.go](1494_simulation_optimized.go) | Go 1.14 x64 | simulation | O(N) | AC | 0.046 s | 1312 KB | 11303612 |
| [1494_simulation_optimized.java](1494_simulation_optimized.java) | Java 1.8 | simulation | O(N) | AC | 0.125 s | 844 KB | 11303752 |
| [1494_simulation_optimized.py](1494_simulation_optimized.py) | Python 3.12 x64 | simulation | O(N) time and space | AC | 0.14 s | 4160 KB | 11326685 |
| [1494_bitmask_simulation.py](1494_bitmask_simulation.py) | PyPy 3.10 x64 | bitmask, simulation | O(N) time; O(ceil(N/32)) packets + fixed buffer | AC | 0.14 s | 3764 KB | 11327514 |
| [1494_simulation_optimized.rs](1494_simulation_optimized.rs) | Rust 1.75 x64 | simulation | O(N) | AC | 0.015 s | 604 KB | 11303754 |

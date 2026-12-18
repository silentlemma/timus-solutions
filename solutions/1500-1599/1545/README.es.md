# 1545. Palabras con una inicial dada

[Timus 1545](https://acm.timus.ru/problem.aspx?space=1&num=1545) · dificultad 50 · implementation

Problema original de Evgeny Krokhalev, del XI Campeonato Universitario por Equipos de Programación de los Urales, Ekaterimburgo, 21 de abril de 2007.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un diccionario contiene N ≤ 1000 jeroglíficos, cada uno escrito con dos
letras minúsculas. Dada una letra tecleada, hay que escribir los
jeroglíficos que empiezan por ella.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

Primero 1 ≤ N ≤ 1000. Las siguientes N líneas contienen exactamente dos letras latinas minúsculas; se permiten duplicados. La última línea contiene una letra latina de consulta.

## Salida

Las entradas que coinciden, una por línea, en cualquier orden; nada si
no hay ninguna.

## Evaluación

El repositorio usa un comprobador semántico y acepta cualquier salida que satisfaga estas condiciones. El comprobador exige una entrada por línea de respuesta y compara listas ordenadas conservando multiplicidades. Si no hay coincidencias, se admite salida vacía. Las coincidencias pueden aparecer en cualquier orden; deben conservarse los duplicados.

## Ejemplos

### Ejemplo 1

Entrada:

```
7
az
aa
ba
ac
aa
zz
za
a
```

Salida:

```
az
aa
ac
aa
```

## Solución

Se compara la primera letra de cada entrada con la tecleada y se
escriben las coincidencias en el orden de entrada. `O(N)`.

Detalles a tener en cuenta:

- sin coincidencias la salida queda vacía (pruebas 02, 05);
- una entrada que aparece dos veces se escribe dos veces (prueba 03);
- la letra debe ir primero: una coincidencia en el segundo lugar no
  cuenta (prueba 05).

Filtrar entradas de dos bytes cuesta O(N). Los programas guardan el diccionario o referencias a tokens antes de la consulta, por lo que el almacenamiento es O(N), incluido un posible búfer de respuesta O(N). C++ optimizado reserva capacidad máxima Nmax = 1000; no es un algoritmo en flujo de espacio constante respecto al tamaño variable del diccionario. Los lectores de toda la entrada retienen además O(I) bytes, incluidos blancos. El bucle abstracto de comparación solo añade O(1) estado aparte de entrada y salida retenidas. Python crea además una porción temporal de la lista con O(N) referencias durante el filtrado, incluso sin coincidencias; el espacio total sigue siendo O(N + I).

## Soluciones optimizadas

C++ optimizado guarda las entradas de dos letras en un arreglo local de cadenas C de tres bytes en vez de std::string. Las lee con scanf("%2s") y emite coincidencias con puts, conservando el orden y las entradas coincidentes repetidas.

Java optimizado guarda las entradas de dos letras en arreglos de bytes, lee bloques de 256 bytes y escribe un único arreglo de respuesta, sin Scanner ni cadenas de diccionario. Rust optimizado guarda pares de bytes y escribe mediante un BufWriter pequeño. Ambos conservan el orden y las entradas coincidentes repetidas.

Comparaciones registradas: C++: igual tiempo con menos memoria; Java: igual tiempo con menos memoria; Rust: menos tiempo y memoria. Son observaciones de mediciones emparejadas del juez, no garantía de aceleración portable.

## Notas por lenguaje

Rigen los [criterios comunes](../../RATING_CRITERIA.md): diez primeros o 15% superior para las cinco familias; con menos de 1024 KB solo tiempo. Si hay 1–10 rivales elegibles en el compilador exacto, se sustituyen puestos por la primera/segunda/tercera referencia robusta y 15% de tolerancia, con al menos un tick mostrado en tiempo. Se excluyen rivales menores de 0.015 s antes de seleccionar la muestra; el tiempo propio menor de 0.015 s se eleva a 0.015 s. Los empates comparten puesto.

Las implementaciones básicas legibles ya proporcionan cobertura que cumple los criterios con fuentes verificadas para Python; esas familias no necesitan otro archivo rápido. Las tablas conservan el Accepted propio y las mediciones emparejadas de cada implementación restante.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1545_implementation.cpp](1545_implementation.cpp) | G++ 13.2 x64 | implementation | O(N) | AC | 0.015 s | 392 KB | 11287555 |
| [1545_implementation.go](1545_implementation.go) | Go 1.14 x64 | implementation | O(N) | AC | 0.031 s | 1104 KB | 11287556 |
| [1545_implementation.java](1545_implementation.java) | Java 1.8 | implementation | O(N) | AC | 0.093 s | 1804 KB | 11287558 |
| [1545_implementation.py](1545_implementation.py) | Python 3.12 x64 | implementation | O(N) | AC | 0.062 s | 460 KB | 11287557 |
| [1545_implementation.rs](1545_implementation.rs) | Rust 1.75 x64 | implementation | O(N) | AC | 0.046 s | 236 KB | 11287559 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1545_implementation_optimized.cpp](1545_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(N) | AC | 0.015 s | 120 KB | 11303617 |
| [1545_implementation_optimized.java](1545_implementation_optimized.java) | Java 1.8 | implementation | O(N) | AC | 0.093 s | 416 KB | 11339561 |
| [1545_implementation_optimized.rs](1545_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(N) | AC | 0.015 s | 196 KB | 11303760 |

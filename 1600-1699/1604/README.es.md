# 1604. En el País de los Tontos

[Timus 1604](https://acm.timus.ru/problem.aspx?space=1&num=1604) · dificultad 139 · greedy

Problema original de Alexander Ipatov (idea de Alexander Toropov), del IX Campeonato Abierto Individual de la Universidad Estatal de los Urales, 1 de marzo de 2008.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Hay k tipos de señales de límite de velocidad, nᵢ señales del tipo i y
como mucho 10000 señales en total. Hay que colocarlas todas a lo largo
de una carretera para que los conductores cambien de velocidad lo más a
menudo posible: hay un cambio en la primera señal y en cada señal
distinta de la anterior. Vale cualquier orden óptimo.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

k y luego n₁, …, nₖ, donde 1 ≤ k ≤ 10000, cada nᵢ es positivo
y su suma no supera 10000.

## Salida

Imprimir exactamente n=Σnᵢ IDs enteros en orden, cada uno en 1..k, usando i exactamente nᵢ veces. Maximizar cambios contando la primera señal como cambio. Se acepta cualquier orden óptimo, no solo el del ejemplo.

## Comprobación

El verificador separa por blancos y exige exactamente n tokens enteros formados solo por dígitos. Comprueba cada multiplicidad nᵢ; junto con la longitud esto excluye IDs fuera de 1..k. Exige max(0,2 m−n−1) pares adyacentes iguales, con m=max nᵢ: son n−max(0,2 m−n−1) cambios. No compara con el archivo testigo esperado; admite otro orden óptimo y espacios/saltos arbitrarios entre IDs. Rechaza tokens faltantes/extra, cantidades o IDs incorrectos y adyacencias subóptimas.

## Ejemplos

### Ejemplo 1

Entrada:

```
3
3 1 1
```

Salida:

```
1 2 1 3 1
```

Aquí m=3,n=5 y el mínimo de vecinos iguales es 0. El tipo 1 aparece tres veces y los otros una; intercambiar 2 y 3 también es válido. El ejemplo anterior queda como prueba 08.

## Solución

Cambiar de velocidad lo más a menudo posible significa tener los menos
vecinos iguales posibles. Sea m la mayor cantidad y n el total. Las
otras n − m señales parten las m señales del tipo más común en como
mucho n − m + 1 grupos, así que hay al menos max(0, 2 m − n − 1) vecinos
iguales.

Un orden voraz alcanza esa cota: se coloca siempre el tipo con más
señales restantes, salvo que haya sido la señal anterior, y entonces el
tipo con la segunda mayor cantidad. Un montículo da ambos en
`O(log(k+1))`, así que todo el orden cuesta `O(n log(k+1))`.

Las pruebas usan un verificador que cuenta los vecinos iguales y los
compara con la cota. La cota se contrastó con una búsqueda exhaustiva
sobre todos los órdenes de conjuntos pequeños de señales.

Detalles a tener en cuenta:

- los vecinos iguales son inevitables exactamente cuando 2 m > n + 1,
  y el voraz los deja juntos al final (prueba 05); con 2 m = n + 1
  todavía se pueden evitar (pruebas 02 y 04);
- tomar siempre el tipo más común sin mirar la señal anterior lo repite;
  tomar los tipos por turnos sin mirar las cantidades puede agotar los
  otros tipos demasiado pronto (prueba 07).

Para todo k≥1, el heap usa O(n log(k+1)), incluida la salida Θ(n) cuando k=1; n≥k también cubre construirlo. Se cuentan operaciones enteras acotadas e IDs emitidos; analizar texto se cuenta aparte. Heap vivo O(k), estado voraz O(1). Bases C++/Java/Python y Rust base/parseo retienen O(n) respuestas o texto decimal (hasta cinco dígitos por ID); Go base emite con búfer y heap vivo O(k). C++ empaquetado también emite en flujo, pero reserva 10000 ints aunque k sea menor. Go tipado y Java optimizado usan heap O(k) y búferes fijos. Python empaquetado mantiene heap O(k) y bloques de 256 IDs, liberando tokens antes del bucle; entrada/tokens completos añaden O(I) al leer. Rust en flujo conserva O(I+k) entrada/heap; Rust de parseo además retiene toda la salida. Costes del asignador/GC son distintos de estas cotas de datos vivos.

## Soluciones optimizadas

`1604_constructive.py`. Construcción distinta sin heap. Aquí T=n y K=k. Se elige la clase A más frecuente. Si f_A≤ceil(T/2), coloca A primero en posiciones pares y otros en pares/impares restantes; frecuencias≤f_A evitan que grupo que cruza toque su propio tramo par. Si domina, empieza con 2 f_A−T copias de A y alterna cada otro signo con A: logra cota inevitable max(0,2 f_A−T−1) vecinos iguales. Cualquier testigo óptimo sirve, sin exigir orden del heap. K,T≤10000 caben en contadores/IDs uint16; La entrada se repone en bloques de 512 bytes reteniendo el token incompleto; la salida usa bloques de 128 IDs. Los temporales de cortes permanecen en O(T). O(K+T) tiempo/espacio, sin índice ordenado. Conserva heap didáctico y optimizado. CPython elegido 0.062 s / 944 KB.

Fuente exacto: Python 3.12 x64 Accepted #11327876: 0.062 s / 944 KB. Puestos guardados del grupo de compilador del 2026-11-20, tiempo y luego memoria: 1/112; 1/112. Admisión estricta usa solo tiempo bajo 1024 KB: diez primeros o 15% superior, empates comparten puesto y corte se redondea arriba. Ambas son primeras, sin asterisco. La variante anterior conservada tiene su par propio #11304460 (Python 3.12 x64): 0.093 s / 1028 KB; no mezclar métricas ni runtimes. Bases didácticas intactas.

- `1604_constructive.py`: 0.062 s / 944 KB; base didáctica conservada `1604_greedy.py` (Python 3.12 x64): 0.093 s / 1776 KB.

La solución optimizada en C++ empaqueta un tipo y su cuenta en un solo
`int`, cuenta·2¹⁴ + tipo: los dos valen como mucho 10000, menos que
2¹⁴ = 16384, así que los campos no se solapan, y comparar los números
empaquetados compara primero las cuentas y luego los tipos, igual que
con los pares. El montículo es un arreglo fijo de 10000 de esos números
manejado con `std::push_heap` y `std::pop_heap` en lugar de una
`priority_queue` de pares, y los tipos se imprimen con `printf` según
salen en lugar de juntarse en una cadena: [1604_greedy_optimized.cpp](1604_greedy_optimized.cpp).

La solución optimizada en Go escribe su propio montículo sobre un slice
de señales con espacio reservado para k entradas, en lugar de
`container/heap`, que convierte cada señal que entra y sale en un valor
`interface{}` y le reserva memoria. Los números se leen byte a byte del
`bufio.Reader` en lugar de con `fmt.Fscan`: [1604_greedy_optimized.go](1604_greedy_optimized.go).

La solución optimizada en Java pasa a la `PriorityQueue` una clase
`Comparator` normal en lugar de una lambda, cuyo primer uso carga
maquinaria adicional del entorno de ejecución. Cuando se coloca un tipo,
su arreglo ya ha salido del montículo, así que la solución baja la
cuenta en ese mismo arreglo y lo devuelve en lugar de crear uno nuevo
por cada señal. Los tipos salen por un `BufferedWriter` en lugar de un
`StringBuilder`: [1604_greedy_optimized.java](1604_greedy_optimized.java).

La solución optimizada en Python empaqueta la entrada del montículo
(−cuenta, tipo) en un solo entero, −cuenta·(k + 1) + tipo, en lugar de
una tupla: el tipo va de 1 a k, por debajo de la base k + 1, así que
los enteros se comparan exactamente igual que las tuplas, y `divmod`
recupera los dos campos. Lee la entrada como bytes, libera la lista de
tokens antes del bucle principal y escribe los tipos en tandas de 256 en
lugar de guardar todo el orden en memoria: [1604_greedy_optimized.py](1604_greedy_optimized.py).

La solución optimizada en Rust escribe cada tipo con un `BufWriter` en
cuanto lo coloca, en lugar de juntar hasta 10000 cadenas en un `Vec` y
unirlas en otra cadena más: [1604_greedy_optimized.rs](1604_greedy_optimized.rs).

### Mejora medida

Los porcentajes siguientes comparan históricamente las parejas de recibos de las tablas; no son requisitos actuales de admisión. Todas las versiones siguen Accepted. Reducción negativa indica mayor coste; una pareja de tiempos no demuestra aceleración general. El asterisco solo corresponde al objetivo común de clasificación.

- `1604_greedy_optimized.cpp`: reducción de tiempo +0.00%; reducción de
  memoria +49.32%; base: `1604_greedy.cpp`.

- `1604_greedy_optimized.go`: reducción de tiempo +51.61%; reducción de
  memoria +49.27%; base: `1604_greedy.go`.

- `1604_greedy_optimized.java`: reducción de tiempo +19.87%; reducción
  de memoria +64.35%; base: `1604_greedy.java`.

- `1604_greedy_optimized.py`: reducción de tiempo +0.00%; reducción de
  memoria +42.12%; base: `1604_greedy.py`.

- `1604_greedy_optimized.rs`: reducción de tiempo -313.33%; reducción de
  memoria +56.70%; base: `1604_greedy.rs`.

### Nuevas versiones aceptadas

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

`1604_greedy_parsing_optimized.rs`. Se mantienen el algoritmo y los tipos enteros. Los tokens decimales se convierten directamente; los negativos se acumulan con su signo para representar también el mínimo entero con signo. No cambian el almacenamiento de entrada ni la complejidad del algoritmo.

Accepted #11328575 (Rust 1.75 x64): **0.031 s / 988 KB**. Comparación archivada: `1604_greedy.rs` (Rust 1.75 x64) — 0.015 s / 1044 KB (#11288144).

## Notas de lenguaje

Se conservan doce implementaciones distintas. La cobertura numérica actual viene de heaps base/optimizados C++/Go/Java, Python `1604_constructive.py` y Rust `1604_greedy_parsing_optimized.rs`, cada uno con Accepted ligado a su fuente. Python empaquetado y Rust en flujo conservan sus asteriscos de clasificación, no de incorrección. Las bases separadas requieren corrección, no clasificación rápida. Los [criterios compartidos](../../RATING_CRITERIA.md) ignoran memoria solo estrictamente por debajo de 1024 KB: Python constructivo de 944 KB y Rust de parseo de 988 KB usan solo tiempo; Python de 1028 KB, Go de 1108 KB y Java de 1232 KB comparan ambas métricas aplicables. Rust de parseo conserva la lista de salida base, no es el archivo en flujo. Los porcentajes históricos siguientes no son otra admisión por mejorar 30%. Bytes, comentarios y parejas Accepted permanecen intactos.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1604_greedy.cpp](1604_greedy.cpp) | G++ 13.2 x64 | greedy | O(n log(k+1)) | AC | 0.015 s | 292 KB | 11288133 |
| [1604_greedy.go](1604_greedy.go) | Go 1.14 x64 | greedy | O(n log(k+1)) | AC | 0.031 s | 2184 KB | 11288136 |
| [1604_greedy.java](1604_greedy.java) | Java 1.8 | greedy | O(n log(k+1)) | AC | 0.156 s | 3456 KB | 11288142 |
| [1604_greedy.py](1604_greedy.py) | Python 3.12 x64 | greedy | O(n log(k+1)) | AC | 0.093 s | 1776 KB | 11288140 |
| [1604_greedy.rs](1604_greedy.rs) | Rust 1.75 x64 | greedy | O(n log(k+1)) | AC | 0.015 s | 1044 KB | 11288144 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1604_greedy_optimized.cpp](1604_greedy_optimized.cpp) | G++ 13.2 x64 | greedy | O(n log(k+1)) | AC | 0.015 s | 148 KB | 11304457 |
| [1604_greedy_optimized.go](1604_greedy_optimized.go) | Go 1.14 x64 | greedy | O(n log(k+1)) | AC | 0.015 s | 1108 KB | 11304458 |
| [1604_greedy_optimized.java](1604_greedy_optimized.java) | Java 1.8 | greedy | O(n log(k+1)) | AC | 0.125 s | 1232 KB | 11304459 |
| [1604_greedy_optimized.py](1604_greedy_optimized.py) \* | Python 3.12 x64 | greedy | O(n log(k+1)) | AC | 0.093 s | 1028 KB | 11304460 |
| [1604_constructive.py](1604_constructive.py) | Python 3.12 x64 | constructive | O(K+T) time and storage | AC | 0.062 s | 944 KB | 11327876 |
| [1604_greedy_optimized.rs](1604_greedy_optimized.rs) \* | Rust 1.75 x64 | greedy | O(n log(k+1)) | AC | 0.062 s | 452 KB | 11304461 |
| [1604_greedy_parsing_optimized.rs](1604_greedy_parsing_optimized.rs) | Rust 1.75 x64 | greedy, parsing | O(n log(k+1)) | AC | 0.031 s | 988 KB | 11328575 |

\* Accepted; aún no se alcanza el objetivo de [RATING_CRITERIA.md](../../RATING_CRITERIA.md). Esta versión puede optimizarse más.

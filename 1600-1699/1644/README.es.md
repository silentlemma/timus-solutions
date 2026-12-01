# 1644. Un montón de nueces

[Timus 1644](https://acm.timus.ru/problem.aspx?space=1&num=1644) · dificultad 100 · implementation

Problema original de Alexey Samsonov, del USU Junior Contest, octubre de 2008.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Una regla booleana monótona desconocida para cantidades enteras es falsa en 2 y verdadera en 10. Cada observación da una cantidad de 3 a 9 y una etiqueta: `hungry` significa falso, `satisfied` verdadero. Busca la menor cantidad verdadera en toda regla compatible con las observaciones. Si no existe ninguna regla, informa contradicción. Se permiten observaciones repetidas y n puede ser cero.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

La primera línea contiene el entero n,0≤n≤100. Cada una de las siguientes n líneas da una cantidad entera de 3 a 9 y una palabra `hungry` o `satisfied`.

## Salida

El menor número de nueces que seguro basta, o `Inconsistent`.

## Evaluación

El repositorio usa `judging: tokens`: un entero decimal exacto o `Inconsistent`, distinguiendo mayúsculas. Ignora blancos iniciales/finales; rechaza tokens extra/ausentes, ceros iniciales, punto decimal u otra palabra. Pide la cota garantizada, no solo un umbral posible. Sin observaciones son posibles 3..10: la respuesta es 10.

## Ejemplos

### Ejemplo 1

Entrada:

```
3
4 hungry
8 satisfied
6 hungry
```

Salida:

```
8
```

### Ejemplo 2

Entrada:

```
2
7 satisfied
7 hungry
```

Salida:

```
Inconsistent
```

## Solución

Se toma la mayor cantidad con hambre, empezando en 2, y la menor
cantidad satisfecha, empezando en 10. Las anotaciones encajan con un
umbral monótono exactamente cuando la segunda es mayor; entonces la
respuesta es la menor cantidad satisfecha, pues nada menor se ha visto
saciar. Si no, `Inconsistent`. `O(n)`.

Detalles a tener en cuenta:

- sin anotaciones la respuesta es 10 (prueba 03), y con solo anotaciones
  de hambre sigue siendo 10 (prueba 04);
- la misma cantidad anotada de las dos maneras es una contradicción
  (prueba 06).

Las respuestas coinciden con una implementación aceptada independiente
en 180 conjuntos aleatorios de anotaciones.

Equivalentemente, considera todos los umbrales de 3 a 10 compatibles: el mayor es la menor cantidad suficiente en todos los casos posibles. En el primer ejemplo pueden ser 7 u 8;7 no está garantizado y la respuesta es 8.

## Soluciones optimizadas

Java [1644_implementation_optimized.java](1644_implementation_optimized.java) conserva máximo hungry y mínimo satisfied, inicialmente 2 y 10. Usa arreglos fijos de entrada 256 bytes, salida 128 bytes y dígitos 20 bytes; distingue las palabras válidas por la primera letra y consume el resto. Una vez hungry≥full la contradicción no se repara: puede responder sin leer más. #11327467 es 0,109 s / 412 KB; la muestra del 20 de noviembre de 2026 dio tiempo 17/121 y memoria 3/121. Cumple la política actual sin asterisco. El anterior #11303630 fue 0,125 s / 400 KB, otro par histórico; Java didáctico conserva 0,125 s / 1708 KB.

Python [1644_implementation_optimized.py](1644_implementation_optimized.py) itera exactamente n pares cantidad/veredicto en bytes sin dos cortes alternos. Retiene los tokens: O(I) de espacio para I bytes; los dos extremos numéricos solos son O(1). Vacía stdout antes de os._exit(0). El CPython 3.12 exacto actual #11327032 registra 0,078 s / 736 KB: menos tiempo mostrado y más memoria que los 0,109 s / 444 KB didácticos. Ambos están bajo 1024 KB, así que solo se compara tiempo; cumple y no lleva asterisco. Los puestos históricos del 20 de noviembre de 2026 fueron tiempo 3/53, memoria 50/53. El PyPy 3.10 anterior #11325477, 0,156 s / 212 KB, es otra ejecución histórica, no la medición elegida CPython. No se combina su memoria con tiempo CPython; la comparación 0,109→0,156 s y 444→212 KB solo corresponde a aquel PyPy.

C++ [1644_implementation_optimized.cpp](1644_implementation_optimized.cpp) usa scanf, un arreglo de char de diez bytes y `%9s`: satisfied tiene nueve caracteres y cabe con terminador. La primera letra distingue las dos palabras válidas. 0,015 s / 128 KB se compara con 0,015 s / 388 KB del didáctico, sin reducción temporal medida.

Rust [1644_implementation_optimized.rs](1644_implementation_optimized.rs) usa C getchar, primer byte del veredicto y consume el resto sin String; escribe con C putchar y veinte bytes de dígitos. Dos límites, O(n) de trabajo numérico y O(1) de estado explícito más búferes C. #11324867 registra 0,031 s / 64 KB frente al didáctico #11288490 con 0,015 s / 220 KB; se conserva honestamente el mayor tiempo mostrado.

## Notas por lenguaje

C++/Go/Java didácticos leen una observación y conservan dos límites, estado numérico vivo acotado más E/S/cadenas generales. Python didáctico retiene cadenas divididas y dos cortes de listas de referencias; Rust guarda String de entrada y `Vec<&str>`, espacio O(I+n). Python optimizado elimina cortes, pero conserva tokens de bytes. Todas hacen O(n) de observaciones más inicio/salida fijos: O(n+1), incluido n=0; analizar el texto cuesta O(I).

La caché actual admite las bases C++/Go/Rust y las cuatro alternativas optimizadas. Java/Python didácticos se conservan por claridad sin exigir velocidad optimizada. Rigen los [criterios comunes](../../RATING_CRITERIA.md): solo tiempo estrictamente bajo 1024 KB, referencia/tick para muestras pequeñas del compilador exacto, sin primer puesto separado ni mejora del 30% como admisión. Los puestos PyPy del 18 de noviembre de 2026, tiempo 53/53 y memoria 1/53, y la ausencia de rivales Rust entonces son observaciones históricas, no admisión actual. Cumplir hoy no inventa un puesto pasado. Las nueve fuentes exactas, comentarios útiles y pares de tablas no cambian.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1644_implementation.cpp](1644_implementation.cpp) | G++ 13.2 x64 | implementation | O(n) | AC | 0.015 s | 388 KB | 11303499 |
| [1644_implementation.go](1644_implementation.go) | Go 1.14 x64 | implementation | O(n) | AC | 0.031 s | 1084 KB | 11288487 |
| [1644_implementation.java](1644_implementation.java) | Java 1.8 | implementation | O(n) | AC | 0.125 s | 1708 KB | 11288489 |
| [1644_implementation.py](1644_implementation.py) | Python 3.12 x64 | implementation | O(n) | AC | 0.109 s | 444 KB | 11288488 |
| [1644_implementation.rs](1644_implementation.rs) | Rust 1.75 x64 | implementation | O(n) | AC | 0.015 s | 220 KB | 11288490 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1644_implementation_optimized.cpp](1644_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(n) | AC | 0.015 s | 128 KB | 11303768 |
| [1644_implementation_optimized.java](1644_implementation_optimized.java) | Java 1.8 | implementation | O(N) time; O(1) auxiliary space | AC | 0.109 s | 412 KB | 11327467 |
| [1644_implementation_optimized.rs](1644_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(N) | AC | 0.031 s | 64 KB | 11324867 |
| [1644_implementation_optimized.py](1644_implementation_optimized.py) | Python 3.12 x64 | implementation | O(n) time; O(I) space | AC | 0.078 s | 736 KB | 11327032 |

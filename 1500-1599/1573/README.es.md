# 1573. Producto de las opciones de la receta

[Timus 1573](https://acm.timus.ru/problem.aspx?space=1&num=1573) · dificultad 108 · math

Problema original de Alexander Ipatov, del USU Junior Contest (XIV Campeonato Abierto por Equipos de Programación para Escolares de la Región de Sverdlovsk), octubre de 2007.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Tres bolsas contienen B reactivos azules, R rojos e Y amarillos, entre 1 y 100 de cada color. Una receta pide un reactivo de cada uno de K colores distintos, con 1 ≤ K ≤ 3. Cuenta los conjuntos posibles para esa receta. Los reactivos individuales de cada bolsa son distintos; cambiar cualquiera de los elegidos da otro conjunto.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

La primera línea contiene B, R e Y. La segunda contiene K (1 ≤ K ≤ 3). Cada una de las K líneas siguientes contiene un color distinto: Blue, Red o Yellow.

## Salida

El número de maneras.

## Evaluación

Las pruebas del repositorio comparan todo el texto de salida, ignorando solo el espacio en blanco final. Conserva los espacios significativos, los saltos de línea, las mayúsculas y la puntuación.

## Ejemplos

### Ejemplo 1

Entrada:

```
7 4 9
3
Red
Yellow
Blue
```

Salida:

```
252
```

## Solución

Cada color de la receta toma un reactivo de su propia bolsa, y las
elecciones son independientes, así que la respuesta es el producto de
los tamaños de las bolsas que nombra la receta. Es como mucho
100³ = 10⁶. `O(K)`.

Detalles a tener en cuenta:

- la entrada da las bolsas en el orden azul, rojo, amarillo, mientras
  que la receta del ejemplo empieza por el rojo;
- solo cuentan los colores de la receta (pruebas 02, 03).

## Soluciones optimizadas

versión optimizada en Java. Conserva el producto de elecciones independientes de las bolsas de colores distintos requeridos. Iniciales B/R/Y identifican Blue/Red/Yellow; omite el resto sin crear cadenas de receta. Entrada de 1024 bytes y salida numérica directa reducen costes. Como máximo tres factores de hasta 100 caben en int: O(K) trabajo para K colores y espacio auxiliar fijo. Conserva la demostración combinatoria y fuente simple.

La solución optimizada en C++ lee con `scanf` en lugar de `iostream` y
elige la bolsa por la primera letra del color, ya que Blue, Red y Yellow
empiezan por letras distintas, en lugar de buscar el nombre en un
`std::map` de cadenas. Cada color se lee en un búfer de 7 bytes,
suficiente para el nombre más largo, Yellow, y el producto se guarda en
`int`, que basta porque no pasa de 10⁶: {versión optimizada en C++}.

La solución optimizada en Rust guarda los tamaños de las tres bolsas en
tres variables y elige uno con un `match` sobre el nombre del color en
lugar de construir un `HashMap`: {versión optimizada en Rust}.

versión optimizada en Python. Conserva el producto de cantidades disponibles de los colores distintos de la receta. Asocia directamente los nombres ASCII en bytes Blue, Red, Yellow con cantidades enteras, sin entrada decodificada ni claves de texto. Hace O(K) multiplicaciones y guarda O(K) tokens, con K<=3 y producto hasta 10^6. Cambia representación y sobrecarga, no la regla combinatoria. El programa independiente para el juez vacía stdout antes de os._exit(0), omitiendo la finalización normal del intérprete. Los recursos observados dependen de la implementación completa y del entorno; no aíslan una ganancia de memoria debida a la salida. El cambio de salida por sí solo no mejora la complejidad asintótica y su beneficio de ejecución no se garantiza en otras plataformas. La versión sencilla no cambia.

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

versión optimizada en Go. Se conservan el algoritmo y sus casos límite. Se sustituye fmt por conversión de números y palabras y un búfer de salida reutilizable. La entrada completa se guarda en bytes: se intercambia ese espacio por un menor coste de la E/S general.

## Notas por lenguaje

Rigen los [criterios comunes](../../RATING_CRITERIA.md): diez primeros o 15% superior para las cinco familias; con menos de 1024 KB solo tiempo. Si hay 1–10 rivales elegibles en el compilador exacto, se sustituyen puestos por la primera/segunda/tercera referencia robusta y 15% de tolerancia, con al menos un tick mostrado en tiempo. Se excluyen rivales menores de 0.015 s antes de seleccionar la muestra; el tiempo propio menor de 0.015 s se eleva a 0.015 s. Los empates comparten puesto. Ni mejorar 30% ni un objetivo independiente de primer puesto admiten una versión ahora.

La cobertura actual usa C++/Python básicos admisibles y Go/Java optimizados. Rust básico tiene una aprobación cualitativa individual renovada, ligada al código exacto y al enunciado aclarado, porque no hay rivales numéricos elegibles. Candidato y referencia C++ no cambiaron; la aprobación no inventa un puesto numérico. Rust optimizado sigue como alternativa Accepted de ranking desconocido. PyPy conserva la marca de tiempo incumplido; CPython básico ya cubre Python.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1573_math.cpp](1573_math.cpp) | G++ 13.2 x64 | math | O(K) | AC | 0.015 s | 416 KB | 11287812 |
| [1573_math.go](1573_math.go) | Go 1.14 x64 | math | O(K) | AC | 0.015 s | 1084 KB | 11287815 |
| [1573_math.java](1573_math.java) | Java 1.8 | math | O(K) | AC | 0.125 s | 1628 KB | 11287819 |
| [1573_math.py](1573_math.py) | Python 3.12 x64 | math | O(K) | AC | 0.078 s | 452 KB | 11287817 |
| [1573_math.rs](1573_math.rs) | Rust 1.75 x64 | math | O(K) | AC | 0.015 s | 408 KB | 11287824 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1573_math_optimized.cpp](1573_math_optimized.cpp) | G++ 13.2 x64 | math | O(K) | AC | 0.015 s | 128 KB | 11304264 |
| [1573_math_optimized.java](1573_math_optimized.java) | Java 1.8 | math | O(K) time; O(1) auxiliary space | AC | 0.078 s | 364 KB | 11338272 |
| [1573_math_optimized.rs](1573_math_optimized.rs) | Rust 1.75 x64 | math | O(K) | AC | 0.046 s | 224 KB | 11304268 |
| [1573_math_optimized.py](1573_math_optimized.py) \* | PyPy 3.10 x64 | math | O(K) | AC | 0.109 s | 232 KB | 11324919 |
| [1573_math_optimized.go](1573_math_optimized.go) | Go 1.14 x64 | math | O(K) | AC | 0.015 s | 948 KB | 11328571 |

\* Accepted; aún no se alcanza el objetivo de [RATING_CRITERIA.md](../../RATING_CRITERIA.md). Esta versión puede optimizarse más.

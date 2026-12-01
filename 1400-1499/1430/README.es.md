# 1430. Crimen y castigo

[Timus 1430](https://acm.timus.ru/problem.aspx?space=1&num=1430) · dificultad 461 · number_theory

Problema original de Nikita Rybak, Ilya Grebnov y Dmitry Kovalioff, de Timus Top Coders: First Challenge.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Los artículos cuestan A o B cada uno, se puede comprar cualquier
cantidad de cada uno y hay N para gastar (1 ≤ A, B, N ≤ 2·10⁹). Hay que
hallar cantidades x e y con x·A + y·B ≤ N lo mayor posible; vale
cualquier par óptimo.

Límite de tiempo: 0.5 segundos. Límite de memoria: 64 MB.

## Entrada

A, B y N.

## Salida

x e y.

## Evaluación

El repositorio usa un comprobador semántico y acepta cualquier salida que satisfaga estas condiciones. Emite dos cantidades no negativas en el orden original de precios. El coste no debe superar N y debe igualar el máximo gasto posible; cualquier par óptimo empatado es válido.

## Ejemplos

### Ejemplo 1

Entrada:

```
8 5 22
```

Salida:

```
2 1
```

## Solución

Sea A ≥ B (si no, se intercambian y luego se intercambia la respuesta).
Si x ≥ B, entonces B artículos de precio A pueden cambiarse por A de
precio B con el mismo total, así que alguna respuesta óptima tiene
x < B; y x·A ≤ N da x ≤ N / A. Así que x va de 0 a min(N / A, B − 1), y
para cada x el resto compra y = (N − x·A) / B artículos de precio B.
Como A ≥ B, o bien B ≤ √N o bien N / A < √N, así que hay como mucho unos
44 722 valores de x; además el bucle para en cuanto se gasta justo N.
`O(√N)`.

Detalles a tener en cuenta:

- productos como x·A caben en 32 bits con signo (pruebas 03, 06);
- si ambos precios superan N, no se compra nada (prueba 12);
- la respuesta no es única, así que las pruebas usan un verificador
  (prueba 02).

## Soluciones optimizadas

Las nuevas versiones C++, Go y Rust mantienen la enumeración acotada. Con A≥B y g=gcd(A,B), B/g artículos de precio A se cambian por A/g de precio B sin alterar el coste; basta 0≤x≤min(floor(N/A),B/g−1). El sobrante r=(N−xA) mod B parte de N mod B y se actualiza restando A mod B, sumando B al hacerse negativo: no hay división dentro del bucle. Se conserva el menor sobrante y se recupera y al final. Todo coste es múltiplo de g: N mod g es una cota inferior demostrada que permite salir pronto. El peor caso sigue O(√N), más Euclides; mejoran aritmética y constantes. La E/S acotada de Go y el C runtime de Rust reducen almacenamiento. Se conservan las bases; Python reutiliza su fuente sencillo y Java usa la alternativa FastInput.

Python reutiliza su base válida y Java usa FastInput separado. Java sencilla queda para enseñanza e incumple memoria 15/17; optimizada de 492 KB cumple tiempo 6/17. Python de 468 KB cumple tiempo 6/19 ignorando memoria. Se eliminan ambas estrellas sencillas: Java no es un objetivo separado y Python ya cumple. No se duplican fuentes idénticos.

`1430_number_theory_optimized.java`. Java conserva el algoritmo y las estructuras descritas para la versión sencilla. Un búfer fijo de bytes y FastInput sustituyen Scanner y su maquinaria de expresiones regulares y configuración regional. Los enteros se analizan directamente; las cadenas siguen decodificándose como UTF-8 cuando se solicitan y los decimales mantienen conversión numérica explícita. La anticipación guarda un token solo cuando hace falta. El algoritmo de salida no cambia. Se elimina el coste del análisis general; la tabla describe el trabajo algorítmico, con lectura lineal en bytes y un búfer acotado.

Frente a `1430_number_theory.java`: tiempo 0.109 s → 0.109 s; memoria 1684 KB → 492 KB.

## Notas por lenguaje

Todas usan O(1) estado aritmético: sólo contadores, restos y gcd escalares, sin tabla del tamaño del presupuesto. Python/Rust sencillo con lectura completa conservan además I bytes; alternativas Go/Rust acotadas usan búferes fijos. Tiempo base O(√N); variantes gcd/resto añaden O(log min(A,B)) de Euclides. C++ usa long long, Go optimizado int64 y Rust u64 para intermedios; la suma temporal del resto no tiene por qué caber en 32 bits con signo aunque el gasto final≤N.

Los [criterios comunes](../../RATING_CRITERIA.md) ignoran memoria sólo estrictamente bajo 1024 KB, excluyen rivales menores de 0.015 s y sólo aplican suelo a nuestro tiempo. C++ optimizado cumple tiempo 1/45, base 29/45 no. Java optimizada y Python sencilla cumplen como arriba. Rust sin rivales actuales usa un resultado Rust 1.45 elegible y ambas versiones cumplen tiempo 2/2. Go no tiene ranking rival elegible; su estrella indica admisión numérica desconocida, no fallo medido.

Las tres revisiones de comentarios en C++/Go/Rust optimizados ya tienen Accepted nuevos para las fuentes exactas del lote de 160 archivos. Se conservan código ejecutable y versiones sencillas. La aprobación privada Go se actualiza con los nuevos hashes y Accepted del candidato y la referencia C++; la comparación histórica siguiente establece admisión cualitativa sin puesto numérico.

La tabla completa de Go no tiene rivales, por lo que se comparan nuestros Accepted: el algoritmo ejecutable no cambió y el nuevo #11331030 mide 0.015 s / 324 KB, frente a 0.031 s / 292 KB del #11315184. La referencia C++ actual es #11331149, 0.015 s / 112 KB. El auditor privado guarda una aprobación cualitativa vinculada a las fuentes, sin asignar puesto numérico.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1430_number_theory.cpp](1430_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(sqrt N) | AC | 0.031 s | 128 KB | 11286201 |
| [1430_number_theory.go](1430_number_theory.go) | Go 1.14 x64 | number_theory | O(sqrt N) | AC | 0.031 s | 1068 KB | 11286202 |
| [1430_number_theory.java](1430_number_theory.java) | Java 1.8 | number_theory | O(sqrt N) | AC | 0.109 s | 1684 KB | 11286204 |
| [1430_number_theory.py](1430_number_theory.py) | Python 3.12 x64 | number_theory | O(sqrt N) | AC | 0.109 s | 468 KB | 11286203 |
| [1430_number_theory.rs](1430_number_theory.rs) | Rust 1.75 x64 | number_theory | O(sqrt N) | AC | 0.062 s | 220 KB | 11286205 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1430_number_theory_optimized.cpp](1430_number_theory_optimized.cpp) | G++ 13.2 x64 | number_theory | O(sqrt N + log min(A,B)) | AC | 0.015 s | 112 KB | 11331149 |
| [1430_number_theory_optimized.go](1430_number_theory_optimized.go) \* | Go 1.14 x64 | number_theory | O(sqrt N + log min(A,B)) | AC | 0.015 s | 324 KB | 11331030 |
| [1430_number_theory_optimized.rs](1430_number_theory_optimized.rs) | Rust 1.75 x64 | number_theory | O(sqrt N + log min(A,B)) | AC | 0.031 s | 56 KB | 11331127 |
| [1430_number_theory_optimized.java](1430_number_theory_optimized.java) | Java 1.8 | number_theory | O(sqrt N) | AC | 0.109 s | 492 KB | 11324975 |

\* Accepted; Go optimizado no tiene ranking rival elegible. Su revisión de candidato/referencia necesita revalidar hashes, sin demostrar un fallo medido de rendimiento.

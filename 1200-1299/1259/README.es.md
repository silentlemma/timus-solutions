# 1259. Cómo convertirse en estrella

[Timus 1259](https://acm.timus.ru/problem.aspx?space=1&num=1259) · dificultad 398 · math

Problema original de Pavel Egorov, de la Competición Abierta por Equipos de Programación para Escolares de la Región de Sverdlovsk, 11 de octubre de 2003.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Se fija un ángulo α con 0 < α < π. Una poligonal empieza con el
segmento de (0, 0) a (1, 0); cada segmento siguiente es el anterior
girado α en sentido antihorario alrededor de su extremo libre. La
construcción para en cuanto la poligonal se cierra, y el resultado es
una estrella con tantos vértices como segmentos. ¿Cuántas estrellas
distintas tienen exactamente N vértices (3 ≤ N ≤ 100 000)?

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

N.

## Salida

El número de estrellas con N vértices.

## Evaluación

Las pruebas del repositorio comparan exactamente los tokens de salida; los espacios entre tokens no son significativos.

## Ejemplos

### Ejemplo 1

Entrada:

```
11
```

Salida:

```
5
```

### Ejemplo 2

Entrada:

```
25
```

Salida:

```
10
```

## Solución

Girar un segmento α alrededor de su extremo lejano da un segmento que
apunta como el anterior girado β = α + π. Así que los segmentos son
vectores unitarios con ángulos 0, β, 2β, …, y la poligonal se cierra
tras k segmentos justo cuando su suma es cero:

```text
1 + e^{iβ} + … + e^{i(k−1)β} = 0  ⇔  e^{ikβ} = 1 y e^{iβ} ≠ 1
```

Cerrarse por primera vez tras N segmentos significa β = 2πm / N con
mcd(m, N) = 1. Como π < β < 2π, m recorre N/2 < m < N. Los números
coprimos con N van en parejas m y N − m, una a cada lado de N/2 (para
N ≥ 3 ninguno es igual a N/2), así que la respuesta es φ(N) / 2, con la
función φ de Euler calculada por división de prueba. `O(√N)`.

Detalles a tener en cuenta:

- solo valen giros entre π y 2π, así que la respuesta es la mitad de
  φ(N), no φ(N) entera (una estrella y su imagen especular son
  poligonales distintas, pero solo una gira en sentido antihorario un
  α < π);
- la estrella debe cerrarse por primera vez en N: los ángulos con
  mcd(m, N) > 1 se cierran antes y dan estrellas con menos vértices.

La fórmula se comparó para cada N de 3 a 299 con sumar los pasos
unitarios para cada ángulo candidato y ver cuándo la suma vuelve a cero
por primera vez.

Factorizar solo guarda n, rest, phi y divisor: O(1) palabras auxiliares, sin lista de factores ni criba. Con N≤100000 operandos y cuadrados caben en tipos nativos; O(√N) cuenta aritmética acotada por palabra. Rust base retiene además I bytes de entrada, O(I) total; Python su línea al convertir. Go rápido tiene arrays fijos entrada/salida de16 bytes; Rust entrada64, salida32, dígitos20; Java FastInput búfer1024. Son búferes acotados, no O(N); leer bytes consumidos añade trabajo lineal.

## Soluciones optimizadas

Ambas versiones calculan la mitad de la función de Euler eliminando factores primos del resto y actualizando la función una vez por factor distinto. Go elimina primero el dos y prueba divisores impares. Rust elimina el dos y el tres y prueba solo residuos uno o cinco módulo seis. Se detienen cuando el cuadrado del divisor supera al resto. Ambas versiones leen y escriben el único entero mediante pequeños búferes fijos de bytes, sin `Scanner` ni formateo de cadenas. Go accede directamente a los descriptores estándar, reintenta llamadas interrumpidas y completa las escrituras parciales. Rust lee y escribe mediante la biblioteca de ejecución de C.

El envío aceptado en Rust 1.75 x64 tarda 0.046 s frente a 0.015 s de la base y usa 48 KB frente a 224 KB.

Caché ligada a fuente y [criterios comunes](../../RATING_CRITERIA.md): C++ base pasa tiempo ordinario; bases Python/Rust tiempo escaso del compilador exacto. Go base1076 KB pasa ambas métricas ordinarias; rápido268 KB solo tiempo. Java sencillo0.125 s / 1580 KB falla y queda docente; rápido0.078 s / 424 KB pasa tiempo. Rust rápido0.046 s / 48 KB falla referencia escasa de tiempo pese a menor memoria; conserva su asterisco. Bajo1024 KB no se compara memoria. Filas docentes sin asterisco de optimización y sin fuentes rápidas idénticas.

`1259_math_optimized.java`. Java conserva el algoritmo y las estructuras descritas para la versión sencilla. Un búfer fijo de bytes y FastInput sustituyen Scanner y su maquinaria de expresiones regulares y configuración regional. Los enteros se analizan directamente; las cadenas siguen decodificándose como UTF-8 cuando se solicitan y los decimales mantienen conversión numérica explícita. La anticipación guarda un token solo cuando hace falta. El algoritmo de salida no cambia. Se elimina el coste del análisis general; la tabla describe el trabajo algorítmico, con lectura lineal en bytes y un búfer acotado.

Frente a `1259_math.java`: tiempo 0.125 s → 0.078 s; memoria 1580 KB → 424 KB.

## Notas por lenguaje

Estas notas describen las implementaciones sencillas.

- Todos los lenguajes calculan la función de Euler por división de
  prueba.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1259_math.cpp](1259_math.cpp) | G++ 13.2 x64 | math | O(√N) | AC | 0.015 s | 128 KB | 11284111 |
| [1259_math.go](1259_math.go) | Go 1.14 x64 | math | O(√N) | AC | 0.031 s | 1076 KB | 11284112 |
| [1259_math.java](1259_math.java) | Java 1.8 | math | O(√N) | AC | 0.125 s | 1580 KB | 11284116 |
| [1259_math.py](1259_math.py) | Python 3.12 x64 | math | O(√N) | AC | 0.062 s | 424 KB | 11284113 |
| [1259_math.rs](1259_math.rs) | Rust 1.75 x64 | math | O(√N) | AC | 0.015 s | 224 KB | 11284119 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1259_math_optimized.go](1259_math_optimized.go) | Go 1.14 x64 | math | O(√N) | AC | 0.015 s | 268 KB | 11311211 |
| [1259_math_optimized.rs](1259_math_optimized.rs) \* | Rust 1.75 x64 | math | O(√N) | AC | 0.046 s | 48 KB | 11311236 |
| [1259_math_optimized.java](1259_math_optimized.java) | Java 1.8 | math | O(√N) | AC | 0.078 s | 424 KB | 11324812 |

\* Accepted; aún no se alcanza la meta de clasificación. Esta versión admite más optimización.

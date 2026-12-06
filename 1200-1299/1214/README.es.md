# 1214. Deshacer un procedimiento extraño

[Timus 1214](https://acm.timus.ru/problem.aspx?space=1&num=1214) · dificultad 103 · math

Problema original de Anatoly Uglov, del USU Open Collegiate Programming Contest, octubre de 2002, Junior Session.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un procedimiento recibe dos enteros `x` e `y`. Si ambos son positivos,
ejecuta `x + y` veces un cuerpo de bucle que hace `y ← x² + y`, luego
`x ← x² + y`, luego `y ← ⌊√(x − y)⌋`, y después resta `y` de `x` `2y`
veces; al final imprime `x` e `y`. A partir de lo impreso, ambos de
`−32000` a `32000`, hay que recuperar la entrada. Ninguna variable se
desborda nunca.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

Una línea con los dos enteros impresos `x` e `y`.

## Salida

Los valores de entrada `x` e `y`.

## Evaluación

Las pruebas del repositorio comparan exactamente los tokens de salida; los espacios entre tokens no son significativos.

## Ejemplos

### Ejemplo 1

Entrada:

```
4 7
```

Salida:

```
7 4
```

## Solución

Se sigue una vuelta del bucle desde `(x, y)`. Primero `y` pasa a valer
`x² + y`, luego `x` pasa a valer `2x² + y`. Su diferencia es `x²`, así que
la nueva `y` es `x`. Restarla `2x` veces quita `2x²` de `2x² + y` y deja
`y`. Así que cada vuelta solo intercambia los dos números, y la suma
`x + y`, que fija el número de vueltas, no cambia. Tras `x + y` vueltas
los números quedan intercambiados exactamente cuando la suma es impar.

Por tanto, el procedimiento intercambia su entrada cuando ambos números
son positivos y su suma es impar, y no cambia nada en otro caso. Esa
transformación es su propia inversa: se aplica la misma regla al par
impreso. `O(1)`.

Detalles a tener en cuenta:

- con un número cero o negativo el bucle no se ejecuta, así que ese par
  se imprime sin cambios;
- la paridad la decide la suma, no los números por separado.

Ejecutar el procedimiento en cada par de `−3` a `15` y deshacer el
resultado devolvió cada vez el par original.

Las revisiones de los fuentes descritas arriba ya obtuvieron sus propios Accepted. Las tablas de soluciones indican los envíos finales que corresponden a cada fuente y sus mediciones conjuntas de tiempo y memoria; las observaciones anteriores describen revisiones previas. Se conservan todas las implementaciones sencillas con valor didáctico.

## Soluciones optimizadas

versión optimizada en Java. Conserva involución: intercambia solo si ambos son positivos y de paridad distinta. Rango ±32000 permite magnitudes int. Lee con 64 bytes; serializa y luego x hacia atrás en 32 bytes, con signos, espacio y salto. Elimina formateador long general y arreglo de cifras. Escribe y vacía todo antes de System.exit(0). Aritmética/estado constantes para estos límites; base intacta.

Python conserva la involución: intercambia solo si ambos valores son positivos y la suma es impar. Analiza bytes, comprueba la paridad, vacía stdout y llama a os._exit(0). El trabajo aritmético es constante para dos enteros acotados. Se conservan la base CPython admisible y la alternativa PyPy; distintos intérpretes no aíslan el efecto de implementación.

Go lee toda la entrada en un búfer de bytes y convierte los dos enteros con signo mediante strconv.Atoi. Conserva la misma involución y construye la respuesta con strconv.AppendInt en un búfer reutilizable. Los auxiliares genéricos de conversión de flotantes no se usan en esta tarea.

versión optimizada en Rust. Conserva la misma involución: intercambia los valores solo si ambos son positivos y su suma es impar. Cero o valores negativos evitan el intercambio. Los valores impresos tienen valor absoluto hasta 32000, por lo que la suma cabe en i64. Tiempo y estado aritmético O(1). Lee solo dos enteros con signo, sin línea decodificada ni vector de valores. La transformación matemática no cambia. La versión Rust lee y escribe mediante el entorno de C, sin conservar un String de entrada decodificada ni construir un String de salida con formato. Se conserva la fuente sencilla con Accepted.

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

versión optimizada en Go. Se conservan el algoritmo y sus casos límite. Se sustituye fmt por conversión de números y palabras y un búfer de salida reutilizable. La entrada completa se guarda en bytes: se intercambia ese espacio por un menor coste de la E/S general.

Se aplican los [criterios compartidos](../../RATING_CRITERIA.md). Las tablas seleccionan mediciones completas vinculadas al código. Basta una implementación admisible por lenguaje; se conservan bases didácticas y alternativas distintas. Reducir memoria no demuestra por sí solo mayor velocidad.

## Notas por lenguaje

La transformación matemática es idéntica en todos los lenguajes; difieren los lectores y la construcción de la salida. Se conservan las versiones sencillas y las mediciones del código exacto en las tablas.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1214_math.cpp](1214_math.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 128 KB | 11283656 |
| [1214_math.go](1214_math.go) | Go 1.14 x64 | math | O(1) | AC | 0.015 s | 1068 KB | 11283657 |
| [1214_math.java](1214_math.java) | Java 1.8 | math | O(1) | AC | 0.125 s | 1584 KB | 11283659 |
| [1214_math.py](1214_math.py) | Python 3.12 x64 | math | O(1) | AC | 0.078 s | 444 KB | 11283658 |
| [1214_math.rs](1214_math.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.046 s | 212 KB | 11283660 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1214_math_optimized.java](1214_math_optimized.java) | Java 1.8 | math | O(1) bounded arithmetic and storage | AC | 0.093 s | 476 KB | 11335996 |
| [1214_math_optimized.py](1214_math_optimized.py) \* | PyPy 3.10 x64 | math | O(1) | AC | 0.125 s | 204 KB | 11324914 |
| [1214_math_optimized.rs](1214_math_optimized.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.046 s | 60 KB | 11324868 |
| [1214_math_optimized.go](1214_math_optimized.go) | Go 1.14 x64 | math | O(1) | AC | 0.046 s | 936 KB | 11330996 |

\* Accepted; aún no se alcanza el objetivo de [RATING_CRITERIA.md](../../RATING_CRITERIA.md). Esta versión puede optimizarse más.

# 1327. Contar los días impares

[Timus 1327](https://acm.timus.ru/problem.aspx?space=1&num=1327) · dificultad 47 · math

Problema original de Den Raskovalov, del Décimo Campeonato por Equipos de Programación para Escolares de la Región de Sverdlovsk, 16 de octubre de 2004.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un ordenador pierde un fusible cada día laborable impar: el día 1,
luego el día 3, el día 5 y así sucesivamente. Hay que contar los
fusibles perdidos del día A al día B, ambos incluidos,
1 ≤ A ≤ B ≤ 10 000.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

Enteros A en la primera línea y B en la segunda, 1 ≤ A ≤ B ≤ 10000.

## Salida

El número de fusibles.

## Evaluación

Las pruebas del repositorio comparan exactamente los tokens de salida; los espacios entre tokens no son significativos.

## Ejemplos

### Ejemplo 1

Entrada:

```
3
9
```

Salida:

```
4
```

### Ejemplo 2

Entrada:

```
20
30
```

Salida:

```
5
```

## Solución

Los días 1 a x contienen ⌊(x + 1) / 2⌋ días impares. Los días impares
de A a B son los que hay hasta B menos los que hay hasta A − 1, lo que
da ⌊(B + 1) / 2⌋ − ⌊A / 2⌋. `O(1)`.

Detalles a tener en cuenta:

- un intervalo de un solo día da 1 si el día es impar y 0 si es par
  (pruebas 03 y 04);
- los dos extremos cuentan cuando son impares (pruebas 01 y 07).

## Soluciones optimizadas

La solución optimizada en Java analiza los dos números byte a byte desde `System.in` en lugar de `Scanner`. La fórmula de conteos prefijos no cambia.

La alternativa Python conserva la fórmula de prefijos de días impares, (B+1)//2-A//2. Convierte dos tokens de bytes de la entrada completa, vacía stdout y llama a `os._exit(0)`. La aritmética de extremos acotados es O(1); leer y dividir I bytes requiere O(I) tiempo y espacio. Omitir la finalización del intérprete no cambia el algoritmo ni garantiza ventajas portables. Se conserva la base legible.

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

versión optimizada en Go. Se usa conversión directa por tipos con un búfer recargable de 256 bytes y salida compacta con escrituras completas. Los negativos se acumulan con signo, incluido el mínimo entero, sin reflexión de entrada ni despacho genérico de salida. Se especializan la conversión de tokens y la salida numérica para los tipos usados, eliminando ramas generales innecesarias y conservando algoritmo y comentarios.

## Notas por lenguaje

La instantánea guardada del 18 de noviembre de 2026 es evidencia
histórica, no una tabla en vivo. Se aplican los
[criterios comunes](../../RATING_CRITERIA.md): top diez o top 15%
en todas las métricas necesarias. Con menos de 1024 KB sólo cuenta
el tiempo; de lo contrario cuentan tiempo y memoria. No hay una
exigencia separada de primer puesto ni admisión por mejora del 30%.
Se excluyen rivales más rápidos que 0.015 s, sin elevar su tiempo
a ese suelo; resultados iguales comparten puesto.

Con 1–10 rivales en la versión exacta se elige la referencia
min(3, número de rivales), sustituyendo la prueba de puestos. El
margen temporal es el mayor entre 15% y un tick mostrado; el de
memoria, cuando sea obligatorio, es 15%. Go tiene dos rivales y
Rust uno, con límite efectivo de 0.031 s. Go sencillo, 1060 KB,
también cumple su límite de 1108.60 KB; Go optimizado y Rust sólo
comparan tiempo.

La alternativa Python separada usa PyPy y conserva Accepted, pero no alcanza el objetivo temporal y mantiene el asterisco. La base CPython ya proporciona cobertura válida; Java optimizado también cumple. Estas observaciones entre intérpretes distintos no prueban una ventaja portable de omitir la finalización del intérprete.

Go optimizado usa el tamaño con nombre integerScratchBytes=24 para ambos búferes decimales temporales. Compartir la constante documenta su cota común de almacenamiento; ese nombre no es un requisito del linter estructural.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1327_math.cpp](1327_math.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 128 KB | 11284981 |
| [1327_math.go](1327_math.go) | Go 1.14 x64 | math | O(1) | AC | 0.031 s | 1060 KB | 11284982 |
| [1327_math.java](1327_math.java) | Java 1.8 | math | O(1) | AC | 0.109 s | 1624 KB | 11284984 |
| [1327_math.py](1327_math.py) | Python 3.12 x64 | math | O(1) | AC | 0.062 s | 404 KB | 11284983 |
| [1327_math.rs](1327_math.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.015 s | 236 KB | 11284985 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1327_math_optimized.java](1327_math_optimized.java) | Java 1.8 | math | O(1) | AC | 0.078 s | 304 KB | 11303741 |
| [1327_math_optimized.py](1327_math_optimized.py) \* | PyPy 3.10 x64 | math | O(1) | AC | 0.125 s | 208 KB | 11324836 |
| [1327_parsing_optimized.go](1327_parsing_optimized.go) | Go 1.14 x64 | parsing | O(1) | AC | 0.031 s | 784 KB | 11330988 |

\* Accepted; aún no se alcanza el objetivo de [RATING_CRITERIA.md](../../RATING_CRITERIA.md). Esta versión puede optimizarse más.

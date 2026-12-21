# 2095. Contar los días que conserva una criba repetida

[Timus 2095](https://acm.timus.ru/problem.aspx?space=1&num=2095) · dificultad 277 · math

Problema original de Dmitry Ivankov, del Concurso Individual Abierto de la UrFU 2014.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Los días se numeran 1, 2, 3, … Cada segundo día es de informe; de los
que quedan, cada tercero es de informe; de los que quedan, cada cuarto,
y así para siempre. Los días que nunca se quitan son tranquilos. Contar
los días tranquilos de [l; r]. Los límites son 1 segundo y 64 MB.

## Entrada

La primera línea contiene dos enteros l y r, 1 ≤ l ≤ r ≤ 10⁹. Sea T la longitud de esa línea en bytes.

## Salida

El número de días tranquilos de l a r.

## Evaluación

El modo exact ignora los espacios en blanco finales. Se imprime el conteo decimal sin signo inicial ni texto adicional.

## Ejemplos

### Ejemplo 1

Entrada:

```
20 80
```

Salida:

```
5
```

## Solución

Sea f(n) el número de días tranquilos entre los n primeros. Las
eliminaciones siempre toman posiciones de la lista de días restantes,
así que entre los c primeros días restantes el paso k quita exactamente
⌊c / k⌋, y los días restantes entre los n primeros siguen siendo un
prefijo de la lista. Por tanto f(n) se obtiene con c ← c − ⌊c / k⌋ para
k = 2, 3, … mientras c ≥ k; cuando c < k ningún paso posterior toca el
prefijo. El número c decrece más o menos como n / k, así que el bucle
acaba tras unos 2√(n/π) pasos, unos 3.6·10⁴ para 10⁹. La respuesta es
f(r) − f(l − 1).

En el ejemplo propio 20..80 los días tranquilos son 27,39,49,63,79: respuesta 5. Son números ORIGINALES; cada eliminación usa posiciones de la lista restante, no divisibilidad del número original.

## Soluciones optimizadas

Sea c = qk + r. Tras j pasos con cociente q quedan c−jq elementos y el divisor es k+j. El cociente se mantiene mientras 2qj ≤ r, así que avanzamos ⌊r/(2q)⌋+1 pasos. Terminamos si q=0. Para k≈R^(1/3) quedan O(R^(2/3)) elementos porque en cada paso c′≤c(k−1)/k+1. Entonces q=O(R^(1/3)) y disminuye tras cada bloque completo.

Estas diferencias se observan al comparar los registros de las tablas con las versiones básicas. Un solo intervalo del reloj no demuestra una aceleración reproducible.

- **Go** — menos tiempo, menos memoria.
- **Java** — menos tiempo, menos memoria.
- **Python** — menos tiempo, misma memoria.

## Notas por lenguaje

El bucle básico requiere O(√R) pasos. Go y Python procesan cada prefijo por separado. Java avanza ambos con el salto válido más corto, reduciendo al menos un cociente. Las versiones rápidas usan O(R^(1/3)) pasos aritméticos y O(1) variables numéricas. Leer I bytes añade O(I) tiempo y hasta O(I) espacio al almacenar la entrada.

La versión rápida de Go sustituye fmt por búferes de bytes de tamaño fijo y lectura y escritura directas mediante syscall. Java analiza bytes en lugar de usar Scanner y reutiliza el búfer de entrada para la respuesta decimal. Vacía la salida antes de llamar a Runtime.halt(0), que omite los manejadores de cierre normales de la JVM. Las mediciones incluyen estos cambios junto con la agrupación por cociente.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2095_math.cpp](2095_math.cpp) | G++ 13.2 x64 | math | O(I+sqrt R) time; O(1) space | AC | 0.015 s | 108 KB | 11309238 |
| [2095_math.go](2095_math.go) | Go 1.14 x64 | math | O(I+sqrt R) time; O(1) space | AC | 0.031 s | 1076 KB | 11294664 |
| [2095_math.java](2095_math.java) | Java 1.8 | math | O(I+sqrt R) time; O(I) space | AC | 0.125 s | 1556 KB | 11309239 |
| [2095_math.py](2095_math.py) | Python 3.12 x64 | math | O(I+sqrt R) time; O(T) space | AC | 0.078 s | 368 KB | 11294665 |
| [2095_math.rs](2095_math.rs) | Rust 1.75 x64 | math | O(I+sqrt R) time; O(I) space | AC | 0.015 s | 204 KB | 11309240 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2095_math_optimized.go](2095_math_optimized.go) | Go 1.14 x64 | math | O(I+R^(1/3)) time; O(1) space | AC | 0.015 s | 280 KB | 11309760 |
| [2095_math_optimized.java](2095_math_optimized.java) | Java 1.8 | math | O(I+R^(1/3)) time; O(1) space | AC | 0.093 s | 468 KB | 11334002 |
| [2095_math_optimized.py](2095_math_optimized.py) | Python 3.12 x64 | math | O(I+R^(1/3)) time; O(T) space | AC | 0.062 s | 368 KB | 11309302 |

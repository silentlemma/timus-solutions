# 1823. La incógnita en la ecuación de estado de un gas

[Timus 1823](https://acm.timus.ru/problem.aspx?space=1&num=1823) · dificultad 348 · math

Problema original atribuido a Benoît Paul Émile Clapeyron y Dmitri Mendeléiev, del XII Concurso Individual Abierto de la Universidad Estatal de los Urales, 19 de marzo de 2011.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

La ley de los gases ideales pV = nRT relaciona la presión p, la
cantidad de sustancia n, el volumen V y la temperatura T, con
R = 8.314. Se dan tres de los cuatro valores; hallar el cuarto. El
volumen y la temperatura deben ser positivos. Imprimir "error" si los
datos se contradicen y "undefined" si el valor no queda determinado de
forma única.

Tiempo límite: 0.5 segundos. Memoria límite: 64 MB.

## Entrada

Tres líneas "X = value" para tres magnitudes distintas X entre p, n, V
y T, cada valor un entero no negativo de hasta 1000. Los V y T dados
son positivos.

Unidades: p en Pa, n en mol, V en m³ y T en K; la constante especificada es R = 8.314 J/(mol·K).

## Salida

"X = value" con error absoluto o relativo de como mucho 10⁻⁶, o
"error", o "undefined".

## Evaluación

Las pruebas del repositorio comparan tokens numéricos con |resultado-referencia| <= 1e-6·max(1,|referencia|), rechazan valores no finitos y comparan exactamente los tokens no numéricos.

## Ejemplos

### Ejemplo 1

Entrada:

```
T = 3
V = 4
n = 2
```

Salida:

```
p = 12.471000
```

## Solución

Se despeja el valor que falta de pV = nRT; los valores dados son
enteros, así que toda comprobación de cero es exacta.

- p = nRT/V y n = pV/(RT): V y T están dados y son positivos, así que
  el resultado siempre está definido, quizá 0.
- V = nRT/p: si p = 0 la ecuación queda 0 = nRT, que vale para todo V
  cuando n = 0 ("undefined") y para ninguno cuando n > 0 ("error"). Si
  p > 0 y n = 0, V saldría 0, lo que no se permite ("error").
- T = pV/(nR) funciona igual, con n en lugar de p.

Se usa R = 8314/1000 para conservar cada resultado como una fracción
exacta de enteros a/b. Se redondea a seis decimales con aritmética entera,
redondeando los empates hacia arriba, y se imprimen la parte entera y
los seis dígitos decimales separados por un punto literal. Java usa
`Locale.ROOT` para los dígitos. El error absoluto de redondeo no supera
0.0000005 y todos los valores intermedios caben en enteros con signo de
64 bits bajo los límites de entrada.

Para I bytes, leer cuesta O(I); la aritmética acotada cuesta O(1). La versión Python y ambas versiones Rust conservan O(I) de entrada. C++, Go y Java leen incrementalmente con estado O(1): sus mapas contienen a lo sumo tres magnitudes y los búferes tienen tamaño fijo. Las tres líneas canónicas tienen longitud acotada. El numerador escalado máximo es 8.314·10¹⁵; sumar medio denominador aún cabe en 64 bits con signo.

En el ejemplo propio, p = 2·8.314·3/4 = 12.471; se imprime 12.471000.

Trampas:

- una presión nula o una cantidad de gas nula están permitidas y son
  una respuesta válida cuando la incógnita es p o n;
- un volumen o una temperatura calculados iguales a cero son un error,
  no una respuesta;
- las líneas pueden venir en cualquier orden;
- el test 15 comprueba el formato ordinario de presión cero sin forzar configuración regional. Java didáctico ya usa `Locale.ROOT` y el formato entero `%d.%06d` con punto literal; Java compacto emite dígitos. La afirmación anterior de que este test revelaba un fallo de la configuración predeterminada carecía de respaldo.

## Soluciones optimizadas

Go y Rust reemplazan los mapas didácticos por cuatro posiciones p,V,n,T. La presencia se guarda aparte del valor: cero no significa ausente. En 1000pV = 8314nT, XOR 1 del índice elige el otro factor del mismo lado, XOR 2 el lado opuesto. Numerador y denominador nulos dan undefined; denominador nulo o V/T forzado a cero dan error. Lo demás se redondea a seis decimales con enteros y mitad hacia arriba. Go usa 64 bytes de entrada, 40 de salida y 20 para dígitos en lugar de fmt/mapa; una respuesta válida ocupa como máximo 19 bytes. Rust elimina HashMap, pero conserva todo el String de entrada. Pares elegidos: Go 0.015 s/1116 KB → 0.015 s/776 KB; Rust 0.031 s/424 KB → 0.031 s/208 KB. Los tiempos mostrados empatan; baja la memoria.

Estas diferencias se observan al comparar los registros de las tablas con las versiones básicas. Un solo intervalo del reloj no demuestra una aceleración reproducible.

- **Go** — mismo tiempo, menos memoria.
- **Rust** — mismo tiempo, menos memoria.
- **Java** — menos tiempo, menos memoria.

## Notas por lenguaje

Java usa cuatro variables long y marca la cantidad desconocida con −1. Escribe las cifras en un búfer acotado y redondea con enteros como las otras versiones rápidas.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1823_math.cpp](1823_math.cpp) | G++ 13.2 x64 | math | O(I) input; O(1) arithmetic; O(1) state | AC | 0.015 s | 384 KB | 11325589 |
| [1823_math.go](1823_math.go) | Go 1.14 x64 | math | O(I) input; O(1) arithmetic; O(1) state | AC | 0.015 s | 1116 KB | 11298046 |
| [1823_math.java](1823_math.java) | Java 1.8 | math | O(I) input; O(1) arithmetic; O(1) state | AC | 0.093 s | 1736 KB | 11298047 |
| [1823_math.py](1823_math.py) | Python 3.12 x64 | math | O(I) input; O(1) arithmetic; O(I) space | AC | 0.078 s | 572 KB | 11298048 |
| [1823_math.rs](1823_math.rs) | Rust 1.75 x64 | math | O(I) input; O(1) arithmetic; O(I) space | AC | 0.031 s | 424 KB | 11325613 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1823_math_optimized.go](1823_math_optimized.go) | Go 1.14 x64 | math | O(I) input; O(1) arithmetic; O(1) state | AC | 0.015 s | 776 KB | 11311181 |
| [1823_math_optimized.rs](1823_math_optimized.rs) | Rust 1.75 x64 | math | O(I) input; O(1) arithmetic; O(I) space | AC | 0.031 s | 208 KB | 11310736 |
| [1823_math_optimized.java](1823_math_optimized.java) | Java 1.8 | math | O(I) input; O(1) arithmetic; O(1) state | AC | 0.078 s | 504 KB | 11325039 |

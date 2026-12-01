# 1823. Gas ideal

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

Para I bytes, leer cuesta O(I); la aritmética acotada cuesta O(1). Ambas versiones Python y ambas Rust conservan O(I) de entrada. C++, Go y Java leen incrementalmente con estado O(1): sus mapas contienen a lo sumo tres magnitudes y los búferes tienen tamaño fijo. Las tres líneas canónicas tienen longitud acotada. El numerador escalado máximo es 8.314·10¹⁵; sumar medio denominador aún cabe en 64 bits con signo.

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

Java cambia Scanner/HashMap por cuatro long con indicador −1, búferes de entrada/salida de 1024 bytes y emisión directa de dígitos. Conserva ecuación, ramas de cero y redondeo. Par seleccionado: 0.093 s/1736 KB → 0.078 s/504 KB. Un solo tick mostrado no prueba una aceleración reproducible.

Python conserva diccionario, aritmética y ramas didácticas. Lee bytes crudos, decodifica ASCII y, después de retornar main, vacía stdout antes de os._exit(0). Ambas versiones retienen O(I) de entrada. La didáctica usa CPython 3.12, 0.078 s/572 KB; la alternativa PyPy 3.10, 0.125 s/284 KB. Cambian fuente e intérprete, así que no es una comparación controlada del mismo runtime. Bajo 1024 KB solo cuenta el tiempo: menor memoria no admite por sí sola la alternativa más lenta y su asterisco permanece.

C++ y CPython didácticos ya cubren sus familias sin copias. Java didáctico se conserva por claridad, pero falla en memoria; Java compacto cubre la familia. La alternativa histórica PyPy se conserva con su objetivo temporal explícitamente incumplido.

## Notas por lenguaje

Rigen los [criterios comunes](../../RATING_CRITERIA.md): diez primeros O 15% superior, solo tiempo por debajo de 1024 KB. Con 1–10 envíos ajenos del compilador exacto, se toma la referencia primera/segunda/tercera prescrita y el mayor límite entre 15% de margen y un tick mostrado. La memoria, si cuenta, solo tiene margen del 15%. Se excluyen tiempos ajenos inferiores a 0.015 s antes de elegir la muestra; los propios menores se elevan a 0.015 s. Exigir primer puesto a todas las familias y admitir por mejora separada del 30% son reglas obsoletas.

En la comparación guardada, C++ tiene 27 rivales actuales elegibles y tiempo 1/28; sus 384 KB implican solo tiempo. Java tiene 17 rivales: el didáctico tiene tiempo 1/18 pero memoria 13/18 con 1736 KB y falla; el compacto tiene tiempo 1/18 y 504 KB, y pasa. Las versiones sencillas conservadas no se marcan como objetivos de optimización.

CPython tiene cuatro rivales exactos. La tercera referencia prescrita 10973524 mide 0.093 s/516 KB; el límite es max(0.10695, 0.109) = 0.109 s. CPython didáctico, 0.078 s/572 KB, pasa solo por tiempo. PyPy tiene doce rivales exactos, por lo que se usa el ranking ordinario de la muestra actual de la familia Python: tiempo 11/17 falla tanto los diez primeros como el 15% (límite 3), pese a memoria 1/17. CPython didáctico cubre la familia.

Go y Rust no tienen rivales actuales y recurren a versiones antiguas de su propia familia, con un rival elegible cada uno. Puestos ordinarios: Go tiempo/memoria 1/2, Rust tiempo 2/2. Son muestras de respaldo, no casos de referencia del compilador exacto. Ambas versiones Go pasan, incluida la memoria didáctica de 1116 KB. Ambas Rust usan menos de 1024 KB y pasan por tiempo. No se cambiaron bytes de soluciones ni métricas Accepted.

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
| [1823_math_optimized.py](1823_math_optimized.py) \* | PyPy 3.10 x64 | math | O(I) input; O(1) arithmetic; O(I) space | AC | 0.125 s | 284 KB | 11325491 |

\* Alternativa PyPy aceptada con objetivo temporal incumplido; CPython didáctico, que sí cumple, cubre la familia.

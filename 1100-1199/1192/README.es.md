# 1192. Cuánto avanza una pelota que rebota en un sueño

[Timus 1192](https://acm.timus.ru/problem.aspx?space=1&num=1192) · dificultad 110 · math

Problema original de Igor Goldberg, del Quinto Campeonato por Equipos de Programación para Escolares, 2 de marzo de 2002.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Desde un suelo plano infinito se lanza una pelota con un ángulo de `a`
grados sobre la horizontal y velocidad `V` m/s, con gravedad `10` m/s² y
sin aire. Rebota con el mismo ángulo, perdiendo energía cinética por un
factor `K > 1` en cada rebote, y pi se toma como `3.1415926535`. Hay que
hallar hasta qué distancia del punto de lanzamiento puede llegar la
pelota, con dos decimales.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

Tres números separados por espacios: los enteros `V`
(`0 ≤ V ≤ 500000`) y `a` (`0 ≤ a ≤ 90`), y un real `K > 1`.

## Salida

La distancia en metros, redondeada a dos decimales.

## Evaluación

Las pruebas comparan tokens exactamente, ignorando separadores en blanco, sin tolerancia numérica. Se exige el decimal correctamente redondeado a dos cifras. Las respuestas guardadas, incluida la prueba 03 corregida, se certifican con cotas racionales independientes de Taylor. `python tests/gen.py oracle` lee un lanzamiento de stdin y reproduce ese cálculo; se conservan los modos generadores.

## Ejemplos

### Ejemplo 1

Entrada:

```
5 15 2.50
```

Salida:

```
2.08
```

## Solución

Un vuelo recorre `V² sin(a*pi/90)/10`. Cada rebote conserva el ángulo y divide energía y velocidad al cuadrado por K. La serie geométrica de razón 1/K suma

`L = V² sin(a*pi/90) * K / (10*(K-1))`.

La fórmula es sencilla, pero binary64 no garantiza centésimas en todo el dominio: K no tiene límite de precisión y puede acercarse arbitrariamente a uno. Se analiza exactamente el token decimal/científico, se conserva `pi=3.1415926535` y se usan enteros no negativos arbitrarios. Velocidad o ángulo cero da `0.00`. No tratar 90 grados como cero: con el pi dado su seno es pequeño y positivo.

Se inicia escala S=10^32 y se acota S*sin(theta), theta=a*31415926535/900000000000, con enteros. Magnitudes de Taylor cumplen `t[j+1]=t[j]*theta²/((2j+2)(2j+3))` con signos alternos; cada división redondea hacia fuera. Tras el segundo término decrecen; cuando la siguiente cota superior es como máximo una unidad escalada, una unidad adicional cubre la cola alternante. Sumas positivas y negativas se acotan por separado.

Se acota `S*K/(K-1)` mediante suelo/techo de división racional exacta, restando uno antes de redondear. Para exponente positivo enorme, K>=100S coloca el factor escalado entre S y S+1 sin expandir una potencia gigantesca. El análisis del exponente satura sólo fuera del rango necesario para demostrar esa cota, conservando formas ordinarias/cercanas a uno.

Multiplicar cotas no negativas encierra la distancia en centésimas. Si ambos extremos redondean exactamente con mitades hacia arriba al mismo entero, es el resultado. Si no, se duplica precisión decimal y recalcula. Cada respuesta se certifica por inclusión, no mediante epsilon ni precisión fija adivinada.

Las cotas convergen. Para entrada no nula, el resultado es múltiplo racional no nulo de sin(racional no nulo), por tanto trascendente y nunca una mitad racional exacta de centésima. Esta consecuencia estándar de Hermite–Lindemann explica terminación sin límite arbitrario de precisión; ceros se tratan aparte.

Sean k caracteres de entrada, h dígitos de salida, P precisión decimal final, R intentos, T máximo de términos y n=k+h+P+1. Cota conservadora con aritmética escolar: `O(k+h+R*(T+log(n+1))*n²)` tiempo. Estado explícito O(n), más espacio de trabajo W(n) de la biblioteca; el código propio C++/Rust/Go optimizado también usa O(n) de trabajo. Tablas abrevian estas cotas. No es programa binary64 de tiempo/espacio constante.

Regresiones incluyen `500000 45 1.0001` -> `250025000000000.00`, `1 45 1.00000000000000001` -> `10000000000000000.10`, ceros, exponentes enormes y pérdida en el decimal 400. Dos K a lados de un umbral difieren en su decimal 80. Con el pi fijado, `1 45 5` queda estrictamente bajo la aparente mitad 0.125 y redondea a `0.12`.

## Soluciones optimizadas

Las ocho fuentes comparten matemáticas certificadas, sin una ruta rápida binary64 que las evite. Se conservan versiones sencillas: flujos C++, fmt con math/big de Go, Scanner Java y entrada textual estándar Rust. Java optimizado construye tokens desde System.in y Rust optimizado usa getchar/puts del C runtime. Preservan los dígitos de K y el mismo redondeo exacto.

Python usa enteros arbitrarios, Go sencillo math/big y Java BigInteger. C++, Rust y Go optimizado incluyen naturales de base 10^9, multiplicación escolar y división larga exacta. Un divisor de una palabra tiene ruta directa; la división larga busca cada palabra del cociente por bisección y el invariante del resto garantiza que sea menor que la base. Productos y acarreos son menores de 10^18 y caben en 64 bits sin signo. Estas implementaciones no requieren una biblioteca aritmética externa.

Go optimizado lee toda la entrada con ioutil.ReadAll y bytes.Fields y escribe un búfer de bytes mediante os.Stdout, sin E/S propia basada en syscall. Conserva las cotas adaptativas del seno y del factor K. Entrada, salida y estado aritmético ocupan O(n), ya incluido en la cota anterior. Accepted #11331459 mide 0.031 s y 984 KB, frente al Go sencillo #11330998 de 0.031 s y 1212 KB: los envíos seleccionados empatan en tiempo y el nuevo usa 228 KB menos (18,8%). Se conserva la implementación sencilla con fmt/math/big.

## Notas por lenguaje

Python desactiva el límite de conversión decimal cuando existe para imprimir respuestas largas. Tokens K admiten signo del exponente, ceros iniciales y E mayúscula; análisis entero conserva K-1 y pi dado sigue racional, sin sustituirlo por constante de biblioteca.

Hay 30 casos. Los ocho programas tienen Accepted propio ligado a sus fuentes actuales. Go optimizado también pasó los 30 casos del repositorio y 175 comprobaciones diferenciales con Go 1.14.15 para Windows x64; la referencia racional independiente y las pruebas aritméticas añaden evidencia. Según los [criterios comunes](../../RATING_CRITERIA.md), 984 KB es menor que 1024 KB, por lo que Go optimizado se evalúa solo por tiempo. Cumple la comparación con la referencia guardada del mismo compilador. Las versiones didácticas separadas deben ser correctas; cada lenguaje requerido tiene una implementación que cumple el criterio.

## Soluciones

Las medidas siguientes corresponden a los fuentes actuales exactos tras la reparación de precisión. Cada par de tiempo y memoria y cada identificador pertenecen a un mismo Accepted; las medidas históricas de binary64 no sirven de evidencia para estas implementaciones enteras.

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1192_math.cpp](1192_math.cpp) | G++ 13.2 x64 | math | O(R(T+log n)n²); O(n)+W(n) | AC | 0.015 s | 408 KB | 11331134 |
| [1192_math.go](1192_math.go) | Go 1.14 x64 | math | O(R(T+log n)n²); O(n)+W(n) | AC | 0.031 s | 1212 KB | 11330998 |
| [1192_math.java](1192_math.java) | Java 1.8 | math | O(R(T+log n)n²); O(n)+W(n) | AC | 0.109 s | 1744 KB | 11331038 |
| [1192_math.py](1192_math.py) | Python 3.12 x64 | math | O(R(T+log n)n²); O(n)+W(n) | AC | 0.078 s | 708 KB | 11331060 |
| [1192_math.rs](1192_math.rs) | Rust 1.75 x64 | math | O(R(T+log n)n²); O(n)+W(n) | AC | 0.062 s | 248 KB | 11331097 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1192_math_optimized.go](1192_math_optimized.go) | Go 1.14 x64 | math | O(R(T+log n)n²); O(n) | AC | 0.031 s | 984 KB | 11331459 |
| [1192_math_optimized.java](1192_math_optimized.java) | Java 1.8 | math | O(R(T+log n)n²); O(n)+W(n) | AC | 0.093 s | 844 KB | 11331040 |
| [1192_math_optimized.rs](1192_math_optimized.rs) | Rust 1.75 x64 | math | O(R(T+log n)n²); O(n)+W(n) | AC | 0.015 s | 128 KB | 11331098 |

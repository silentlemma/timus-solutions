# 1619. Hermano mayor

[Timus 1619](https://acm.timus.ru/problem.aspx?space=1&num=1619) · dificultad 717 · math

Problema original del SPbSU ITMO Contest en el campus de Petrozavodsk, invierno de 2008.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Durante un año el hermano mayor recibe K monedas de un euro y el menor
recibe M, una moneda cada vez, en un orden aleatorio uniforme. El mayor
se enfada si en algún momento el menor tiene más dinero. Para cada uno
de N casos (N ≤ 2004, 0 ≤ K, M ≤ 10⁴) imprime la probabilidad de que eso
no ocurra nunca, con un error de a lo sumo 10⁻⁶.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

La primera línea contiene el entero N, número de casos, con N≤2004. Cada una de las N líneas siguientes contiene dos enteros K,M con 0≤K,M≤10000, los totales de monedas de un euro del mayor y del menor.

## Salida

Las probabilidades, una por línea.

## Comprobación

El modo local `judging: float:1e-6` separa por blancos y exige exactamente N tokens. Los valores reales y esperados deben ser finitos. Comprueba |actual−expected|≤10⁻⁶·max(1,|expected|); las referencias válidas están en [0,1], así que aquí la tolerancia es absoluta de 10⁻⁶. Se aceptan notación decimal/científica equivalente y otros blancos; se rechazan tokens extra o ausentes, NaN, infinito y exceso de error. No exige exactamente ocho decimales ni comprueba aparte el rango de probabilidad. El formato pedido sigue siendo una probabilidad por línea.

## Ejemplos

### Ejemplo 1

Entrada:

```
4
3 1
2 4
0 0
1 1
```

Salida:

```
0.75
0
1
0.5
```

## Solución

Los órdenes son caminos en la red con K pasos de un tipo y M del otro,
C(K + M, M) en total. Si M > K el menor termina por delante y la
respuesta es 0. Si no, los caminos malos son los que en algún momento
tienen al menor una moneda por delante; reflejar el prefijo hasta
su primer momento malo lo convierte en un camino con K + 1 y M − 1
monedas, de forma biyectiva, así que hay C(K + M, M − 1) caminos malos.
La probabilidad es

1 − C(K + M, M − 1) / C(K + M, M) = 1 − M / (K + 1) = (K − M + 1) / (K + 1).

`O(1)` por caso.

Detalles a tener en cuenta:

- las cantidades iguales no importan: solo ir estrictamente por delante
  enfada al mayor, así que K = M = 1 da 1/2, no 0 (ejemplo);
- K = M = 0 da 1, y M > K da exactamente 0 (prueba 03).

La fórmula coincide con contar todos los órdenes para todo K, M ≤ 8.

## Soluciones optimizadas

Todos los archivos usan la misma fórmula de reflexión, sin simulación, factoriales ni coeficientes binomiales. Los didácticos formatean probabilidades no nulas con diez cifras decimales y coma flotante. Go/Java optimizados calculan floor((K−M+1)·10⁸/(K+1)) con enteros de 64 bits y emiten ocho cifras fraccionarias con ceros, tratando M>K como 0 y M=0 como 1 aparte. En la fracción propia 0<M≤K, el valor es menor que 1 y el error absoluto de truncar es estrictamente inferior a 10⁻⁸, dentro de 10⁻⁶. El producto no supera 10001·10⁸ y cabe en 64 bits con signo. Java sustituye StreamTokenizer/String.format(Locale.ROOT) por análisis ASCII con búfer y un array reutilizable de ocho cifras; Go cambia fmt por búferes syscall. Python optimizado difiere: omite la cabecera, analiza cada línea K M no vacía y escribe inmediatamente el flotante redondeado a ocho decimales, sin conservar todos los tokens y respuestas. Todos procesan los casos válidos declarados; Python depende de una pareja por línea.

El envío 11321910 en Go tardó 0.015 s y usó 328 KB. La versión sencilla tardó 0.015 s y usó 1184 KB.

El envío 11317935 en Java tardó 0.062 s y usó 500 KB. La versión sencilla tardó 0.156 s y usó 4196 KB.

El envío 11317944 en Python tardó 0.062 s y usó 372 KB. La versión sencilla tardó 0.062 s y usó 800 KB.

**Envíos de las versiones sencillas en Timus**

G++ 13.2 x64 №11321893 · Rust 1.75 x64 №11321911 · Go 1.14 x64 №11322083 · Java 1.8 №11322084 · Python 3.12 x64 №11322085.

## Notas de lenguaje

Cada caso usa O(1) aritmética; en total O(N) trabajo y salida acotados, más analizar I bytes. C++/Go didácticos usan búferes fijos y estado numérico O(1). Java didáctico acumula O(N) salida; Python conserva tokens completos y una lista de N respuestas, O(I+N) espacio; Rust guarda Strings de entrada y salida, también O(I+N). Java optimizado aún almacena O(N) salida en StringBuilder, ocho char de cifras y BufferedInputStream acotado. Python optimizado solo retiene su línea actual de longitud L y búferes fijos, O(L) entrada auxiliar, sin acumular N respuestas. Go optimizado reserva 4096 bytes de entrada y un array fijo de 2004×11=22044 bytes de salida aunque N sea pequeño. Una fracción ocupa 11 bytes con salto y los literales 0/1 dos, por lo que cabe el lote máximo declarado.

Según la caché, C++/Python/Rust didácticos y Java optimizado aportan cobertura numérica. El Accepted Rust conserva su medida de 0.001 s; la política compara nuestros tiempos inferiores a 0.015 s como 0.015 s. Go no tiene rivales válidos tras ampliar al lenguaje, así que el rango numérico es desconocido, no un fallo medido. Su optimizado Accepted exacto tiene aprobación cualitativa separada, ligada al fuente y contrastada con C++, sin inventar puesto. Su marca anterior se aclara abajo. Se aplica la [política común](../../RATING_CRITERIA.md), solo tiempo si la memoria es estrictamente menor que 1024 KB. Se conservan los ocho fuentes, comentarios sustanciales y pares compilador/Accepted/tiempo/memoria. Con M=0 no hay órdenes malos y la fórmula da 1 sin evaluar un coeficiente de índice inferior−1.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1619_math.cpp](1619_math.cpp) | G++ 13.2 x64 | math | O(N) | AC | 0.015 s | 124 KB | 11321893 |
| [1619_math.go](1619_math.go) | Go 1.14 x64 | math | O(N) | AC | 0.015 s | 1184 KB | 11322083 |
| [1619_math.java](1619_math.java) | Java 1.8 | math | O(N) | AC | 0.156 s | 4196 KB | 11322084 |
| [1619_math.py](1619_math.py) | Python 3.12 x64 | math | O(N) | AC | 0.062 s | 800 KB | 11322085 |
| [1619_math.rs](1619_math.rs) | Rust 1.75 x64 | math | O(N) | AC | 0.001 s | 252 KB | 11321911 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1619_math_optimized.go](1619_math_optimized.go) \* | Go 1.14 x64 | math | O(N) | AC | 0.015 s | 328 KB | 11321910 |
| [1619_math_optimized.java](1619_math_optimized.java) | Java 1.8 | math | O(N) | AC | 0.062 s | 500 KB | 11317935 |
| [1619_math_optimized.py](1619_math_optimized.py) | Python 3.12 x64 | math | O(N) | AC | 0.062 s | 372 KB | 11317944 |

\* Marca Go conservada: falta referencia numérica válida, de modo que la clasificación es desconocida, no un fallo de rendimiento probado. La aprobación cualitativa del fuente exacto no crea un puesto medido ni quita automáticamente la marca.

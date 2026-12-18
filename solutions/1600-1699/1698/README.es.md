# 1698. País Cuadrado 5

[Timus 1698](https://acm.timus.ru/problem.aspx?space=1&num=1698) · dificultad 640 · number_theory

Problema original de Alex Samsonov, del Ural SU Contest en el campus de invierno de Petrozavodsk, febrero de 2009.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Contar los enteros positivos de a lo sumo n cifras, sin ceros a la
izquierda, cuyo cuadrado termina en el propio número, como 76² = 5776.

Límite de tiempo: 2 segundos. Memoria: 64 MB.

## Entrada

n (1 ≤ n ≤ 2000).

## Salida

La cantidad.

## Evaluación

El manifiesto usa `judging: tokens`: compara exactamente el único token de respuesta, ignorando blancos separadores y saltos finales. Tokens ausentes/extra, ceros iniciales, signo más o punto decimal no coinciden con el decimal guardado; no usa tolerancia numérica. Ejemplo propio, anterior conservado 16. Pruebas aparte prolongan los cuatro residuos probando cada cifra siguiente y verifican x²≡x directamente, sin reutilizar acarreos por columnas ni inversión CRT.

## Ejemplos

### Ejemplo 1

Entrada:

```
7
```

Salida:

```
13
```

## Solución

Un número x de d cifras sirve cuando x² ≡ x (mod 10ᵈ), es decir, cuando
x(x − 1) es divisible por 2ᵈ y por 5ᵈ. Como x y x − 1 son coprimos,
cada potencia de primo divide a uno de ellos, lo que da cuatro restos
módulo 10ᵈ: 0, 1 y los dos mixtos. Los restos mixtos son las últimas d
cifras de dos números 10-ádicos infinitos, …890625 y …109376. Sus
cifras, salvo la última, suman 9 posición a posición, porque los dos
números suman 1 (mod 10ᵈ).

Así, para cada longitud d los candidatos son 1 (solo con d = 1) y los
dos finales de longitud d, que cuentan cuando su cifra inicial, la
d-ésima cifra del número infinito, no es 0. Escribiendo el que termina
en 5 como x = Σ xᵢ 10ⁱ, la cifra d de x² es la suma de xᵢ·xⱼ con
i + j = d más el acarreo de abajo. Una cifra nueva c entra en esa suma
como 2·5·c, múltiplo de 10, así que c debe ser (los demás productos +
acarreo) mod 10, y el siguiente acarreo sale enseguida. El que termina
en 6 tiene ahí la cifra 9 − c, que cuenta cuando c ≠ 9. `O(n²)`
productos de cifras, sin enteros grandes.

Espacio auxiliar: C++/Go/Rust didácticos guardan n cifras de menor a mayor en vector/slice creciente; Java int[n], Python n entradas de lista. Convolución con acarreo/total escalares, no matriz n×n: O(n) entradas y O(n²) aritmética. int C++/Java de cuatro bytes, Go int x64 actual y Rust i64 de ocho; capacidad sobrante/referencias/objetos Python añaden constantes. Entrada y respuesta pequeña no necesitan búfer de n cifras.

Rust simétrico reserva siempre 2000 u32 (8000 bytes de contenido), incluso n=1, más entrada/escalares; slices/iteradores toman prestado el arreglo. Elemento 0 no necesita 5: contribuciones extremas ya están en la cifra fija y fórmula del acarreo. Go por bloques reserva siempre 334 uint64 (2672 bytes), seis cifras por bloque y 32 bytes reutilizados para entrada/salida. Trabajo O(ceil(n/6)²) de bloques en vez de columnas decimales, capacidades justificadas por n≤2000.

CRT Java/Python mantienen un número constante de enteros de O(n) bits (5^n,2^n,inversa/producto), texto decimal/relleno y espacio de trabajo de bibliotecas, no matriz de productos. Su coste depende de esas rutinas; enteros grandes no son escalares de tamaño O(1). Python rellena ceros omitidos; Java añade las posiciones ausentes a la cuenta sin rellenar texto. Respuesta≤2 n+1≤4001, pequeña.

Trampas:

- el 1 cuenta (1² = 1), pero el 0 no es positivo;
- los finales con cero inicial, como 0625 para d = 4, no cuentan
  (test 04);
- los dos números infinitos están ligados: uno es 1 menos el otro, así
  que la misma cifra decide por ambos.

Pruebas independientes construyen residuos de cada longitud probando diez extensiones y elevando al cuadrado directamente, luego cuentan positivos de esa longitud. Verifican acarreos, exclusiones de cero inicial y CRT, sin limitarse a comparar dos implementaciones de la misma recurrencia.

## Soluciones optimizadas

La versión con el teorema chino del resto obtiene directamente el sufijo múltiplo de 5ⁿ y congruente con uno módulo 2ⁿ. Los dígitos superiores del otro sufijo son complementarios a nueve, así que basta un recorrido. El coste principal proviene de la inversión modular y la aritmética de enteros grandes. Python 3.12 x64, envío 11318471. Tiempo 0,312 → 0,078 s, memoria 440 → 480 KB.

La versión con el teorema chino del resto obtiene directamente el sufijo múltiplo de 5ⁿ y congruente con uno módulo 2ⁿ. Los dígitos superiores del otro sufijo son complementarios a nueve, así que basta un recorrido. El coste principal proviene de la inversión modular y la aritmética de enteros grandes. Java 1.8, envío 11318473. Tiempo 0,125 → 0,109 s, memoria 1600 → 1132 KB.

Comparación Java histórica: la base anterior 0.125 s /1600 KB corresponde a una ejecución previa, no a la medición didáctica actual. Accepted didáctico #11322443:0.093 s /1576 KB; CRT #11318473:0.109 s /1132 KB. Con esta pareja actual CRT ahorra memoria y tarda más según las mediciones; la flecha histórica no prueba aceleración actual.

**Envíos de las versiones sencillas en Timus**

G++ 13.2 x64 №11322463 · Go 1.14 x64 №11322477 · Java 1.8 №11322443 · Python 3.12 x64 №11322483 · Rust 1.75 x64 №11322488.

Rust agrupa los productos simétricos de cada columna y añade una sola vez su contribución duplicada. Cuenta los sufijos válidos en cuanto obtiene su primer dígito. Rust 1.75 x64, envío 11318475. Tiempo 0,046 → 0,015 s, memoria 228 → 220 KB.

La versión optimizada eleva la congruencia del cuadrado seis cifras decimales por paso. El primer bloque es 890625 y 218751 es el inverso de 1 − 2·890625 módulo 10⁶. Así, cada bloque nuevo se obtiene del acarreo y los productos conocidos. Go 1.14 x64, envío 11322496. Tiempo 0,015 → 0,015 s, memoria 1144 → 800 KB.

## Notas por lenguaje

Se usan [criterios comunes](../../RATING_CRITERIA.md). C++188 KB compara solo tiempo y cumple puesto ordinario 10/16. Java ambas métricas: didáctico tiempo 2/18/memoria 9/18, CRT tiempo 6/18/memoria 9/18, ambos top diez. Didáctico cubre Java sin copia idéntica; alternativa CRT distinta conservada.

CPython: nueve rivales exactos, tercero #11125605 (0.218 s /936 KB), límite temporal efectivo 0.25070 s. Ambos Python propios bajo 1024 KB: CRT 0.078 s cumple solo tiempo, didáctico 0.312 s falla y queda por claridad/corrección. Puesto familiar 8/20 no sustituye comparación pequeña. Go no tiene rival actual, pero uno antiguo Go 1.3 tras ampliar versiones del mismo lenguaje: puestos ordinarios didáctico tiempo 1/2/memoria 2/2 cumplen ambos; alternativa por bloques 800 KB cumple solo tiempo. Rust sin rivales elegibles aun ampliando versiones: numérico desconocido. Su optimizado exacto tiene aprobación cualitativa frente a C++ Accepted, revalidada privadamente para esta descripción. Conserva asterisco con explicación desconocida, sin inventar fallo medido. Fuentes y pares Accepted intactos.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1698_number_theory.cpp](1698_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(n²) | AC | 0.031 s | 188 KB | 11322463 |
| [1698_number_theory.go](1698_number_theory.go) | Go 1.14 x64 | number_theory | O(n²) | AC | 0.015 s | 1144 KB | 11322477 |
| [1698_number_theory.java](1698_number_theory.java) | Java 1.8 | number_theory | O(n²) | AC | 0.093 s | 1576 KB | 11322443 |
| [1698_number_theory.py](1698_number_theory.py) | Python 3.12 x64 | number_theory | O(n²) | AC | 0.312 s | 440 KB | 11322483 |
| [1698_number_theory.rs](1698_number_theory.rs) | Rust 1.75 x64 | number_theory | O(n²) | AC | 0.046 s | 228 KB | 11322488 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1698_number_theory_math.py](1698_number_theory_math.py) | Python 3.12 x64 | number_theory, math | O(n²) | AC | 0.078 s | 480 KB | 11318471 |
| [1698_number_theory_math.java](1698_number_theory_math.java) | Java 1.8 | number_theory, math | O(n²) | AC | 0.109 s | 1132 KB | 11318473 |
| [1698_number_theory_optimized.rs](1698_number_theory_optimized.rs) \* | Rust 1.75 x64 | number_theory | O(n²) | AC | 0.015 s | 220 KB | 11318475 |
| [1698_number_theory_optimized.go](1698_number_theory_optimized.go) | Go 1.14 x64 | number_theory | O(n²) | AC | 0.015 s | 800 KB | 11322496 |

\* Accepted. Rust no tiene rival elegible: clasificación numérica desconocida. Aprobación cualitativa privada ligada al código; conservar marca no afirma fallo medido.

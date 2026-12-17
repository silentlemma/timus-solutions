# 2070. Potencias de primos con un número primo de divisores

[Timus 2070](https://acm.timus.ru/problem.aspx?space=1&num=2070) · dificultad 235 · number_theory

Problema original de Alexey Danilyuk, del Concurso Regional de Programación por Equipos de los Urales 2015.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Una persona considera interesante un entero si es primo, y otra si su
número de divisores positivos es primo. Un entero es satisfactorio si
ambas coinciden, en un sentido o en el otro. Contar los enteros
satisfactorios de [L; R]. Los límites son 2 segundos y 64 MB.

## Entrada

La única línea contiene los enteros L y R, 2 ≤ L ≤ R ≤ 10¹².

## Salida

El número de enteros satisfactorios de [L; R].

## Evaluación

La comprobación local normaliza los saltos de línea y descarta el espacio en blanco final. Los espacios iniciales y los tokens adicionales cuentan.

## Ejemplos

### Ejemplo 1

Entrada:

```
8 18
```

Salida:

```
9
```

### Ejemplo 2

Entrada:

```
25 25
```

Salida:

```
0
```

### Ejemplo 3

Entrada:

```
60 150
```

Salida:

```
88
```

## Solución

Un primo tiene 2 divisores, y 2 es primo, así que ambas consideran
interesante todo primo. Un número compuesto es satisfactorio salvo que
su número de divisores sea primo. Para x = p₁^a₁ · … · pₛ^aₛ ese número
es (a₁ + 1) · … · (aₛ + 1), y un producto es primo solo si tiene un único
factor. Por tanto los números no satisfactorios son exactamente las
potencias p^k de un primo con k ≥ 2 y k + 1 primo, y la respuesta es
R − L + 1 menos su cantidad en [L; R].

Como p^k ≤ 10¹² con k ≥ 2, todo p así es a lo sumo 10⁶. Una criba hasta
10⁶ da los primos, y para cada primo p con p² ≤ R se recorren las
potencias p², p³, … hasta R, contando las que son al menos L y cuyo
exponente más uno es primo. Los primos mayores que 10⁴ solo tienen el
cuadrado, así que el recorrido es corto; el trabajo lo domina la criba,
O(N log log N) con N = 10⁶.

El recorrido anterior describe las bases C++, Go, Java y Rust. Python base cuenta juntos los cuadrados: longitud del corte de criba [isqrt(L-1)+1, isqrt(R)] menos la suma de marcas compuestas. Después enumera desde p^3 para bases primas hasta una cota de raíz cúbica con margen, conservando exponentes cuyo sucesor es primo. Los cubos tienen cuatro divisores y no se excluyen. Copias de cortes y criba completa usan O(N) bytes; es otra implementación de la misma prueba del complemento.

Aritmética de enteros acotados con coste unitario. La criba fija simple tiene N=10^6 y tiempo O(N log log N). C++ empaqueta marcas en O(N) bits; Go, Java, Rust y Python usan O(N) bytes, incluidos cortes temporales Python. Si I es longitud del texto, ambas versiones Rust guardan además O(I) texto, y la línea de entrada Python mide como máximo I; se incluye ese coste.

En el ejemplo propio 1 solo se excluyen 9=3^2 y 16=2^4 de 8..18, quedan 9. El ejemplo 2 contiene solo 25=5^2 y da 0. En el ejemplo 3 se excluyen 64=2^6,81=3^4 y 121=11^2;91 enteros menos 3 dan 88.

## Soluciones optimizadas

Se separan cuadrados de primos de las demás potencias pares válidas. Una DP de conteo de primos sobre los cocientes enteros distintos cuenta hasta la raíz cuadrada requerida. Solo las potencias mayores necesitan una criba explícita, con bases primas hasta la raíz cuarta. Se cuentan exponentes como en la prueba simple y se restan conteos de prefijos para el intervalo. Las raíces se corrigen con enteros para evitar errores de frontera flotantes.

M=floor(sqrt(R)), F=1000 es el límite FIJO de la criba de potencias mayores y P cuenta primos hasta F. Para n ≥ 2, prime_count(n) usa dos arreglos de floor(sqrt(n))+1 elementos cada uno, de longitud a lo sumo floor(sqrt(M))+1; las dos llamadas son secuenciales. Espacio DP O(sqrt(M)+F) celdas, o O(sqrt(M)+F+I) incluyendo texto Rust/línea Python. Tiempo completo conservador O(M^(3/4)+F log log F+P log R+I). Dividir primos por M^(1/4): los primeros O(M^(1/4)) tocan O(sqrt(M)) estados cada uno y el trabajo restante de estados grandes está acotado por sum M/p^2=O(M^(3/4)); descender en estados pequeños conserva la capa anterior. Dos conteos de primos cuentan cuadrados; potencias pares mayores empiezan en cuatro y avanzan multiplicando por p^2. Conteos y exponentes son pequeños; potencias y respuesta requieren enteros de 64 bits.

Al inicio g(v) = v − 1 cuenta de 2 a v. Antes de p quedan los primos menores que p y los números sin divisor primo menor. Así g(p) > g(p−1) detecta un primo. Para v ≥ p² en orden decreciente se resta g(⌊v/p⌋) − g(p−1) de g(v). Son los cofactores supervivientes de al menos p, por lo que desaparecen exactamente los compuestos cuyo menor factor primo es p. El orden permite leer los valores anteriores. Tras ⌊√n⌋ no quedan compuestos y g(n) = π(n). Si n < 2 se devuelve cero.

## Notas por lenguaje

La versión rápida de Java usa una criba de bytes para los impares hasta M. Cuenta cuadrados de primos y recorre las potencias pares superiores de bases hasta floor(√M). Corrige las raíces y comprueba los límites mediante división antes de multiplicar. Tiempo O(M log log M + √M log R) y O(M) bytes.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2070_number_theory.cpp](2070_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(N log log N+I) time; O(N) bits | AC | 0.015 s | 284 KB | 11309222 |
| [2070_number_theory.go](2070_number_theory.go) | Go 1.14 x64 | number_theory | O(N log log N+I) time; O(N) bytes | AC | 0.031 s | 2136 KB | 11294446 |
| [2070_number_theory.java](2070_number_theory.java) | Java 1.8 | number_theory | O(N log log N+I) time; O(N) bytes | AC | 0.140 s | 2584 KB | 11309223 |
| [2070_number_theory.py](2070_number_theory.py) | Python 3.12 x64 | number_theory | O(N log log N+I) time; O(N+I) space | AC | 0.109 s | 2772 KB | 11309224 |
| [2070_number_theory.rs](2070_number_theory.rs) | Rust 1.75 x64 | number_theory | O(N log log N+I) time; O(N+I) space | AC | 0.046 s | 1200 KB | 11309225 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2070_number_theory_dp_optimized.cpp](2070_number_theory_dp_optimized.cpp) | G++ 13.2 x64 | number_theory, dp | O(M^(3/4)+F log log F+P log R+I) time; O(sqrt(M)+F) space | AC | 0.015 s | 172 KB | 11308159 |
| [2070_number_theory_dp_optimized.go](2070_number_theory_dp_optimized.go) | Go 1.14 x64 | number_theory, dp | O(M^(3/4)+F log log F+P log R+I) time; O(sqrt(M)+F) space | AC | 0.031 s | 1116 KB | 11308162 |
| [2070_number_theory_dp_optimized.py](2070_number_theory_dp_optimized.py) | Python 3.12 x64 | number_theory, dp | O(M^(3/4)+F log log F+P log R+I) time; O(sqrt(M)+F+I) space | AC | 0.093 s | 940 KB | 11308156 |
| [2070_number_theory_dp_optimized.rs](2070_number_theory_dp_optimized.rs) | Rust 1.75 x64 | number_theory, dp | O(M^(3/4)+F log log F+P log R+I) time; O(sqrt(M)+F+I) space | AC | 0.046 s | 228 KB | 11308166 |
| [2070_number_theory_optimized.java](2070_number_theory_optimized.java) | Java 1.8 | number_theory | O(M log log M+sqrt(M) log R) time; O(M) bytes | AC | 0.109 s | 892 KB | 11327837 |

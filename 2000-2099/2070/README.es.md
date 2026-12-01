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

L y R, 2 ≤ L ≤ R ≤ 10¹².

## Salida

El número de enteros satisfactorios de [L; R].

## Evaluación

El comparador local exact aplica rstrip() a las salidas completas real y esperada y luego compara exactamente. Los espacios y saltos iniciales o internos siguen siendo significativos; no analiza enteros ni normaliza ceros iniciales.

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

`2070_number_theory_optimized.java`. Conserva prueba del complemento de potencias primas. Criba byte solo impares hasta M=floor(sqrt(R)) cuenta cuadrados; potencias pares mayores requieren bases hasta floor(sqrt(M)) y exponente más uno primo. Correcciones de raíz y guardas por división preservan límites y seguridad. Bytes ocupan más que bits, simplificando marcado y recorrido; E/S numérica directa. Cota conservadora O(M log log M+sqrt(M) log R), O(M) bytes. Conserva DP de conteo por cocientes como alternativa y todas las bases.

Java 1.8 exacto #11327837 mantiene 0.109 s /892 KB. Tiempo guardado 2/53 cumple los criterios comunes, sin comparar memoria bajo 1024 KB; su fila NO tiene asterisco. Java DP separado #11308164:0.125 s /492 KB, tiempo 15/53 supera los diez primeros y ceil(15% de 53)=8; ESA fila conserva su asterisco original. Java base #11309223:0.140 s /2584 KB, tiempo 16/53 y memoria 17/53, no cubre el objetivo actual. Mantener cada pareja y todas las bases; un tick mostrado no aísla aceleración.

- `2070_number_theory_optimized.java`: 0.109 s / 892 KB; base didáctica conservada `2070_number_theory.java` (Java 1.8): 0.14 s / 2584 KB.

Se separan cuadrados de primos de las demás potencias pares válidas. Una DP de conteo de primos sobre los cocientes enteros distintos cuenta hasta la raíz cuadrada requerida. Solo las potencias mayores necesitan una criba explícita, con bases primas hasta la raíz cuarta. Se cuentan exponentes como en la prueba simple y se restan conteos de prefijos para el intervalo. Las raíces se corrigen con enteros para evitar errores de frontera flotantes.

M=floor(sqrt(R)), F=1000 es el límite FIJO de la criba de potencias mayores y P cuenta primos hasta F. Cada prime_count guarda dos arreglos de floor(sqrt(M))+1 conteos; las dos llamadas son secuenciales. Espacio DP O(sqrt(M)+F) celdas, o O(sqrt(M)+F+I) incluyendo texto Rust/línea Python. Tiempo completo conservador O(M^(3/4)+F log log F+P log R+I). Dividir primos por M^(1/4): los primeros O(M^(1/4)) tocan O(sqrt(M)) estados cada uno y el trabajo restante de estados grandes está acotado por sum M/p^2=O(M^(3/4)); descender en estados pequeños conserva la capa anterior. Ningún arreglo DP tiene M entradas. Dos conteos de primos cuentan cuadrados; potencias pares mayores empiezan en cuatro y avanzan multiplicando por p^2. Conteos y exponentes son pequeños; potencias y respuesta requieren enteros de 64 bits.

- `2070_number_theory_dp.cpp`: 0.015 s / 172 KB; base `2070_number_theory.cpp`: 0.015 s / 284 KB; cambio respecto a la base: tiempo -0.0%, memoria -39.4%.
- `2070_number_theory_dp.go`: 0.031 s / 1116 KB; base `2070_number_theory.go`: 0.031 s / 2136 KB; cambio respecto a la base: tiempo -0.0%, memoria -47.8%.
- `2070_number_theory_dp.java`: 0.125 s / 492 KB; base `2070_number_theory.java`: 0.140 s / 2584 KB; cambio respecto a la base: tiempo -10.7%, memoria -81.0%.
- `2070_number_theory_dp.py`: 0.093 s / 940 KB; base `2070_number_theory.py`: 0.109 s / 2772 KB; cambio respecto a la base: tiempo -14.7%, memoria -66.1%.
- `2070_number_theory_dp.rs`: 0.046 s / 228 KB; base `2070_number_theory.rs`: 0.046 s / 1200 KB; cambio respecto a la base: tiempo -0.0%, memoria -81.0%.

## Notas por lenguaje

Se aplican los [criterios comunes](../../RATING_CRITERIA.md): diez primeros O 15% superior en todas las métricas requeridas y familias. Bajo 1024 KB solo tiempo; en otro caso ambas. Con 1–10 rivales del compilador exacto se sustituyen puestos por referencia min(3,count), margen 15% y al menos un tick mostrado para tiempo; se toma el mayor límite, no su suma. Se excluyen resultados AJENOS inferiores a 0.015 s antes de contar/elegir compiladores y comparar memoria; solo NUESTRO tiempo se limita inferiormente a 0.015 s. Compiladores actuales primero; sin rivales se registra recurso al mismo lenguaje histórico. Ni primer puesto separado ni mejora 30% son ya admisión.

Los puestos del 1–2 de noviembre de 2026 siguientes son HISTÓRICOS; las barras separan tiempo/memoria o recuentos de rivales, no puesto y denominador. Las antiguas coberturas Java y Rust vacío no prueban admisión actual.

- C++: base didáctica preferida `2070_number_theory.cpp`; versión que cubre `2070_number_theory.cpp`; puestos tiempo/memoria 1/1, registros de otros autores 76/76.

- Go: base didáctica preferida `2070_number_theory.go`; versión que cubre `2070_number_theory.go`; puestos tiempo/memoria 1/1, registros de otros autores 1/1.

- Java: base didáctica preferida `2070_number_theory.java`; versión que cubre `2070_number_theory.java`; puestos tiempo/memoria 1/1, registros de otros autores 3/3.

- Python/PyPy: base didáctica preferida `2070_number_theory.py`; versión que cubre `2070_number_theory.py`; puestos tiempo/memoria 1/1, registros de otros autores 13/13.

- Rust: base didáctica preferida `2070_number_theory.rs`; versión que cubre `2070_number_theory.rs`; puestos tiempo/memoria 1/1, registros de otros autores 0/0.

Cobertura actual: C++ base 284 KB y DP 172 KB cumplen tiempo 1/77. UN rival exacto Go 1.14 #10947887 (0.062 s /10876 KB) da límites 0.078 s /12507.40 KB; base 0.031 s /2136 KB y DP 0.031 s /1116 KB exigen y cumplen AMBAS métricas. Java queda cubierta por 892 KB #11327837; DP 492 KB sigue siendo el fallo temporal medido descrito arriba. Python base 2772 KB cumple AMBAS 1/20 y 2/20; DP 940 KB cumple SOLO TIEMPO 1/20. Rust tiene CERO rivales exactos 1.75 y UN histórico 1.58: recurso explícito al mismo lenguaje histórico, puestos ordinarios 1/2. Base 0.046 s /1200 KB cumple AMBAS, DP 0.046 s /228 KB SOLO TIEMPO. No aplicar la sustitución escasa de compilador exacto a otra versión ni llamar primer puesto medido a la antigua cohorte vacía. Bases suficientes no se duplican.

## Soluciones

La tabla sencilla incluye las fuentes didácticas preferidas y las alternativas Accepted conservadas. Las notas identifican la base preferida de cada familia.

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
| [2070_number_theory_dp.cpp](2070_number_theory_dp.cpp) | G++ 13.2 x64 | number_theory, dp | O(M^(3/4)+F log log F+P log R+I) time; O(sqrt(M)+F) space | AC | 0.015 s | 172 KB | 11308159 |
| [2070_number_theory_dp.go](2070_number_theory_dp.go) | Go 1.14 x64 | number_theory, dp | O(M^(3/4)+F log log F+P log R+I) time; O(sqrt(M)+F) space | AC | 0.031 s | 1116 KB | 11308162 |
| [2070_number_theory_dp.java](2070_number_theory_dp.java) \* | Java 1.8 | number_theory, dp | O(M^(3/4)+F log log F+P log R+I) time; O(sqrt(M)+F) space | AC | 0.125 s | 492 KB | 11308164 |
| [2070_number_theory_dp.py](2070_number_theory_dp.py) | Python 3.12 x64 | number_theory, dp | O(M^(3/4)+F log log F+P log R+I) time; O(sqrt(M)+F+I) space | AC | 0.093 s | 940 KB | 11308156 |
| [2070_number_theory_dp.rs](2070_number_theory_dp.rs) | Rust 1.75 x64 | number_theory, dp | O(M^(3/4)+F log log F+P log R+I) time; O(sqrt(M)+F+I) space | AC | 0.046 s | 228 KB | 11308166 |
| [2070_number_theory_optimized.java](2070_number_theory_optimized.java) | Java 1.8 | number_theory | O(M log log M+sqrt(M) log R) time; O(M) bytes | AC | 0.109 s | 892 KB | 11327837 |

\* Accepted; esta DP Java por cocientes incumple la meta común: tiempo 15/53 supera los diez primeros y el corte top 15%=8. Sus 492 KB quedan exentos bajo 1024 KB. La criba Java separada de 892 KB cumple; esta alternativa conservada admite optimización.

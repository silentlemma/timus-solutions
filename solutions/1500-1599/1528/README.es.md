# 1528. Sucesión

[Timus 1528](https://acm.timus.ru/problem.aspx?space=1&num=1528) · dificultad 272 · math

Problema original de Dmitry Gozman, del Dmitry Gozman Contest 1 en el campus de invierno de Petrozavodsk, enero de 2007.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Con f(1) = g(1) = 1, f(n) = 1 + f(1)g(1) + … + f(n − 1)g(n − 1) y
g(n) = 1 + 2g(1) + … + 2g(n − 1) − g(n − 1)². Para hasta 5000 casos
(1 ≤ n ≤ 10000, 2 ≤ p ≤ 2·10⁹) hay que escribir f(n) mod p.

Límite de tiempo: 3 segundos. Límite de memoria: 64 MB.

## Entrada

Pares n y p, uno por línea, terminados en 0 0.

## Salida

f(n) mod p para cada caso.

## Evaluación

Las pruebas comparan toda la salida quitando solo blancos finales. Emita un residuo decimal por consulta en orden, sin respuesta al terminador0 0. Blancos iniciales, saltos internos y tokens adicionales son significativos.

## Ejemplos

### Ejemplo 1

Entrada:

```
3 5
6 11
8 16
0 0
```

Salida:

```
1
5
0
```

## Solución

Por inducción g(n)=n: al sustituir g(i)=i se obtiene1+(n−1)n−(n−1)²=n. Restando recurrencias f consecutivas resulta f(n)=n·f(n−1), luego f(n)=n!. Para n≥p la respuesta es cero porque p es un factor, sin exigir primalidad. Los docentes nativos restantes multiplican módulo p: O(n) operaciones acotadas por consulta, O(Σn) total. Los optimizados nativos emparejan factores para reducir restos. El intermedio máximo es menor que(2·10^9)·10000²=2·10^17, dentro de64bitsfirmados. Python reutiliza puntos dispersos de factoriales exactos entre consultas.

Multiplicar enteros Python grandes no cuesta O(1). Sean N el límite previo, Q las consultas y D(x) los miembros de tamaño fijo de x!: D(x)=O(x log x), D=D(N). Cada factor y módulo ocupa un número fijo de palabras bajo estas cotas. El docente siempre precalcula hasta N=10000 y guarda cada factorial B=100: cotas conservadoras O(N·D) operaciones y O((N/B+1)·D) miembros. Una consulta no resuelta por cero reduce un punto de D(n) miembros módulo un valor acotado y hace menos de B productos modulares: O(D(n)+B).

El optimizado usa B=256 y N=max n consultado con n<p. El producto del bloque tiene O(B) miembros. Las cotas escolares dan O(B²) por construirlo y O(B·D) por multiplicarlo al punto: O(N·(D+B)) para N/B bloques. Multiplicación rápida puede mejorar esto; O(N) llamadas de producto no afirman tiempo O(N). Cada consulta cuesta como máximo O(D(n)+B²), incluyendo crear la cola al faltar en caché; solo hay64entradas con clave n comprobada. Almacenamiento aritmético vivo O((N/B+1)·D + D + 64B) miembros. Ambos Python retienen además O(Q) respuestas/consultas compactas y O(I) entrada/tokens; la salida ocupa O(Q) caracteres al estar p acotado. El estado numérico nativo es O(1), pero ambos Java construyen O(Q) salida; Rust sencillo guarda casos/salida, Rust optimizado retiene O(I) entrada aunque emite en flujo. C++ y Go nativos tienen búferes acotados.

Detalles a tener en cuenta:

- las fórmulas parecen pesadas, pero g(n) = n y f(n) = n! (todas las
  pruebas);
- n ≥ p da 0 directamente (prueba 02, gen3);
- p llega a 2·10⁹, así que los productos necesitan 64 bits (prueba 03,
  gen1);
- un primo p justo por encima de n es una buena prueba: el teorema de
  Wilson da (p − 1)! ≡ −1 (prueba 05).

## Soluciones optimizadas

Tras reducir a factorial módulo el módulo pedido, las versiones nativas multiplican factores vecinos antes del resto. Las cotas garantizan un producto válido en 64 bits con signo, sin suponer primalidad ni inversos. Python calcula puntos de control exactos y productos cortos por bloques con multiplicación compilada de enteros grandes, reutilizando colas solo para argumentos iguales. Se calculan a partir de las cotas de entrada y no son constantes de respuestas. Ambas variantes conservan la prueba de la recurrencia factorial simple.

- `1528_math_optimized.cpp`: 0.203 s / 112 KB; base `1528_math.cpp`: 0.328 s / 132 KB; cambio respecto a la base: tiempo -38.1%, memoria -15.2%.
- `1528_math_optimized.go`: 0.218 s / 916 KB; base `1528_math.go`: 0.343 s / 1224 KB; cambio respecto a la base: tiempo -36.4%, memoria -25.2%.
- `1528_math_optimized.java`: 0.375 s / 840 KB; base `1528_math.java`: 0.609 s / 904 KB; cambio respecto a la base: tiempo -38.4%, memoria -7.1%.
- `1528_math_optimized.py`: 0.359 s / 1388 KB; base `1528_math.py`: 0.359 s / 17900 KB; cambio respecto a la base: tiempo -0.0%, memoria -92.2%.
- `1528_math_optimized.rs`: 0.156 s / 444 KB; base `1528_math.rs`: 0.250 s / 520 KB; cambio respecto a la base: tiempo -37.6%, memoria -14.6%.

## Notas por lenguaje

Rigen los [criterios comunes](../../RATING_CRITERIA.md): diez primeros o 15% superior para las cinco familias; con menos de 1024 KB solo tiempo. Si hay 1–10 rivales elegibles en el compilador exacto, se sustituyen puestos por la primera/segunda/tercera referencia robusta y 15% de tolerancia, con al menos un tick mostrado en tiempo. Se excluyen rivales menores de 0.015 s antes de seleccionar la muestra; el tiempo propio menor de 0.015 s se eleva a 0.015 s. Los empates comparten puesto. Ni mejorar 30% ni un objetivo independiente de primer puesto admiten una versión ahora.

Comparación histórica del1–2noviembre2026bajo el perfil anterior: nombres y puestos siguientes son históricos, no admisión actual. La cobertura actual guardada está verificada para las cinco familias, incluida la referencia de un rival Go y recurso a Rust antiguo:

- C++: base didáctica preferida `1528_math.cpp`; versión que cubre `1528_math_optimized.cpp`; puestos tiempo/memoria 3/1, registros de otros autores 58/58.

- Go: base didáctica preferida `1528_math.go`; versión que cubre `1528_math.go`; puestos tiempo/memoria 1/1, registros de otros autores 0/0.

- Java: base didáctica preferida `1528_math.java`; versión que cubre `1528_math_optimized.java`; puestos tiempo/memoria 1/1, registros de otros autores 4/4.

- Python/PyPy: base didáctica preferida `1528_math.py`; versión que cubre `1528_math_optimized.py`; puestos tiempo/memoria 3/1, registros de otros autores 5/5.

- Rust: base didáctica preferida `1528_math.rs`; versión que cubre `1528_math.rs`; puestos tiempo/memoria 1/1, registros de otros autores 0/0.

## Soluciones

La tabla sencilla incluye las fuentes didácticas preferidas y las alternativas Accepted conservadas. Las notas identifican la base preferida de cada familia.

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1528_math.cpp](1528_math.cpp) | G++ 13.2 x64 | math | O(n) per case | AC | 0.328 s | 132 KB | 11287420 |
| [1528_math.go](1528_math.go) | Go 1.14 x64 | math | O(n) per case | AC | 0.343 s | 1224 KB | 11287421 |
| [1528_math.java](1528_math.java) | Java 1.8 | math | O(n) per case | AC | 0.609 s | 904 KB | 11287423 |
| [1528_math.py](1528_math.py) | Python 3.12 x64 | math | pre O(N*D); query O(D(n)+B), B=100 | AC | 0.359 s | 17900 KB | 11287422 |
| [1528_math.rs](1528_math.rs) | Rust 1.75 x64 | math | O(n) per case | AC | 0.250 s | 520 KB | 11287424 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1528_math_optimized.cpp](1528_math_optimized.cpp) | G++ 13.2 x64 | math | O(sum N) | AC | 0.203 s | 112 KB | 11309294 |
| [1528_math_optimized.go](1528_math_optimized.go) | Go 1.14 x64 | math | O(sum N) | AC | 0.218 s | 916 KB | 11309296 |
| [1528_math_optimized.java](1528_math_optimized.java) | Java 1.8 | math | O(sum N) | AC | 0.375 s | 840 KB | 11309295 |
| [1528_math_optimized.py](1528_math_optimized.py) | Python 3.12 x64 | math | pre O(N*(D+B)); query O(D(n)+B^2), B=256 | AC | 0.359 s | 1388 KB | 11309298 |
| [1528_math_optimized.rs](1528_math_optimized.rs) | Rust 1.75 x64 | math | O(sum N) | AC | 0.156 s | 444 KB | 11309297 |

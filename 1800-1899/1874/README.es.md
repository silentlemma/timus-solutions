# 1874. Portería de fútbol

[Timus 1874](https://acm.timus.ru/problem.aspx?space=1&num=1874) · dificultad 199 · geometry

Problema original de Fedor Fominykh, del Concurso Regional de Programación por Equipos de los Urales 2011.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Una portería se construye con un abedul vertical, el suelo y dos palos
de longitudes a y b: el abedul es un poste, y los palos forman el otro
poste y el larguero. La portería puede ser cualquier cuadrilátero. Hay
que hallar su mayor área. El abedul es más alto que a + b.

Límite de tiempo: 0,5 segundos. Límite de memoria: 64 MB.

## Entrada

Una línea con dos enteros a y b (1≤a,b≤10000), las longitudes. La altura del abedul es estrictamente mayor que a+b.

## Salida

La mayor área, con al menos seis cifras tras el punto decimal.

## Evaluación

El manifiesto usa float:1 e-6. El comparador real exige igual cantidad de tokens separados por blancos. Cada token numérico debe ser finito en ambos lados y cumplir |actual−esperado|≤10^-6·max(1,|esperado|). El factor usa el valor esperado: tolerancia absoluta/relativa, no un comprobador absoluto fijo de seis decimales ni una exigencia sobre la cantidad de cifras impresas. La tarea sí pide al menos seis decimales. Una verificación independiente de alta precisión exige aparte error absoluto inferior a 10^-6; el margen relativo más amplio para áreas grandes no prueba precisión de seis cifras.

## Ejemplos

### Ejemplo 1

Entrada:

```
3 4
```

Salida:

```
14.735281374
```

## Solución

El cuadrilátero tiene un ángulo recto donde el abedul toca el suelo. Su
diagonal c, del punto alto del abedul al extremo lejano en el suelo, lo
divide en dos. Una parte es un triángulo rectángulo de hipotenusa c,
cuya área es como mucho c²/4, alcanzada con catetos iguales. La otra es
el triángulo de los dos palos con ángulo t entre ellos. Entonces
c² = a² + b² − 2 ab·cos t, y el total es
(a² + b² − 2 ab·cos t)/4 + ab·sin t/2. Su derivada se anula cuando
sin t + cos t = 0, es decir t = 135°, y el área es
(a² + b² + 2√2·ab)/4. `O(1)`.

Nuestro ejemplo desigual a=3,b=4 da 25/4+6√2≈14.735281374. Los compactos de seis decimales pueden imprimir 14.735281, también con precisión suficiente.

El punto estacionario es máximo global: sin t−cos t≤√2 para 0≤t≤π, con igualdad a 135°. El triángulo rectángulo puede tener a la vez catetos c/√2; c≤a+b es menor que la altura disponible. Así se demuestra tanto la cota como su realización. La fórmula es simétrica en a,b.

Trampas:

- la portería no tiene por qué ser un rectángulo; lo único fijo es el
  ángulo recto al pie del abedul;
- el ángulo entre los palos es 135°, no 90°: un ángulo recto solo da
  (a + b)²/4;
- el enunciado garantiza que el abedul es lo bastante alto, así que su
  altura nunca limita la respuesta.

Las comprobaciones independientes acotan sqrt(2) mediante raíz cuadrada entera exacta, verifican el error absoluto y exploran el objetivo angular sin simplificar. Todos los casos actuales fijos y generados se verifican aparte de la tolerancia relativa del ejecutor.

## Soluciones optimizadas

Los compactos conservan la fórmula y todas las bases claras. Java lee enteros positivos por bloques de 32 bytes, reutiliza el array para seis decimales, calcula exactamente (a²+b²)·250000 en long y redondea una vez el término cruzado con CROSS_SCALE=707106.7811865475. a²+b²≤2·10^8 y ab≤10^8 caben en int; los términos escalados en long y el área entera es menor de 121 millones. Go/Python calculan en double, multiplican por 10^6, suman 0.5 y convierten a entero, emitiendo seis posiciones fraccionarias con ceros. No hay tabla. Un presupuesto conservador binary 64 con redondeo decimal queda por debajo de 0.6·10^-6 absoluto en todo el dominio: cuenta los errores aritméticos, no solo scaled<2^47. Se complementa con alta precisión independiente.

- `1874_geometry_optimized.go`: 0.031 s / 304 KB; base `1874_geometry.go`: 0.031 s / 1136 KB; cambio respecto a la base: tiempo -0.0%, memoria -73.2%.
- `1874_geometry_optimized.java`. La versión sencilla de Java obtuvo 0,140 s y 1832 KB en el envío #11290975. La versión optimizada anterior obtuvo 0,109 s y 544 KB en el envío #11308337. El nuevo envío #11328166 obtuvo 0,093 s y 344 KB.
- `1874_geometry_optimized.py`: 0.140 s / 316 KB; base `1874_geometry.py`: 0.078 s / 452 KB; cambio respecto a la base: tiempo +79.5%, memoria -30.1%.

`1874_geometry_optimized.rs`. Mantiene la misma fórmula cerrada del área en f 64 e imprime nueve decimales directamente con printf. La optimización cambia la representación de entrada y salida, conservando la fórmula geométrica y su tipo de precisión. La aritmética y el estado de conversión siguen siendo O(1); el análisis completo cuesta O(I). Rust usa el entorno de C para entrada y salida, evitando cadenas String completas decodificadas y el formato de Rust. La fuente sencilla aceptada se conserva sin cambios.

Frente a `1874_geometry.rs`: tiempo 0.031 s → 0.046 s; memoria 236 KB → 112 KB.

La fórmula y la salida numérica acotada requieren O(1) aritmética y almacenamiento. Con I bytes de entrada, analizar cuesta O(I), que figura en las tablas. Python básico guarda una línea, Rust básico la String y vector de números, PyPy compacto toda la entrada: O(I) de almacenamiento. Scanner básico Java tiene cota segura O(I) de búfer. Estado C++/Go y arrays compactos Go 256/128/32 bytes, Java 32 bytes, estado C-stdio Rust tienen espacio auxiliar O(1) para dos tokens acotados. Rust compacto scanf/printf escribe nueve decimales; su par menor en memoria pero más lento no demuestra aceleración.

## Notas por lenguaje

Rigen los [criterios comunes](../../RATING_CRITERIA.md): top 10 O top 15% para todas las familias, solo tiempo estrictamente bajo 1024 KB. Con 1–10 rivales exactos se elige referencia primera/segunda/tercera indicada,15% y al menos un tick mostrado. Se excluyen tiempos ajenos inferiores a 0.015 s antes de elegir cohortes y se declara fallback antiguo. El antiguo primer puesto para no-C++ y 30% de mejora era histórico, no actual. Se conservan todos los Accepted ID y pares de una ejecución.

C++ tiene 68 rivales actuales: tiempo 1/69 a 132 KB pasa solo tiempo. Go tiene uno exacto 10908153 a 0.031 s/992 KB; límites 0.046 s/1140.80 KB cuando corresponde memoria. Base 0.031 s/1136 KB pasa ambas; compacto 0.031 s/304 KB solo tiempo. Java tiene 60 actuales: base tiempo 34/61 memoria 39/61 a 1832 KB falla y queda didáctica; compacto tiempo 2/61 a 344 KB pasa. Memoria 1/61 es descriptiva, no requerida bajo 1024 KB.

CPython tiene ocho exactos, tercero 11230354 a 0.093 s/416 KB da límite 0.109 s; base 0.078 s/452 KB pasa tiempo. PyPy tiene 11 exactos, compacto tiempo 16/20 en cohorte familiar actual combinada falla top 10 y 15%; memoria 1/20 no lo exime. Se conserva el asterisco histórico; CPython básico ya cubre la familia.

Rust no tiene rivales actuales, pero TRES elegibles antiguos: Rust 1.25,1.45 x64 y 1.58 x64. Fallback ordinario entre versiones da tiempo 4/4 tanto base 0.031 s/236 KB como compacto 0.046 s/112 KB. Ambos pasan top 10 solo tiempo: puesto conocido con fallback, no aprobación cualitativa por falta de rivales ni excepción por mejora. El compacto es menor pero más lento. Son cohortes en caché, sin afirmar nueva consulta de un corte calendario del 18 noviembre.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1874_geometry.cpp](1874_geometry.cpp) | G++ 13.2 x64 | geometry | O(I) | AC | 0.015 s | 132 KB | 11309209 |
| [1874_geometry.go](1874_geometry.go) | Go 1.14 x64 | geometry | O(I) | AC | 0.031 s | 1136 KB | 11290968 |
| [1874_geometry.java](1874_geometry.java) | Java 1.8 | geometry | O(I) | AC | 0.140 s | 1832 KB | 11290975 |
| [1874_geometry.py](1874_geometry.py) | Python 3.12 x64 | geometry | O(I) | AC | 0.078 s | 452 KB | 11290970 |
| [1874_geometry.rs](1874_geometry.rs) | Rust 1.75 x64 | geometry | O(I) | AC | 0.031 s | 236 KB | 11309210 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1874_geometry_optimized.go](1874_geometry_optimized.go) | Go 1.14 x64 | geometry | O(I) | AC | 0.031 s | 304 KB | 11309758 |
| [1874_geometry_optimized.java](1874_geometry_optimized.java) | Java 1.8 | geometry | O(I) | AC | 0.093 s | 344 KB | 11328166 |
| [1874_geometry_optimized.py](1874_geometry_optimized.py) \* | PyPy 3.10 x64 | geometry | O(I) | AC | 0.140 s | 316 KB | 11309748 |
| [1874_geometry_optimized.rs](1874_geometry_optimized.rs) | Rust 1.75 x64 | geometry | O(I) | AC | 0.046 s | 112 KB | 11325114 |

\* PyPy compacto opcional es Accepted pero falla su objetivo numérico de tiempo; CPython básico ya cubre la familia. Java básico queda didáctico y Java compacto cumple.

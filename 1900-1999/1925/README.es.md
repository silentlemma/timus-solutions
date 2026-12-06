# 1925. El último valor para igualar una suma total

[Timus 1925](https://acm.timus.ru/problem.aspx?space=1&num=1925) · dificultad 70 · math

Problema original de Pavel Ageev, del concurso regional por equipos de programación de los Urales de 2012.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Se conocen n rondas anteriores. En la ronda i se mostró bᵢ, la entrada
prevista era bᵢ−2 y la real fue gᵢ. Ahora se muestra k. Solo se comprueba
el total de las n+1 rondas: la suma real debe igualar la prevista.
Encontrar un entero no negativo para la ronda actual, o declarar que no
existe. Las rondas pasadas no necesitan ser correctas individualmente.
Límites: 1 segundo, 64 MB.

## Entrada

La primera línea contiene n y k, con 1≤n,k≤100. Cada una de las n líneas siguientes contiene un par bᵢ,gᵢ; cada valor está entre 0 y 100.

## Salida

El entero no negativo necesario, incluido cero. La salida no está
limitada a 100. Si es imposible, escribir exactamente `Big Bang!`,
respetando espacio, mayúsculas y signo de exclamación.

## Evaluación

Comparación exacta de tokens: un entero o los tokens `Big` y `Bang!`.

## Ejemplos

```
4 1
0 9
100 0
100 1
4 1
```

```
184
```

```
2 8
0 9
2 4
```

```
Big Bang!
```

## Solución

Sea x la entrada de hoy. La comprobación compara las sumas de las n + 1
rondas: g₁ + … + gₙ + x = (b₁ − 2) + … + (bₙ − 2) + (k − 2). Por tanto
x = k − 2 + Σ(bᵢ − gᵢ − 2); si es negativo, ninguna entrada sirve y la
respuesta es `Big Bang!`. Aritmética O(n). Bases C++/Go/Java/Rust guardan O(n) historial. Python usa parejas perezosas, pero tokens completos de entrada ocupan O(L+n), L bytes; Rust también conserva String. Rápidas C++/Java/Rust usan O(1) estado sin historial, Python aún tokens. Tiempo general O(L+n).

Detalles a tener en cuenta:

- la suma parcial puede volverse negativa a mitad de camino y acabar
  siendo no negativa, así que se decide solo al final;
- cero es una respuesta válida;
- cada ronda, la de hoy incluida, resta 2.

## Soluciones optimizadas

versión optimizada en Python. Conserva current-2+sum(displayed-entered-2). Acumula en un bucle local sin auxiliar ni generador de parejas. Decide después de todas: un saldo negativo intermedio puede recuperarse y cero es válido. Imprime el valor final o exactamente Big Bang!. O(N) tiempo/tokens con enteros acotados, estado aritmético O(1). Conserva el auxiliar didáctico.

La alternativa Python sale normalmente del intérprete. Su bucle local sustituye la función auxiliar y el generador de pares, sin garantizar mejora portable. Cubre Python conforme a la política común y conserva la función didáctica separada.

versión optimizada en Rust. Conserva current-2+sum(displayed-entered-2). Procesa todas las parejas antes de decidir: un saldo negativo intermedio puede recuperarse. Emite el entero final, incluido cero, o exactamente Big Bang! solo si resulta negativo. Tiempo O(N), estado aritmético constante bajo los límites. Lee y suma cada pareja directamente, eliminando vector histórico y entrada decodificada. Estado auxiliar O(1). La versión Rust lee y escribe mediante el entorno de C, sin conservar un String de entrada decodificada ni construir un String de salida con formato. Se conserva la fuente sencilla con Accepted.

La alternativa C++ lee pares con scanf y acumula su contribución inmediatamente en vez de guardar historial. Solo conserva estado aritmético y de entrada/salida constante.

La alternativa Java analiza números a mano en bloques de 1 KB en lugar de Scanner y acumula cada par directamente sin guardar historial.

## Notas por lenguaje

La ecuación agregada fija un único x. n,k<=100 y b,g<=100 mantienen todo saldo entre-10201 y 9898, seguro en 32 bits. Respuesta puede exceder 100, cero válido. No rechazar un prefijo negativo: ejemplo propio empieza-1, llega-12 y recupera 184; segundo acaba-9 e imposible. Totales previsto/real separados o búsqueda directa de x no negativo verifican igualdad sin copiar saldo incremental.

Bases C++/Go/Java/Rust guardan n pares. Ambos Python convierten/agrupan perezosamente tokens YA MATERIALIZADOS por.read().split(), no entrada incremental. Rust base conserva String, Java Scanner tiene cota conservadora O(L). L bytes/B token numérico máximo: C++O(n), Go revisadoO(n+B), Java/Rust básicos y ambosPythonO(L+n). Rápidas C++/Java/RustO(1) buffers/estado, O(L+n) tiempo; Java 1024 bytes, Rust C-entry/getchar/putchar/dígitos 20, retorno de C main vacía flujosC, sin historial ni String de entrada/salida. Otras terminan normalmente. Auxiliares sencillos/comentarios intactos.

Go básico lee campos numéricos como cadenas y los convierte en decimal con strconv.Atoi. Así preserva entradas como 0009 sin inferencia octal de fmt.Fscan. Conserva el historial legible y la función de suma. La fuente actual exacta está Accepted y cumple, por lo que un archivo cubre ambos papeles.

[Política común](../../RATING_CRITERIA.md): top diez/top 15% TODAS;1..10 rivales exactos sustituyen puestos por referencia y paso. Ajenos ESTRICTAMENTE bajo 0.015 s EXCLUIDOS antes de elegir/contar; solo propio menor se fija en 0.015. Empates comparten rango; memoria propia estrictamente bajo 1024 KB solo tiempo. Sin primera posición aparte, admisión 30%mejora ni grupo vacío automático. El resumen de cumplimiento usa instantáneas de auditoría guardadas, no clasificaciones en vivo.

Las cinco familias tienen cobertura rápida con fuentes exactas verificadas. C++ y Rust cumplen tanto con bases como alternativas; Java y Python usan alternativas para rapidez y conservan bases legibles. Go cubre ambos papeles y cumple ambas métricas en su pequeño grupo exacto. Rust no tiene rivales del compilador actual y recurre explícitamente a versiones Rust antiguas según las reglas. Es admisión numérica, no aprobación cualitativa ni comparación de un grupo pequeño exacto.

Los casos guardados respetan límites enteros originales y cubren igualdad agregada, candidato no negativo único, cero, total negativo, extremos, historial reordenado y entrada decimal al cruzar el búfer. El runner por tokens comprueba respuestas guardadas. Para validación independiente pueden calcularse por separado totales previstos y reales, o buscar el candidato no negativo acotado. Los blancos entre Big y Bang! son flexibles; mayúsculas, puntuación y escritura numérica son exactas.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1925_math.cpp](1925_math.cpp) | G++ 13.2 x64 | math | O(L+n) time; O(n) space | AC | 0.015 s | 428 KB | 11291544 |
| [1925_math.go](1925_math.go) | Go 1.14 x64 | math | O(L+n) time; O(n+B) space | AC | 0.031 s | 1080 KB | 11333022 |
| [1925_math.java](1925_math.java) | Java 1.8 | math | O(L+n) time; O(L+n) space | AC | 0.140 s | 1796 KB | 11291560 |
| [1925_math.py](1925_math.py) | Python 3.12 x64 | math | O(L+n) time; O(L+n) space | AC | 0.093 s | 504 KB | 11291556 |
| [1925_math.rs](1925_math.rs) | Rust 1.75 x64 | math | O(L+n) time; O(L+n) space | AC | 0.031 s | 236 KB | 11291566 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1925_math_optimized.cpp](1925_math_optimized.cpp) | G++ 13.2 x64 | math | O(L+n) time; O(1) space | AC | 0.015 s | 124 KB | 11303650 |
| [1925_math_optimized.java](1925_math_optimized.java) | Java 1.8 | math | O(L+n) time; O(1) space | AC | 0.078 s | 364 KB | 11303789 |
| [1925_math_optimized.py](1925_math_optimized.py) | Python 3.12 x64 | math | O(L+n) time; O(L+n) space | AC | 0.078 s | 436 KB | 11302116 |
| [1925_math_optimized.rs](1925_math_optimized.rs) | Rust 1.75 x64 | math | O(L+n) time; O(1) space | AC | 0.062 s | 56 KB | 11324855 |

# 1925. El último valor para igualar una suma total

[Timus 1925](https://acm.timus.ru/problem.aspx?space=1&num=1925) · difficulty 70 · math

Problema original de Pavel Ageev, del concurso regional por equipos de programación de los Urales de 2012.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Verificación actual del código fuente.** Las tablas actuales vinculan los archivos revisados con envíos Accepted cuyo código está verificado. Las notas anteriores sobre envíos pendientes o filas históricas describen el estado previo al reenvío; sus afirmaciones de espera de Accepted quedan sustituidas por esta verificación. El tiempo y la memoria de cada fila actual proceden de su único envío indicado. Las versiones sencillas separadas se conservan por claridad y no son objetivos de optimización.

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

`1925_math_optimized.py`. Conserva current-2+sum(displayed-entered-2). Acumula en un bucle local sin auxiliar ni generador de parejas. Decide después de todas: un saldo negativo intermedio puede recuperarse y cero es válido. Imprime el valor final o exactamente Big Bang!. O(N) tiempo/tokens con enteros acotados, estado aritmético O(1). Conserva el auxiliar didáctico.

Python rápido intacto tiene Accepted verificado CPython 3.12 #11302116:0.078 s/436 KB; tiempo 2/59 en grupo actual completo guardado.436 KB estrictamente bajo 1024 KB implica SOLOtiempo y pasa; sin meta aparte ni asterisco real. Comparación base 0.093 s/504 KB conservada como pareja. Salida normal del intérprete; bucle local/auxiliar no prueba aceleración portable.

- `1925_math_optimized.py`: 0.078 s / 436 KB; base didáctica conservada `1925_math.py` (Python 3.12 x 64): 0.093 s / 504 KB. Ambas medidas de la base quedan explícitas aunque una aumente.

`1925_math_optimized.rs`. Conserva current-2+sum(displayed-entered-2). Procesa todas las parejas antes de decidir: un saldo negativo intermedio puede recuperarse. Emite el entero final, incluido cero, o exactamente Big Bang! solo si resulta negativo. Tiempo O(N), estado aritmético constante bajo los límites. Lee y suma cada pareja directamente, eliminando vector histórico y entrada decodificada. Estado auxiliar O(1). La versión Rust lee y escribe mediante el entorno de C, sin conservar un String de entrada decodificada ni construir un String de salida con formato. Se conserva la fuente sencilla con Accepted.

Frente a `1925_math.rs`: tiempo 0.031 s → 0.062 s; memoria 236 KB → 56 KB.

La solución optimizada en C++ lee los pares con `scanf` en lugar de
`iostream` y los suma al momento en lugar de guardar el historial:
124 KB en lugar de 428 KB.

La solución optimizada en Java lee la entrada en bloques de 1 KB y la
analiza a mano en lugar de usar `Scanner`, y suma las lecturas a medida
que las lee en lugar de guardarlas: 0.078 s en lugar de 0.140 s y 364 KB
en lugar de 1796 KB.

## Notas por lenguaje

La ecuación agregada fija un único x. n,k<=100 y b,g<=100 mantienen todo saldo entre-10201 y 9898, seguro en 32 bits. Respuesta puede exceder 100, cero válido. No rechazar un prefijo negativo: ejemplo propio empieza-1, llega-12 y recupera 184; segundo acaba-9 e imposible. Totales previsto/real separados o búsqueda directa de x no negativo verifican igualdad sin copiar saldo incremental.

Bases C++/Go/Java/Rust guardan n pares. Ambos Python convierten/agrupan perezosamente tokens YA MATERIALIZADOS por.read().split(), no entrada incremental. Rust base conserva String, Java Scanner tiene cota conservadora O(L). L bytes/B token numérico máximo: C++O(n), Go revisadoO(n+B), Java/Rust básicos y ambosPythonO(L+n). Rápidas C++/Java/RustO(1) buffers/estado, O(L+n) tiempo; Java 1024 bytes, Rust C-entry/getchar/putchar/dígitos 20, retorno de C main vacía flujosC, sin historial ni String de entrada/salida. Otras terminan normalmente. Auxiliares sencillos/comentarios intactos.

Go sencillo ahora escanea cadenas y strconv.Atoi decimal. fmt.Fscan entero infería octal: misma entrada legal 0009 daba Big Bang! en vez de 184. Solo cambia I/O numérica, conserva historial y auxiliar. #11291551 métricas Accepted HISTÓRICO, bytes nuevos requieren Accepted. Otros ocho fuentes/pares compilador/ID/tiempo/memoria/marcas intactos. Go sin alternativa rápida: rol combinado espera prueba de nuevos bytes, sin copia.

[Política común](../../RATING_CRITERIA.md): top diez/top 15% TODAS;1..10 rivales exactos sustituyen puestos por referencia y paso. Ajenos ESTRICTAMENTE bajo 0.015 s EXCLUIDOS antes de elegir/contar; solo propio menor se fija en 0.015. Empates comparten rango; memoria propia estrictamente bajo 1024 KB solo tiempo. Sin primera posición aparte, admisión 30%mejora ni grupo vacío automático. Instantáneas 18/20 noviembre históricas; abajo grupos completos guardados, no en vivo.

C++ 143 actuales tras 298 exclusiones, ambos tiempos 1/144 pasan solo tiempo. Java 192, rápido 1/193 pasa solo tiempo 364 KB; didáctico 108/193 y memoria 119/193 fallan y quedan. Python 58 actuales(38 CPy 20 PyPy), rápido 2/59 solo tiempo 436 KB; base 23/59 falla tiempo y queda. Go DOS exactos 1.14: SEGUNDO #9138992,0.031 s/980 KB, límites 0.046 s/1127.00 KB; histórico 0.031 s/1088 KB pasa AMBAS, bytes nuevos esperan AC. Rust CERO actuales 1.75 recurre explícitamente a CINCOANTIGUOS 1.25(uno),1.45(uno),1.58(tres). Puestos ordinarios base 5/6 y compacto 6/6 AMBOS pasan top diez,236 KB/56 KB ignorados. Es pase numérico, no cualitativo sin rivales ni grupo exacto pequeño ni admisión por ahorro. Compacto 0.062 s/56 KB usa menos memoria pero más tiempo mostrado que base 0.031 s/236 KB; ambas parejas conservadas.

Todos los tests respetan enteros originales. Ejemplos propios reemplazan originales; oráculos verifican igualdad agregada/unicidad no negativa/cero/negativo/extremos, permutación histórica y decimal en frontera de buffers. Salida textual por tokens: espacios entre Big y Bang! flexibles, mayúsculas/exclamación/grafía numérica exactas.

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

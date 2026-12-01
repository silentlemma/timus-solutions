# 1725. ¡Agotado!

[Timus 1725](https://acm.timus.ru/problem.aspx?space=1&num=1725) · dificultad 142 · math

Problema original de Denis Dublennykh (preparado por Oleg Dolgorukov), del Concurso Regional de Programación por Equipos de los Urales 2009.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Límite de tiempo: 0.5 segundos. Memoria: 64 MB.

Vasya se sienta primero en una fila de n asientos, en el asiento k; los
demás llegan uno a uno hasta llenar la fila. Cada uno entra por el
extremo con menos gente ya sentada entre ese extremo y su asiento, o,
si hay empate, por el extremo más cercano. Hallar el mayor número de
personas que pueden tropezar con las piernas de Vasya.

## Entrada

n y k (1 ≤ k ≤ n ≤ 50, n par).

## Salida

El mayor número de personas que tropiezan con Vasya.

## Evaluación

El manifiesto compara tokens exactos: un entero decimal no negativo, no plan de llegada. Ignora blancos extremos y salto final; tokens extra/ausentes, signo más o ceros iniciales no coinciden con la escritura canónica. Sin tolerancia numérica. Verificación local independiente por DP de subconjuntos cubre todos los órdenes para cada n par≤16 y cada k, contando asientos ocupados y aplicando extremo cercano en empate.

## Ejemplos

### Ejemplo 1

Entrada:

```
10 4
```

Salida:

```
4
```

## Solución

Se llama lado lejano a la parte más larga de la fila más allá de
Vasya; tiene max(k − 1, n − k) asientos. La respuesta es esa cantidad
menos 2, pero no menos de 0. `O(1)`.

Los dos asientos del extremo lejano nunca tropiezan. Más allá del
último no hay nadie, y más allá del penúltimo hay a lo sumo una
persona, mientras que al otro lado está Vasya, y en el empate su propio
extremo está más cerca.

Todos los demás del lado lejano pueden tropezar. Se sientan primero los
dos asientos del extremo y luego se llena el lado lejano desde su
extremo hacia Vasya. Así cada persona nueva tiene en el camino desde el
extremo de Vasya solo a Vasya, y desde el otro extremo al menos a dos
personas, por lo que pasa junto a Vasya.

La gente del lado cercano también puede tropezar, pero solo cuando ese
lado ya está mucho más lleno que el lejano, y entonces la gente del
lado lejano encuentra demasiada gente del lado de Vasya y deja de
tropezar. Nunca sale a cuenta.

Ejemplo propio tiene seis asientos a la derecha del 4. Ocupar 10 y 9, después 8, 7, 6 y 5: los últimos cuatro pasan al primer espectador. Respuesta 4.

Trampas:

- con n = 2 o con Vasya en medio de cuatro asientos la respuesta es 0,
  no un número negativo;
- el lado lejano puede estar a cualquier lado de Vasya.

Los programas calculan la misma fórmula acotada sin simular llegadas: O(1) aritmética/escalares. Valores≤50 y respuesta≤47 caben en enteros normales; limitar a cero evita negativos. Con entrada compacta las tablas O(1) son correctas. Si I cuenta bytes físicos con separadores, parsing O(I); Python read/split y Rust didáctico read_to_string retienen O(I), lectores por carácter estado constante más búferes runtime. Cotas de datos, no RSS del juez. DP independiente guarda máximo por máscara ocupada, comprimiendo historias con iguales decisiones futuras en vez de enumerar literalmente factoriales permutaciones.

## Soluciones optimizadas

Variantes conservan fórmula y bases distintas. C++ scanf/printf evita inicio iostream; Java lee dos tokens decimales pequeños sin signo mediante System.in.read, sin Scanner. Rust compacto usa runtime C, entrada C y búfer fijo de dígitos, conserva límite cero; parser con signo más general que datos positivos legales, sin retener String completo ni salida formateada. Python independiente lee bytes, imprime, hace flush explícito de stdout y os._exit(0), omitiendo limpieza normal del intérprete. Es para proceso separado del juez, sin cambiar asintótica ni garantía portable de rapidez.

Pares Accepted: C++#11289360 (0.015 s /396 KB)→#11304482 (0.015 s /100 KB), tiempo empatado y 296 KB menos (74.75%). Java#11289365 (0.125 s /1592 KB)→#11304483 (0.093 s /352 KB), 25.60% menos tiempo y 1240 KB menos (77.89%). Base CPython#11289363 (0.062 s /340 KB) frente PyPy#11324909 (0.125 s /188 KB), 152 KB menos pero tiempo medido más lento en intérprete distinto; no experimento controlado del mismo intérprete para atribuirlo a os._exit. Rust#11304071 (0.031 s /244 KB)→#11325107 (0.015 s /60 KB), 184 KB menos; un tick no prueba aceleración fiable. Porcentajes describen pares históricos, no regla de admisión del 30%; cada par pertenece al Accepted y fuente indicados.

## Notas por lenguaje

Aplicar [criterios comunes](../../RATING_CRITERIA.md) a todas las familias: top diez o 15%, excepción de 1–10 rivales en compilador exacto, memoria ignorada bajo 1024 KB. Tiempos ajenos menores de 0.015 s se excluyen, no se convierten al mínimo para formar cohorte; empates comparten puesto. Sin rival actual se recurre a otras versiones de la misma familia. Ganar 30% sobre base y meta separada de primer puesto no son reglas de admisión.

Caché: ambos C++ bajo 1024 KB solo tiempo 1/94. Go un rival exacto #9197275 (0.031 s /1008 KB), límites0.046 s/1159.20 KB, nuestro0.031 s/1060 KB cumple ambas. Java rápido352 KB solo tiempo3/111 cumple; base tiempo66/111/memoria55/111 queda por claridad, rápido cubre lenguaje. Base CPython340 KB solo tiempo1/34 cubre Python. PyPy rápido188 KB también solo tiempo, pero27/34 excede top10 y corte15% de6; se conserva estrella previa. Se retiene PyPy de menor memoria con fallo temporal explícito.

Rust sin rival actual recurre a dos históricos(Rust1.25/1.9). Tras fallback puestos ordinarios: rápido tiempo1/3, base3/3; ambos bajo1024 KB solo tiempo, cumplen top10. Rust queda verificado numéricamente, no deducido de ahorro. Medidas/marcas intactas; bases Go/CPython aptas no necesitan duplicados idénticos.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1725_math.cpp](1725_math.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 396 KB | 11289360 |
| [1725_math.go](1725_math.go) | Go 1.14 x64 | math | O(1) | AC | 0.031 s | 1060 KB | 11289361 |
| [1725_math.java](1725_math.java) | Java 1.8 | math | O(1) | AC | 0.125 s | 1592 KB | 11289365 |
| [1725_math.py](1725_math.py) | Python 3.12 x64 | math | O(1) | AC | 0.062 s | 340 KB | 11289363 |
| [1725_math.rs](1725_math.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.031 s | 244 KB | 11304071 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1725_math_optimized.cpp](1725_math_optimized.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 100 KB | 11304482 |
| [1725_math_optimized.java](1725_math_optimized.java) | Java 1.8 | math | O(1) | AC | 0.093 s | 352 KB | 11304483 |
| [1725_math_optimized.py](1725_math_optimized.py) \* | PyPy 3.10 x64 | math | O(1) | AC | 0.125 s | 188 KB | 11324909 |
| [1725_math_optimized.rs](1725_math_optimized.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.015 s | 60 KB | 11325107 |

\* Accepted; aún no se alcanza la meta de clasificación. Esta versión admite más optimización.

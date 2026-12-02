# 1820. Freír ambos lados

[Timus 1820](https://acm.timus.ru/problem.aspx?space=1&num=1820) · dificultad 25 · math

Problema original de Magaz Asanov, del XII Concurso Individual Abierto de la Universidad Estatal de los Urales, 19 de marzo de 2011.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Accepted Java actual con fuente cotejada.** `1820_math_optimized.java` — #11335424: 0.109 s / 432 KB. Los bytes verificados incluyen el comentario aclarado. Se conservan el código ejecutable y las bases legibles.

**Accepted actuales con fuentes cotejadas.** `1820_math.cpp` — #11335141, 0.015 s / 112 KB; `1820_math.go` — #11335151, 0.031 s / 1056 KB; `1820_math.java` — #11335155, 0.140 s / 1592 KB; `1820_math.py` — #11335162, 0.078 s / 400 KB; `1820_math.rs` — #11335176, 0.046 s / 224 KB. Cada recibo coincide con los bytes actuales. Las tablas usan tiempo y memoria de una misma entrega. Las comparaciones históricas inferiores describen sus fuentes anteriores; se conservan las bases legibles.

**Comprobación actual de ranking con tablas guardadas.** Las cinco familias disponibles tienen cobertura admitida con fuentes verificadas: C++, Go, Java, Python y Rust. Bajo 1024 KB se omite memoria; desde 1024 KB se comparan tiempo y memoria. Las bases significativas se conservan aunque otra implementación cubra el rendimiento. Las comparaciones históricas describen sus fuentes y métricas pareadas.

## Tarea

Hay que freír ambos lados de n filetes, un minuto por lado, en una
sartén que admite como mucho k filetes a la vez. Hallar el menor número
de minutos.

Límite de tiempo: 0.5 segundos. Límite de memoria: 64 MB.

## Entrada

Una línea contiene n y k (1 ≤ n, k ≤ 1000).

## Salida

El menor número de minutos.

## Evaluación

Las pruebas del repositorio comparan exactamente los tokens de salida; los espacios entre tokens no son significativos.

## Ejemplos

### Ejemplo 1

Entrada:

```
4 3
```

Salida:

```
3
```

## Solución

Hay 2n caras y se fríen como máximo k por minuto, así que hacen falta al menos⌈2n/k⌉minutos. Las dos caras de un filete deben ocupar minutos distintos: al menos dos. Siempre existe un plan que alcanza la mayor de estas dos cotas inferiores:

- Si n<k, freír los n frentes en el minuto 1 y los n dorsos en el minuto 2. No dividir aquí la lista combinada en grupos de k: podría poner ambas caras de un filete en el mismo minuto.
- Si n≥k, listar frentes 1…n seguidos de dorsos 1…n y tomar grupos consecutivos de hasta k caras. Las dos caras de un filete distan n posiciones, al menos k, y nunca comparten grupo; el dorso va después del frente. Son exactamente⌈2n/k⌉minutos, ya al menos dos. n=k da dos grupos completos.

La respuesta es max(2,⌈2n/k⌉), con techo entero(2n+k−1)/k. No se usa coma flotante ni se almacena la planificación: los programas solo imprimen el número.

En el ejemplo propio n=4, k=3: frentes 1,2,3; luego frente 4 y dorsos 1,2; finalmente dorsos 3,4. Tres minutos alcanzan la cota; freír tandas completas por separado requeriría cuatro.

Precauciones: n=2, k=3 pondría frente 1 y dorso 1 en el primer grupo combinado, por lo que se necesita el caso explícito de dos minutos. Aun con capacidad≥2n las caras no pueden freírse simultáneamente. Para 1≤n, k≤1000 el numerador 2n+k−1≤2999 y la respuesta 2..2000 caben en todos los tipos enteros usados. Aritmética O(1), lectura de Ibytes O(I); Rust y ambos Python retienen toda la entrada, O(I), los demás leen incrementalmente. Las tablas usan O(1) para el dominio fijo acotado.

## Soluciones optimizadas

Todos conservan la misma cota matemática; las versiones optimizadas cambian lectura, salida o cierre del intérprete. Se conservan las bases.

**Mediciones históricas.** - Python usa cooking_time(n, k):2 si n≤k, en otro caso(2n+k−1)//k. Lee bytes con open(0), hace una escritura os.write y después os._exit(0); la escritura ya ocurrió y no usa print con búfer. CPython 3.12 Accepted 11327556:0.078 s/736 KB, básico 11290246:0.093 s/348 KB. Un solo tic no demuestra aceleración reproducible; la memoria aumenta.
- Java usa minutes(n, k)=max(2,(2n+k−1)/k), arreglo de entrada 256 bytes, salida 128 ytemporal decimal 20, en vez de Scanner/formato general. Respuesta más salto de línea: máximo cinco bytes. Accepted 11327469:0.109 s/400 KB, básico 11290247:0.140 s/1608 KB.
- C++ sustituye scanf/printf por conversiones getchar/putchar y un temporal de 20dígitos; calcula el mismo techo con enteros de 64 bits con signo. Accepted 11325061:0.015 s/72 KB frente al básico 11303517:0.031 s/124 KB.
- Go sustituye fmt por os.File portable, arreglos de 4096 bytes para entrada/salida, temporal de 20dígitos e `int64`. Accepted 11328310:0.031 s/824 KB frente al básico 11290244:0.046 s/1076 KB. El bucle de escritura vacía el búfer completo.

Cada par tiempo/memoria sigue ligado a su fuente Accepted intacto; no se trasladan veredictos nuevos ni mínimos históricos a otro archivo.

## Notas por lenguaje

Se aplican los [criterios de clasificación](../../RATING_CRITERIA.md) comunes, sin una meta separada de primer puesto. Bajo 1024 KB solo cuenta el tiempo; en otro caso ambas métricas. Rigen los diez primeros o 15%superior y la regla de referencia/tic para pocas entradas del compilador exacto. Los marcadores no cambian.

**Mediciones históricas.** En caché, Python compacto tiene tiempo 22/591y memoria 583/591;736 KB excluyen memoria y pasa por tiempo. Java compacto tiene tiempo 53/779y memoria 1/779;400 KB también excluyen memoria y 53está en el 15%superior. No necesitan asterisco por no ser primeros. C++ compacto tiene tiempo 1/494 yGo compacto 6/12, ambos bajo 1024 KB. Rust conserva un único básico: dos rivales exactosRust 1.75 dan segunda referencia 11189088 de 0.031 s, con límite de un tic 0.046 s; nuestros 0.031 s/228 KB pasan por tiempo. No hace falta duplicarlo con optimized. Las bases más lentas de otros lenguajes se conservan por claridad.

Ambos Python leen toda la entrada aunque solo hay dos valores; Rust conserva String y valores analizados. Java básico usa Scanner; C++/Go/Java compactos usan búferes fijos. Las pruebas locales, incluso con la salida inmediata Python interceptada, no miden tiempo del juez.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1820_math.cpp](1820_math.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 112 KB | 11335141 |
| [1820_math.go](1820_math.go) | Go 1.14 x64 | math | O(1) | AC | 0.031 s | 1056 KB | 11335151 |
| [1820_math.java](1820_math.java) | Java 1.8 | math | O(1) | AC | 0.140 s | 1592 KB | 11335155 |
| [1820_math.py](1820_math.py) | Python 3.12 x64 | math | O(1) | AC | 0.078 s | 400 KB | 11335162 |
| [1820_math.rs](1820_math.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.046 s | 224 KB | 11335176 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1820_math_optimized.java](1820_math_optimized.java) | Java 1.8 | math | O(1) | AC | 0.109 s | 432 KB | 11335424 |
| [1820_math_optimized.cpp](1820_math_optimized.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 72 KB | 11334950 |
| [1820_math_optimized.go](1820_math_optimized.go) | Go 1.14 x64 | math | O(1) | AC | 0.031 s | 824 KB | 11328310 |
| [1820_math_optimized.py](1820_math_optimized.py) | Python 3.12 x64 | math | O(1) | AC | 0.078 s | 684 KB | 11334934 |

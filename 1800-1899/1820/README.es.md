# 1820. Freír ambos lados

[Timus 1820](https://acm.timus.ru/problem.aspx?space=1&num=1820) · dificultad 25 · math

Problema original de Magaz Asanov, del XII Concurso Individual Abierto de la Universidad Estatal de los Urales, 19 de marzo de 2011.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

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

Todas usan la misma cota: respuesta 2 si n<=k; en otro caso ceil(2*n/k). Las optimizaciones cambian análisis, salida o finalización.

- Python usa cooking_time(n, k) y el techo entero (2*n+k-1)//k. Lee bytes con open(0), escribe la respuesta codificada con os.write y después llama a os._exit(0). La salida ya está escrita; no usa print con búfer.
- Java usa minutes(n, k)=max(2,(2*n+k-1)/k), un arreglo de entrada de 256 bytes, salida de 128 y temporal decimal de 20, en vez de Scanner y formato general. Respuesta y salto ocupan como máximo cinco bytes.
- C++ sustituye conversiones scanf/printf por análisis y salida getchar/putchar y un temporal de 20 dígitos, calculando el mismo techo con enteros de 64 bits con signo.
- Go sustituye fmt por lecturas/escrituras os.File portables, arreglos fijos de entrada/salida de 4096 bytes, un temporal de 20 dígitos y aritmética `int64`. El bucle de escritura completa toda la salida almacenada.

## Notas por lenguaje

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

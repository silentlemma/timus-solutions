# 1877. Comprobaciones alternas

[Timus 1877](https://acm.timus.ru/problem.aspx?space=1&num=1877) · dificultad 19 · implementation

Problema original de Denis Mukhametianov, del Concurso Regional por Equipos de Programación de los Urales 2011.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un dispositivo alterna dos códigos de acceso de cuatro cifras en comprobaciones
sucesivas, empezando por el primero. Se prueban candidatos en orden creciente
de 0000 a 9999, uno por comprobación. Decide si alguno coincide con el código
activo en ese momento.

Límite de tiempo: 0,5 segundos. Límite de memoria: 64 MB.

## Entrada

Primera línea: código del primer candado; segunda: código del segundo. Cada uno es una cadena de exactamente cuatro dígitos 0..9. Los ceros iniciales forman parte de su representación y toda conversión numérica debe ser decimal.

## Salida

"yes" si algún candidato coincide con su código activo; "no" en otro caso.

## Evaluación

El manifiesto usa tokens. Compara literalmente secuencias separadas por blancos: un yes o no en minúsculas, permitiendo blancos extremos. YES, otra palabra o un token extra se rechazan. La validación independiente simula todos los intentos crecientes 0000..9999 alternando el candado y compara las cadenas de códigos con las probadas en cada uno, aparte de la condición numérica de paridad.

## Ejemplos

### Ejemplo 1

Entrada:

```
3179
8204
```

Salida:

```
no
```

### Ejemplo 2

Entrada:

```
2468
1357
```

Salida:

```
yes
```

## Solución

En la comprobación k (desde 0), el candidato k se compara con el primer código
si k es par y con el segundo si es impar. Hay coincidencia exactamente cuando
el primer código es par o el segundo es impar. `O(1)`.

En nuestro caso seguro 3179/8204, cada código se prueba en el otro candado. En 2468/1357 ambos tienen una comprobación coincidente en el calendario; el primer acierto ocurre en la más temprana.

Trampas:

- los códigos con ceros a la izquierda deben leerse como decimales;
  `fmt.Scan` de Go puede leer "0009" como 0 y 9, así que la solución
  en Go lee cadenas;
- solo importa la paridad de cada código, no cuál es menor.

Una simulación completa asigna las 10000 cadenas de cuatro dígitos al candado activo en esa comprobación, alternándolo tras cada intento. Cada código se prueba en ambas posiciones con contraparte segura y con una que ya abre, cubriendo todas las conversiones sin enumerar cien millones de pares. Incluye ceros iniciales y los dígitos decimales 8/9.

## Soluciones optimizadas

La solución optimizada en Java analiza los números byte a byte desde `System.in` en lugar de usar `Scanner`.

La versión optimizada en Go usa bufio.Reader de 64 bytes y acumulación decimal explícita para ambos valores, luego la misma condición de paridad.

La versión optimizada en Rust lee todo en `Vec<u8>`, toma dos porciones delimitadas por blancos y pliega cada token de cuatro dígitos en un `u64` decimal. Evalúa `first%2==0 || second%2==1`, elige `b"yes\n"` o `b"no\n"` fijos y escribe con `stdout().lock().write_all`. La salida es una palabra, no un número; no hay recurrencia ni formateo numérico. El Rust claro se conserva sin cambios.

Python optimizado divide la entrada binaria en dos tokens de bytes y comprueba la misma condición de paridad.

## Notas por lenguaje

Los nueve fuentes usan la misma prueba de paridad y estado constante para las dos líneas de cuatro dígitos. Go básico lee cadenas y llama strconv.Atoi; el compacto acumula decimal, sin tratar ceros iniciales como octal. Java cambia Scanner/cadenas por System.in byte a byte. Python básico lee dos líneas, compacto lee/divide toda la entrada binaria. Rust básico lee String y vector numérico; compacto retiene el vector de bytes y emite yes/no fijos. Con I bytes, lectura completa O(I) tiempo/espacio, pero el formato válido ocupa como mucho 12 bytes incluso con CRLF: todas las versiones listadas son O(1) bajo esta restricción. Son cambios de representación, no de algoritmo matemático.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1877_implementation.cpp](1877_implementation.cpp) | G++ 13.2 x64 | implementation | O(1) | AC | 0.015 s | 116 KB | 11303804 |
| [1877_implementation.go](1877_implementation.go) | Go 1.14 x64 | implementation | O(1) | AC | 0.031 s | 1064 KB | 11291005 |
| [1877_implementation.java](1877_implementation.java) | Java 1.8 | implementation | O(1) | AC | 0.109 s | 1572 KB | 11291007 |
| [1877_implementation.py](1877_implementation.py) | Python 3.12 x64 | implementation | O(1) | AC | 0.093 s | 404 KB | 11291006 |
| [1877_implementation.rs](1877_implementation.rs) | Rust 1.75 x64 | implementation | O(1) | AC | 0.031 s | 232 KB | 11303805 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1877_implementation_optimized.java](1877_implementation_optimized.java) | Java 1.8 | implementation | O(1) | AC | 0.109 s | 336 KB | 11303782 |
| [1877_implementation_optimized.go](1877_implementation_optimized.go) | Go 1.14 x64 | implementation | O(1) | AC | 0.031 s | 904 KB | 11301778 |
| [1877_implementation_optimized.py](1877_implementation_optimized.py) | Python 3.12 x64 | implementation | O(1) | AC | 0.078 s | 392 KB | 11301784 |
| [1877_implementation_optimized.rs](1877_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(1) | AC | 0.015 s | 216 KB | 11328604 |

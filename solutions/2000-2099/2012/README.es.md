# 2012. Doce Tareas Antes del Límite

[Timus 2012](https://acm.timus.ru/problem.aspx?space=1&num=2012) · dificultad 17 · math

Problema original de Alexander Ipatov, preparado por Olga Soboleva, de la subregión oriental del NEERC 2014.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Una sesión de cinco horas contiene doce tareas. Durante la primera hora
se terminan exactamente `f`. Aunque se acaben antes, la tarea siguiente
comienza solo al terminar esa hora completa. Cada tarea restante ocupa
exactamente 45 minutos y se trabaja en secuencia. Decide si todas
terminan dentro de la sesión.

## Entrada

Un entero `f`, `1 ≤ f ≤ 11`. Tiempo límite 1 segundo, memoria 64 MB.

## Salida

Escribe `YES` en mayúsculas si el plan termina a tiempo, o `NO` en caso
contrario. La respuesta única se compara por tokens.

## Evaluación

Las salidas se comparan token a token.

## Ejemplos

```
8
```

```
YES
```

```
6
```

```
NO
```

Nuestros ejemplos usan f=8 y f=6. Tras ocho quedan cuatro tareas: terminan a los 60+45+45+45+45=240 minutos, antes de 300. Tras seis quedan seis y terminan en el minuto 330: NO. La suite comprueba independientemente cada f legal de 1 a 11 exactamente una vez.

## Solución

La primera hora ocupa 60 minutos, y las 12 − f tareas restantes 45
minutos cada una, una tras otra. El plan cabe cuando
60 + 45 · (12 − f) ≤ 300, es decir, cuando f ≥ 7. `O(1)`.

Detalle: las tareas restantes empiezan solo después de la primera hora
completa, aunque las primeras f se terminen antes.

## Soluciones optimizadas

**Python.** Conserva la prueba exacta de tiempo constante 60+(12−F)*45<=300. Convierte el texto decimal de sys.stdin.buffer en un entero, imprime el mismo YES/NO, vacía explícitamente stdout y llama a os._exit(0) para omitir la limpieza del intérprete. Cambia la E/S y la finalización, no el algoritmo matemático; no garantiza una aceleración portable.

Las soluciones optimizadas en C++ y Java comprueban la misma desigualdad. C++ lee con `scanf` e imprime con `puts` en lugar de `iostream`. Java analiza el número a mano desde `System.in` en lugar de usar `Scanner`.

La solución optimizada en Rust escribe la respuesta como bytes en una sola llamada en lugar de usar `println!`.

En la pareja de Python de las tablas, la entrega optimizada registra menos tiempo, pero más memoria que la básica. Son observaciones de dos ejecuciones reales: no demuestran que los cambios de entrada/salida o terminación causaran esas diferencias ni garantizan una aceleración reproducible.

## Notas por lenguaje

Go optimizado usa bufio.Reader de 64 bytes y análisis decimal directo en lugar de fmt.Fscan.

Cálculo matemático y estado numérico O(1). Analizar I bytes aún cuesta O(I); Python lee todos los bytes y Rust todo el String, por lo que relleno de espacios puede retener O(I) texto. Los lectores formateados o de bytes C++/Java/Go procesan el mismo f decimal acotado.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [2012_math.cpp](2012_math.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 380 KB | 11292500 |
| [2012_math.go](2012_math.go) | Go 1.14 x64 | math | O(1) | AC | 0.015 s | 1080 KB | 11292501 |
| [2012_math.java](2012_math.java) | Java 1.8 | math | O(1) | AC | 0.125 s | 1532 KB | 11303528 |
| [2012_math.py](2012_math.py) | Python 3.12 x64 | math | O(1) | AC | 0.078 s | 348 KB | 11292502 |
| [2012_math.rs](2012_math.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.046 s | 236 KB | 11292505 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [2012_math_optimized.cpp](2012_math_optimized.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 104 KB | 11334952 |
| [2012_math_optimized.java](2012_math_optimized.java) | Java 1.8 | math | O(1) | AC | 0.078 s | 432 KB | 11303529 |
| [2012_math_optimized.rs](2012_math_optimized.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.015 s | 220 KB | 11303792 |
| [2012_math_optimized.go](2012_math_optimized.go) | Go 1.14 x64 | math | O(1) | AC | 0.015 s | 892 KB | 11333014 |
| [2012_math_optimized.py](2012_math_optimized.py) | Python 3.12 x64 | math | O(1) | AC | 0.062 s | 584 KB | 11333472 |

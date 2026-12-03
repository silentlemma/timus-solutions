# 1607. Negociar un precio común

[Timus 1607](https://acm.timus.ru/problem.aspx?space=1&num=1607) · dificultad 46 · implementation

Problema original de Denis Musin, del IX Campeonato Abierto Individual de la Universidad Estatal de los Urales, 1 de marzo de 2008.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Accepted de la revisión actual de comentarios.** `1607_math.java` — #11335517, 0.109 s / 368 KB. Los algoritmos ejecutables no cambian. Cada par de tiempo y memoria procede de un único envío del código exacto; las comparaciones anteriores son históricas.

## Tarea

El comprador regatea con un vendedor. El comprador empieza en a y sube la oferta en b
cada vez; el vendedor empieza en c y baja el precio en d cada vez;
hablan por turnos, primero el comprador. Ninguno nombra un precio que pase el
del otro: el vendedor acepta la oferta de el comprador en vez de pedir menos, y
El comprador acepta el precio del vendedor en vez de ofrecer más. ¿Cuánto paga
El comprador? Todos los números van de 1 a 10000.

Límite de tiempo: 0,5 segundos. Límite de memoria: 64 MB.

## Entrada

Una línea contiene cuatro enteros a, b, c, d, todos entre 1 y 10000: oferta inicial del comprador, incremento positivo por réplica, demanda inicial del vendedor y descuento positivo por réplica, respectivamente.

## Salida

El precio acordado.

## Evaluación

Las pruebas del repositorio comparan todo el texto de salida, ignorando solo el espacio en blanco final. Conserva los espacios significativos, los saltos de línea, las mayúsculas y la puntuación.

## Ejemplos

### Ejemplo 1

Entrada:

```
20 7 50 6
```

Salida:

```
38
```

## Solución

Se simula el regateo. Si a ya es al menos c, el vendedor lo acepta. Si
no, el comprador sube b; si eso alcanza el precio del vendedor, el comprador acepta ese
precio. Luego el vendedor baja d; si eso alcanza la oferta de el comprador, el
vendedor la acepta. La distancia se reduce al menos en 2 por ronda, así
que hay como mucho unas 5000 rondas: `O(max(1, c - a))`. Los resultados se
compararon con una implementación independiente en 800 entradas
aleatorias.

Detalles a tener en cuenta:

- el lado que pasaría el precio del otro cede al precio del otro, así
  que la respuesta siempre es un precio que se llegó a nombrar (pruebas
  04 y 05);
- el comprador puede empezar por encima del precio del vendedor; entonces no hay
  regateo y el comprador paga a (prueba 02).

## Soluciones optimizadas

`1607_math.java` y `1607_math.py` usan la misma fórmula exacta. Si a≥c, devuelven a. Si no, q=⌊(c−a−1)/(b+d)⌋ cuenta rondas completas tras las que los precios siguen separados: q(b+d)<c−a; la ronda siguiente alcanza el acuerdo. El comprador propone a+(q+1)b; si alcanza c−qd, acepta ese precio del vendedor; si no, el vendedor acepta la oferta del comprador al rebajar a continuación. La respuesta es min(a+(q+1)b,c−qd). Restar uno trata bien la igualdad exacta. Todos los precios intermedios propuestos son menores que 20000 bajo los límites, por lo que bastan enteros con signo ordinarios. La aritmética acotada tarda O(1) y usa espacio auxiliar O(1); se conservan las simulaciones separadas.

**Mediciones históricas anteriores al reenvío de comentarios.** Java math lee System.in byte a byte y emite cifras con su propio búfer. Su Accepted exacto Java 1.8 #11327420 es 0.109 s / 348 KB. La simulación conservada con solo lectura optimizada `1607_implementation_optimized.java` tiene su propio Accepted #11303763,0.125 s / 316 KB; la versión didáctica con Scanner #11288188 mide 0.140 s / 1600 KB. El envío con lectura optimizada midió menos tiempo y memoria que Scanner; el de fórmula usó32 KB más que aquel y midió menos tiempo. Son observaciones separadas, no prueba de aceleración portable, y sus métricas no se mezclan.

Python math vacía stdout explícitamente antes de os._exit(0). Es un solo archivo intacto, no una copia por intérprete. El Accepted elegido CPython 3.12 #11327029 mide 0.078 s / 692 KB, frente al CPython didáctico#11288185 con 0.093 s / 416 KB: menor tiempo medido pero más memoria. El Accepted anterior del mismo fuente en PyPy 3.10 #11324835 mide 0.156 s / 200 KB, más lento que CPython didáctico pero con menos memoria. La comparación histórica 0.093→0.156 s y 416→200 KB corresponde a entornos diferentes, no a la fila CPython elegida. Omitir la finalización del intérprete no cambia la complejidad matemática ni garantiza mejoras de velocidad portables.

Puestos archivados del grupo de compiladores del 2026-11-20, primero tiempo y luego memoria: Java math 48/411 y 4/411; CPython math elegido 4/97 y 62/97. Son observaciones históricas, no reglas actuales distintas por lenguaje. Ambas filas math elegidas cumplen según la caché actual por tiempo; al usar menos de 1024 KB, no se compara el puesto de memoria. La simulación Java con solo lectura optimizada sigue por debajo del umbral temporal y conserva su asterisco.

## Notas por lenguaje

Se aplica la [política común](../../RATING_CRITERIA.md) a las cinco familias: primeros 10 o 15% en las métricas aplicables; memoria estrictamente menor que 1024 KB implica solo tiempo. También se aplican la referencia de muestra pequeña y la tolerancia de un tick. C++, Go y Rust ya quedan cubiertos por archivos didácticos válidos; Java y Python, por las fórmulas. Las variantes didácticas separadas requieren corrección y se conservan por claridad aunque no cumplan una meta temporal. No hay meta separada de primer puesto ni admisión por mejora del 30%.

Solo comparación histórica: la instantánea del 18 de noviembre de 2026 de otros autores/compiladores entonces actuales compartía puestos en empates sin corte por ID ni fecha; PyPy math figuraba con tiempo 97/97 y memoria 1/97. Es un grupo archivado, no un puesto actual nuevo. La política actual excluye tiempos rivales inferiores a 0.015 s antes de seleccionar y trata los propios inferiores a 0.015 s como 0.015 s.

La simulación tarda O(max(1,c−a)) como cota amplia, o más precisamente O(1+max(0,c−a)/(b+d)) rondas, con estado numérico O(1). La fórmula salta todas las rondas completas en trabajo constante. Python y Rust didáctico retienen texto de longitud I, con O(I) espacio adicional; analizarlo tarda O(I). Java math usa un búfer fijo de 1024 bytes para salida. Se conservan fuentes, comentarios sustanciales y todos los metadatos Accepted emparejados.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1607_implementation.cpp](1607_implementation.cpp) | G++ 13.2 x64 | implementation | O(max(1, c - a)) | AC | 0.015 s | 132 KB | 11288177 |
| [1607_implementation.go](1607_implementation.go) | Go 1.14 x64 | implementation | O(max(1, c - a)) | AC | 0.015 s | 1112 KB | 11288180 |
| [1607_implementation.java](1607_implementation.java) | Java 1.8 | implementation | O(max(1, c - a)) | AC | 0.140 s | 1600 KB | 11288188 |
| [1607_implementation.py](1607_implementation.py) | Python 3.12 x64 | implementation | O(max(1, c - a)) | AC | 0.093 s | 416 KB | 11288185 |
| [1607_implementation.rs](1607_implementation.rs) | Rust 1.75 x64 | implementation | O(max(1, c - a)) | AC | 0.031 s | 224 KB | 11288189 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1607_implementation_optimized.java](1607_implementation_optimized.java) \* | Java 1.8 | implementation | O(max(1, c - a)) | AC | 0.125 s | 316 KB | 11303763 |
| [1607_math.java](1607_math.java) | Java 1.8 | math | O(1) | AC | 0.109 s | 368 KB | 11335517 |
| [1607_math.py](1607_math.py) | Python 3.12 x64 | math | O(1) | AC | 0.078 s | 692 KB | 11327029 |

\* Accepted; aún no se alcanza la meta de clasificación. Esta versión admite más optimización.

# 1607. Negociar un precio común

[Timus 1607](https://acm.timus.ru/problem.aspx?space=1&num=1607) · dificultad 46 · implementation

Problema original de Denis Musin, del IX Campeonato Abierto Individual de la Universidad Estatal de los Urales, 1 de marzo de 2008.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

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

versión optimizada en Java y versión optimizada en Python usan la misma fórmula exacta. Si a≥c, devuelven a. Si no, q=⌊(c−a−1)/(b+d)⌋ cuenta rondas completas tras las que los precios siguen separados: q(b+d)<c−a; la ronda siguiente alcanza el acuerdo. El comprador propone a+(q+1)b; si alcanza c−qd, acepta ese precio del vendedor; si no, el vendedor acepta la oferta del comprador al rebajar a continuación. La respuesta es min(a+(q+1)b,c−qd). Restar uno trata bien la igualdad exacta. Todos los precios intermedios propuestos son menores que 20000 bajo los límites, por lo que bastan enteros con signo ordinarios. La aritmética acotada tarda O(1) y usa espacio auxiliar O(1); se conservan las simulaciones separadas.

Java con fórmula usa entrada byte a byte desde System.in y salida decimal con búfer. La simulación optimizada separada especializa el análisis numérico y conserva el algoritmo por rondas. La simulación legible con Scanner permanece junto a ambas alternativas.

Python con fórmula vacía stdout antes de os._exit(0). El mismo fuente puede ejecutarse con distintos intérpretes sin duplicar archivos. Omitir la finalización del intérprete no cambia la complejidad matemática, y las ejecuciones individuales no prueban una mejora portable.

Las versiones matemáticas Java y Python ofrecen cobertura válida según los criterios comunes. La simulación Java separada con análisis manual conserva Accepted, pero no alcanza el umbral temporal y mantiene su asterisco.

## Notas por lenguaje

Se aplica la [política común](../../RATING_CRITERIA.md) a las cinco familias: primeros 10 o 15% en las métricas aplicables; memoria estrictamente menor que 1024 KB implica solo tiempo. También se aplican la referencia de muestra pequeña y la tolerancia de un tick. C++, Go y Rust ya quedan cubiertos por archivos didácticos válidos; Java y Python, por las fórmulas. Las variantes didácticas separadas requieren corrección y se conservan por claridad aunque no cumplan una meta temporal. No hay meta separada de primer puesto ni admisión por mejora del 30%.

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

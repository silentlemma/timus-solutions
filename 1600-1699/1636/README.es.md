# 1636. Comparar tiempos sin intentos rechazados

[Timus 1636](https://acm.timus.ru/problem.aspx?space=1&num=1636) · dificultad 61 · implementation

Problema original de Alex Samsonov, del XIII Campeonato Abierto de Programación por Equipos de la Universidad Estatal de los Urales.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Dos equipos resolvieron los mismos diez problemas. El ganador tiene penalización T1 y el segundo T2. Cada intento rechazado en un problema resuelto añade 20 minutos al segundo. Con sus diez contadores, decide si ganaría al eliminar esas penalizaciones. Un empate sigue favoreciendo al ganador original.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

La primera línea contiene T1,T2 en minutos, 250≤T1≤T2≤2400. La segunda contiene exactamente diez enteros no negativos, uno por problema, con los intentos penalizados del segundo.

## Salida

`Dirty debug :(` si los intentos le costaron el primer puesto al segundo, y
`No chance.` en otro caso.

## Evaluación

Las pruebas del repositorio comparan exactamente los tokens de salida; los espacios entre tokens no son significativos.

## Ejemplos

### Ejemplo 1

Entrada:

```
450 550
1 0 0 2 0 0 0 1 0 1
```

Salida:

```
No chance.
```

### Ejemplo 2

Entrada:

```
450 549
1 0 0 2 0 0 0 1 0 1
```

Salida:

```
Dirty debug :(
```

## Solución

Resta 20 minutos de T2 por cada intento penalizado. El segundo gana solo con resultado estrictamente menor que T1; la igualdad mantiene el orden. Diez sumas y una comparación cuestan O(1) de aritmética. Analizar I bytes cuesta O(I); los arreglos de tokens Python y el String completo Rust ocupan O(I), mientras C++/Go/Java procesan en flujo con estado numérico acotado.

Detalles a tener en cuenta:

- el mismo tiempo limpio sigue siendo derrota (prueba 03), un minuto
  menos es victoria (prueba 04);
- las respuestas terminan en un punto y en una cara triste, ambos parte
  del texto esperado.

Las respuestas coinciden con una implementación aceptada independiente
en 100 pruebas aleatorias.

## Soluciones optimizadas

Java optimizado analiza bytes de `System.in` en lugar de `Scanner`. Su Accepted emparejado es 0,093 s / 368 KB frente a 0,109 s / 1600 KB: 14,7% menos tiempo mostrado y 77% menos memoria. Es un par de mediciones separado aproximadamente por un tick, sin demostrar aceleración estable en cada ejecución.

`1636_implementation_optimized.py`. Conserva T2-20*sum(rejections)<T1 estrictamente: igualdad aún da No chance. Lee tokens enteros por map y consume los diez contadores restantes con sum, sin lista entera separada de intentos ni entrada decodificada. Trabajo O(P), P=10 contadores; sigue existiendo almacenamiento de tokens. El programa independiente para el juez vacía stdout antes de os._exit(0), omitiendo la finalización normal del intérprete. Su propio Accepted acredita la mejora de memoria. El cambio de salida por sí solo no mejora la complejidad asintótica y su beneficio de ejecución no se garantiza en otras plataformas. La versión sencilla no cambia.

Frente a `1636_implementation.py`: tiempo 0.078 s → 0.109 s; memoria 428 KB → 216 KB.

## Notas por lenguaje

La instantánea histórica del 18 de noviembre de 2026 usó otros autores en compiladores vigentes entonces, sin corte por ID/fecha. Registró PyPy en tiempo 62/80 y memoria 1/80; esos puestos solo describen aquella muestra.

Aplica los [criterios actuales](../../RATING_CRITERIA.md) a todas las familias: primeros diez o 15% superior para la cohorte usual, con sustitución por referencia/tick para 1–10 rivales en el compilador exacto. Se excluyen rivales inferiores a 0,015 s, solo nuestro tiempo tiene ese suelo, y con nuestra memoria estrictamente menor que 1024 KB se compara solo tiempo. Ni una mejora del 30% ni una exigencia separada del primer puesto permiten admisión; sin rivales no hay aprobación numérica.

La caché actual admite C++, Go, Rust y CPython didáctico; Java optimizado cubre Java. El PyPy conservado, más lento, es Accepted pero aún falla el objetivo de tiempo: mantiene el asterisco. Dividir tokens Python aún ocupa O(I), incluso con conversión perezosa sin lista separada de intentos; flush antes de os._exit conserva la salida de este programa independiente. Java sencillo se conserva por claridad sin exigirle la meta de velocidad. Las siete fuentes y sus pares reales compilador/Accepted/tiempo/memoria permanecen intactos.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1636_implementation.cpp](1636_implementation.cpp) | G++ 13.2 x64 | implementation | O(1) | AC | 0.015 s | 116 KB | 11303772 |
| [1636_implementation.go](1636_implementation.go) | Go 1.14 x64 | implementation | O(1) | AC | 0.031 s | 1064 KB | 11288447 |
| [1636_implementation.java](1636_implementation.java) | Java 1.8 | implementation | O(1) | AC | 0.109 s | 1600 KB | 11288449 |
| [1636_implementation.py](1636_implementation.py) | Python 3.12 x64 | implementation | O(1) | AC | 0.078 s | 428 KB | 11288448 |
| [1636_implementation.rs](1636_implementation.rs) | Rust 1.75 x64 | implementation | O(1) | AC | 0.015 s | 244 KB | 11303773 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1636_implementation_optimized.java](1636_implementation_optimized.java) | Java 1.8 | implementation | O(1) | AC | 0.093 s | 368 KB | 11303765 |
| [1636_implementation_optimized.py](1636_implementation_optimized.py) \* | PyPy 3.10 x64 | implementation | O(P), P=10 | AC | 0.109 s | 216 KB | 11325073 |

\* Accepted; aún no se alcanza la meta de clasificación. Esta versión admite más optimización.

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

El ejecutor compara respuestas guardadas y usa la implementación C++ básica declarada como referencia de las entradas generadas. Las pruebas límite distinguen empate y ventaja de un minuto para verificar la comparación estricta.

## Soluciones optimizadas

Java optimizado analiza enteros byte a byte desde System.in en lugar de Scanner y aplica la misma comparación estricta del tiempo sin penalizaciones. Conserva el texto de respuesta.

Comparaciones registradas: Java: menos tiempo y memoria. Son observaciones de mediciones emparejadas del juez, no garantía de aceleración portable.

## Notas por lenguaje

Aplica los [criterios actuales](../../RATING_CRITERIA.md) a todas las familias: primeros diez o 15% superior para la cohorte usual, con sustitución por referencia/tick para 1–10 rivales en el compilador exacto. Se excluyen rivales inferiores a 0,015 s, solo nuestro tiempo tiene ese suelo, y con nuestra memoria estrictamente menor que 1024 KB se compara solo tiempo. Sin rivales no hay aprobación numérica.

Las implementaciones básicas legibles ya proporcionan cobertura que cumple los criterios con fuentes verificadas para Python; esas familias no necesitan otro archivo rápido. Las tablas conservan el Accepted propio y las mediciones emparejadas de cada implementación restante.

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

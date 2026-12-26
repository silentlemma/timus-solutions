# 1350. Comedor

[Timus 1350](https://acm.timus.ru/problem.aspx?space=1&num=1350) · dificultad 384 · implementation

Problema original de Pavel Egorov, del Campeonato Escolar, marzo de 2005.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un menú tiene N ≤ 100 productos, y la comida del día se hace con M
distintos de ellos, sin saber cuáles. La comen K + 1 ≤ 101 estudiantes;
de cada uno se conocen los productos que le son peligrosos. El primer
estudiante comió y quedó bien. Para cada uno de los otros K hay que
imprimir `YES` si la comida es sin duda inofensiva para esa persona,
`NO` si sin duda contiene algo peligroso para ella, y `MAYBE` si puede
ser cualquiera de las dos cosas.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

La primera línea contiene N (1 ≤ N ≤ 100), seguida de N líneas separadas con nombres no vacíos, sensibles a mayúsculas, de hasta 40 letras latinas o dígitos. La siguiente contiene K (1 ≤ K ≤ 100). Cada uno de los K+1 bloques empieza en una línea separada con Ni (0 ≤ Ni ≤ N), seguida de Ni líneas con nombres de productos del menú peligrosos para ese estudiante. El bloque cero describe al estudiante que comió sin consecuencias. La última línea contiene M (0 ≤ M ≤ N), la cantidad de productos distintos del plato.

## Salida

K líneas con `YES`, `NO` o `MAYBE`, en el orden de los K bloques posteriores al bloque cero. La respuesta i corresponde al estudiante i+1.

## Evaluación

Las pruebas del repositorio comparan exactamente los tokens de salida; los espacios entre tokens no son significativos.

## Ejemplos

### Ejemplo 1

Entrada:

```
5
Apple
Bread
Cocoa
Dill
Egg
3
1
Egg
1
Egg
3
Apple
Bread
Cocoa
1
Dill
2
```

Salida:

```
YES
NO
MAYBE
```

## Solución

Como el primer estudiante quedó bien, ninguno de sus productos
peligrosos está en la comida: la comida son M productos del resto, el
conjunto seguro S. Para otro estudiante con productos peligrosos D:

- si M = 0, o ningún producto de S está en D, toda comida posible es
  inofensiva: `YES`;
- si fuera de D hay menos de M productos de S, toda comida de M
  productos tiene que tomar alguno de D: `NO`;
- si no, una comida puede evitar D y otra incluirlo: `MAYBE`.

Véanse la explicación optimizada y las tablas de complejidad para entrada, peor caso hash y espacio retenido.

Detalles a tener en cuenta:

- con M = 0 no se come nada y todos quedan bien (prueba 02);
- los nombres distinguen mayúsculas: `Milk` y `milk` son dos productos
  (prueba 04);
- los productos peligrosos fuera de S no importan, porque no pueden
  estar en la comida.

Las respuestas se compararon con probar todas las comidas posibles en
400 comedores aleatorios de hasta 6 productos.

## Soluciones optimizadas

C++, Go y Rust compactos asignan índices y conservan solo estado por producto y recuentos peligrosos por estudiante. El último índice de estudiante elimina menciones repetidas. C++ y Rust buscan nombres ordenados; Go usa un mapa hash. Sean L ≤ 40 la longitud máxima, T las menciones peligrosas, I los bytes de entrada y B los búferes fijos. El almacenamiento compacto es O(NL+N+K+B). La búsqueda ordenada cuesta O(I+(N+T)L log(N+1)+K). Go tiene tiempo esperado O(I+N+T+K) y peor caso conservador por colisiones O(I+(N+T)NL+K). Java con bitsets asigna índices a P nombres distintos y guarda W = ceil(P/64) palabras por estudiante. Su diccionario abierto compara nombres completos tras colisiones y se reserva según N antes de deduplicar. Tiempo esperado O(I+(K+1)W+N); espacio auxiliar O(N+PL+(K+1)W+K+B), incluida esa reserva. Las colisiones pueden empeorar búsquedas sin cambiar respuestas. El Java adicional con búfer más lento queda privado; Java básico legible se conserva como docente sin afirmar admisión rápida.

## Notas por lenguaje

Las bases conservan conjuntos sencillos y clasificación legible; una cota conservadora del almacenamiento retenido es O(I+(N+T)L+K). Python básico ya aporta cobertura admisible. Java básico es un docente correcto y su bitset separado aporta cobertura admisible. Rust optimizado no tiene rivales ajenos elegibles y usa una aprobación explícita ligada al código frente al C++ optimizado Accepted. Su puesto numérico sigue desconocido y no se inventa. Las mediciones reales permanecen emparejadas en las tablas. Se aplican los [criterios comunes](../../../docs/RATING_CRITERIA.md), incluidas muestras pequeñas, tick y excepción de memoria estrictamente por debajo de 1024 KB.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1350_implementation.cpp](1350_implementation.cpp) | G++ 13.2 x64 | implementation | O(I+NK log(N+1)) | AC | 0.062 s | 1344 KB | 11285155 |
| [1350_implementation.go](1350_implementation.go) | Go 1.14 x64 | implementation | Expected O(I+NK); worst O(I+N^2 K) | AC | 0.031 s | 2156 KB | 11285156 |
| [1350_implementation.java](1350_implementation.java) | Java 1.8 | implementation | Expected O(I+NK); worst O(I+N^2 K) | AC | 0.140 s | 6524 KB | 11285160 |
| [1350_implementation.py](1350_implementation.py) | Python 3.12 x64 | implementation | Expected O(I+NK); worst O(I+N^2 K) | AC | 0.078 s | 2240 KB | 11285157 |
| [1350_implementation.rs](1350_implementation.rs) | Rust 1.75 x64 | implementation | Expected O(I+NK); worst O(I+N^2 K) | AC | 0.015 s | 1560 KB | 11285161 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1350_implementation_optimized.cpp](1350_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(I+(N+T)L log(N+1)+K) time; O(NL+N+K+B) space | AC | 0.015 s | 428 KB | 11345806 |
| [1350_implementation_optimized.go](1350_implementation_optimized.go) | Go 1.14 x64 | implementation | Expected O(I+N+T+K); worst O(I+(N+T)NL+K); O(NL+N+K+B) space | AC | 0.031 s | 924 KB | 11345808 |
| [1350_implementation_optimized.rs](1350_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(I+(N+T)L log(N+1)+K) time; O(NL+N+K+B) space | AC | 0.015 s | 212 KB | 11345810 |
| [1350_bitmask_implementation_optimized.java](1350_bitmask_implementation_optimized.java) | Java 1.8 | bitmask, implementation | Expected O(I+(K+1)W+N) time; O(N+PL+(K+1)W+K+B) space | AC | 0.109 s | 448 KB | 11326945 |

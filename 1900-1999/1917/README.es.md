# 1917. Eliminación segura de grupos por umbral

[Timus 1917](https://acm.timus.ru/problem.aspx?space=1&num=1917) · difficulty 242 · greedy

Problema original de Denis Dublennykh, de la subregión oriental del NEERC 2012.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Verificación actual del código fuente.** Las tablas actuales vinculan los archivos revisados con envíos Accepted cuyo código está verificado. Las notas anteriores sobre envíos pendientes o filas históricas describen el estado previo al reenvío; sus afirmaciones de espera de Accepted quedan sustituidas por esta verificación. El tiempo y la memoria de cada fila actual proceden de su único envío indicado. Las versiones sencillas separadas se conservan por claridad y no son objetivos de optimización.

## Tarea

Cada moneda tiene un umbral positivo. Un hechizo de fuerza s elimina
todas las monedas restantes con umbral≤s y libera energía s por la
cantidad recién eliminada. Cada hechizo debe liberar como máximo p.
Maximizar monedas eliminadas y, después, minimizar hechizos para ese máximo.
Límites: 1 segundo, 64 MB.

## Entrada

n,p con 1≤n≤1000 y 1≤p≤1 000 000 000, seguidos por n umbrales
1≤aᵢ≤1 000 000 en cualquier orden.
n, p y todos los umbrales son enteros.

## Salida

Máxima cantidad eliminable y mínimo número de hechizos. Si no se puede
eliminar ninguna moneda, escribir `0 0`.

## Evaluación

Exactamente dos tokens enteros textuales, monedas/hechizos; blancos flexibles. No se normalizan ceros iniciales, signos más ni decimales en la salida.

## Ejemplos

```
7 12
4 1 9 3 4 9 1
```

```
5 2
```

## Solución

Ordenar y agrupar umbrales iguales. Un grupo de c monedas con umbral t
no puede dividirse: un hechizo débil no elimina ninguna, y el primero
con fuerza≥t elimina todas simultáneamente.

Si ct>p, ese grupo no se puede eliminar ni solo. Mayor fuerza o más
monedas empeoran la energía. También bloquea todos los umbrales superiores,
pues cualquier hechizo que los elimine incluiría este grupo. El máximo
es el prefijo anterior al primer grupo así; cada grupo previo puede
eliminarse individualmente, por lo que se alcanza ese límite.

Dividir el prefijo factible de forma voraz. Mantener active monedas
en el lote actual; añadir el siguiente grupo entero si (active+c)t≤p.
Si no cabe, cerrar el lote previo no vacío y comenzar con el nuevo grupo.
Cerrar el lote final si queda alguno. La fuerza mínima de cada lote
es su umbral máximo. Comprobar ct>p antes de iniciar un lote y no contar vacíos.

### Optimalidad del lote más largo

Al añadir grupos no disminuyen ni cantidad ni umbral máximo. El primer
lote voraz es el mayor prefijo factible. Sustituir el primer lote de
cualquier partición óptima por él, borrar de los lotes posteriores las
monedas adicionales eliminadas y descartar lotes vacíos. Ningún lote
restante aumenta su cantidad ni umbral, así que sigue siendo seguro.
El número de hechizos no crece. Repetir el intercambio sobre los grupos
restantes demuestra el mínimo global.

Con ordenación O(n log n), tiempo O(L+n log n) incluyendo lectura, recorrido lineal y O(n) valores. Detalles de almacenamiento y biblioteca Java 8 abajo.

Ejemplo propio: fuerza 3 elimina dos unos y el 3, energía 3·3=9; fuerza 4 elimina dos cuatros,2·4=8. Los dos nueves costarían 18>12 y bloquean continuación. Cinco monedas necesitan dos hechizos: una sola vez costaría 5·4=20>12.

No dividir umbrales iguales ni saltar un grupo inferior inseguro.
La energía permite igualdad; contar todas las monedas destruidas a la vez.
Reiniciar solo tras contabilizar el lote previo no vacío. Un grupo inseguro
posterior no invalida el lote pendiente. Primero maximizar monedas, luego minimizar hechizos.

## Soluciones optimizadas

`1917_greedy_optimized.rs` mantiene el voraz por grupos con un vector u32 in situ, en lugar del u64 básico y su copia. Además usa entrada C (`#![no_main]`), C `getchar` y números decimales manuales vía `putchar`, evitando String completo y formato Rust. Volver al entorno C vacía su flujo. Productos en u64. Espacio total O(n), tiempo O(L+n log n) con L bytes. Tiempo empatado 0.031 s, memoria 240→64 KB.

Frente a `1917_greedy.rs`: tiempo 0.031 s → 0.031 s; memoria 240 KB → 64 KB.

No cambia el voraz por grupos: los valores iguales son inseparables y no se puede saltar el primer grupo inseguro. Java ordena el arreglo primitivo in situ con heapsort iterativo, evitando clases auxiliares, copias y memoria temporal. La entrada de bytes y salida ASCII acotadas sustituyen objetos de tokens y formato. Los productos de comprobación usan enteros anchos y la memoria auxiliar de ordenación es constante.

- `1917_greedy_optimized.java`: 0.109 s / 380 KB; base `1917_greedy.java`: 0.125 s / 648 KB; cambio respecto a la base: tiempo -12.8%, memoria -41.4%.

## Notas por lenguaje

Todas agrupan y empaquetan igual. Bases C++/Java clonan entrada antes de ordenar; Go ordena el slice original. Rust básico retiene String, vector u64 y copia; Python conserva tokens, enteros y copia ordenada: total O(L+n). C++ O(n), Go revisado O(n+B), B token numérico más largo. Java base O(n+B), B línea más larga; Integer.parseInt es decimal. La [nota de Arrays.sort(int[])](https://docs.oracle.com/javase/8/docs/api/java/util/Arrays.html#sort-int:A-) describe dual-pivot quicksort sin promesa incondicional O(n log n) peor caso: fila marca tiempo típico y cota cuadrática conservadora. Heapsort iterativo garantiza O(n log n), espacio de ordenación O(1), un array O(n), entrada 4096 bytes y salida 24 bytes. Dos respuestas≤1000 caben en 10 bytes. Rust compacto usa C y un vector u32; dígitos temporales 20. Productos≤10⁹ se amplían antes de multiplicar. Comprobar grupo imposible antes de nuevo lote y cerrar pendiente válido aunque siguiente sea imposible.

Go ahora usa texto y strconv.Atoi decimal explícito; fmt.Fscan entero infería octal con cero inicial. Se conserva algoritmo sencillo. Tabla #11291447 y métricas son Accepted histórico, revisión requiere Accepted nuevo. Otros seis fuentes y pares compilador/ID/tiempo/memoria intactos. Base preferida sigue sencilla; Java rápida cubierta por alternativa distinta, base lenta conservada.

[Política común](../../RATING_CRITERIA.md): top diez/top 15% todas;1–10 rivales exactos usan referencia y paso del juez. Excluir tiempos ajenos bajo 0.015 s; memoria propia estrictamente bajo 1024 KB solo tiempo. Sin primer puesto aparte, exención 30% ni rango automático vacío. C++ 42 actuales tras 14 exclusiones, tiempo 1/43 pasa. Java 43, rápida 7/44 pasa top diez y top 15% corte 7; base 26/44 falla pero queda didáctica. Rust sin actual recurre explícitamente a dos antiguos 1.25/1.45, ambas tiempo 2/3 pasan top diez ordinario. Todas estas fuentes bajo 1024 KB, solo tiempo.

Go ÚNICO exacto 1.14 #10228609,0.031 s/1132 KB, límites 0.046 s/1301.80 KB; histórico 0.031 s/1112 KB pasa ambas y revisión espera Accepted. Python SIETE exactosCPython 3.12 entre once actuales; TERCERO #10565033,0.093 s/832 KB, límite 0.109 s; propia 0.078 s/572 KB pasa solo tiempo. Rango descriptivo pequeño no sustituye referencia; Rust antiguo no es exacto 1.75. Son grupos guardados, no posiciones en vivo.

Pruebas independientes usan DP cuadrática de cada lote legal y priorizan máximo eliminado antes de mínimos hechizos. BFS separado de monedas originales etiquetadas prueba toda fuerza relevante en pequeño, sin asumir barrera ni voraz fuente.

## Soluciones

La tabla sencilla incluye las fuentes didácticas preferidas y las alternativas Accepted conservadas. Las notas identifican la base preferida de cada familia.

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1917_greedy.cpp](1917_greedy.cpp) | G++ 13.2 x64 | greedy | O(L+n log n) time; O(n) space | AC | 0.015 s | 416 KB | 11291446 |
| [1917_greedy.go](1917_greedy.go) | Go 1.14 x64 | greedy | O(L+n log n) time; O(n+B) space | AC | 0.031 s | 1136 KB | 11333974 |
| [1917_greedy.java](1917_greedy.java) | Java 1.8 | greedy | typical O(L+n log n), conservative O(L+n^2) upper; O(n+B) space | AC | 0.125 s | 648 KB | 11291452 |
| [1917_greedy.py](1917_greedy.py) | Python 3.12 x64 | greedy | O(L+n log n) time; O(L+n) space | AC | 0.078 s | 572 KB | 11291451 |
| [1917_greedy.rs](1917_greedy.rs) | Rust 1.75 x64 | greedy | O(L+n log n) time; O(L+n) space | AC | 0.031 s | 240 KB | 11291453 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1917_greedy_optimized.java](1917_greedy_optimized.java) | Java 1.8 | greedy | O(L+n log n) time; O(n) space | AC | 0.109 s | 380 KB | 11309400 |
| [1917_greedy_optimized.rs](1917_greedy_optimized.rs) | Rust 1.75 x64 | greedy | O(L+n log n) time; O(n) space | AC | 0.031 s | 64 KB | 11325551 |

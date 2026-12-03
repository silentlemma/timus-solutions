# 1617. Agrupar ruedas por diámetro

[Timus 1617](https://acm.timus.ru/problem.aspx?space=1&num=1617) · dificultad 65 · implementation

Problema original de Vladimir Yakovlev, del XII Campeonato de los Urales de Programación Competitiva, 29 de marzo de 2008.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Verificación actual del código fuente.** Las tablas actuales vinculan los archivos revisados con envíos Accepted cuyo código está verificado. Las notas anteriores sobre envíos pendientes o filas históricas describen el estado previo al reenvío; sus afirmaciones de espera de Accepted quedan sustituidas por esta verificación. El tiempo y la memoria de cada fila actual proceden de su único envío indicado. Las versiones sencillas separadas se conservan por claridad y no son objetivos de optimización.

## Tarea

Un depósito tiene n pares de ruedas (1 ≤ n ≤ 150), cada uno con un
diámetro entero de 600 a 700 mm. Un vagón de tranvía necesita cuatro
pares de ruedas del mismo diámetro. ¿Cuántos vagones se pueden equipar?

Límite de tiempo: 0,5 segundos. Límite de memoria: 64 MB.

## Entrada

La primera línea contiene n. Cada una de las n líneas siguientes contiene un diámetro.

## Salida

El número de vagones.

## Evaluación

Las pruebas del repositorio comparan exactamente los tokens de salida; los espacios entre tokens no son significativos.

## Ejemplos

### Ejemplo 1

Entrada:

```
12
600
700
600
650
700
600
650
700
600
700
650
650
```

Salida:

```
3
```

## Solución

Contamos los pares de cada diámetro. Un diámetro con c pares equipa
⌊c / 4⌋ vagones, y los diámetros no interactúan, así que la respuesta es
la suma sobre todos ellos. `O(n)`.

Detalles a tener en cuenta:

- los pares sobrantes de diámetros distintos no se pueden combinar
  (prueba 04);
- ocho pares de un mismo tamaño equipan dos vagones, no uno (prueba 03).

## Soluciones optimizadas

`1617_implementation_optimized.py` cuenta 101 frecuencias para 600..700 y suma floor(frequency/4). Lee binario y todos los tokens restantes tras n; una entrada válida contiene exactamente n diámetros. La lista retiene la entrada: O(I+101) espacio, I bytes de texto, sin lectura en flujo de espacio constante. La aritmética tarda O(n+101). os.write envía la respuesta corta completa directamente al fd 1 antes de os._exit(0). Evita stdout almacenado en búfer de Python, así que no hay un búfer Python de salida que vaciar; después omite la limpieza del intérprete en el proceso independiente del juez. No cambia el agrupamiento ni garantiza mejoras portables. Se conserva Counter didáctico.

`1617_implementation_optimized.java` guarda un byte de resto módulo cuatro por diámetro. Al llegar a cuatro cuenta un vagón y reinicia; entre lecturas cada resto está en 0..3 y cabe en byte con signo, sin suma final de frecuencias. Lee los n campos antes de escribir y puede reutilizar el array de 256 bytes de entrada sin destruir valores necesarios. El escritor genérico reserva 12 bytes por entero y solo invierte los dígitos nuevos; la magnitud long también maneja el int mínimo con signo. La respuesta real está en 0..37. Los grupos usan 101 bytes más E/S fija, con O(n) aritmética y O(I) texto.

Los dos fuentes optimizados actuales solo añaden comentarios explicativos en inglés; las sentencias ejecutables no cambian. Sus bytes finales exactos esperan nuevos Accepted. Los pares intactos de la tabla son medidas históricas de los archivos anteriores sin esos comentarios, no evidencia de la revisión: Python 3.12 #11327789, 0.062 s / 660 KB; Java 1.8 #11327764, 0.078 s / 368 KB. Puestos archivados del 2026-11-20, tiempo/memoria: Python 1/104 y 90/104; Java 1/221 y 6/221. Ambos envíos históricos cumplen la política temporal común por usar menos de 1024 KB; no hay objetivo separado de primer puesto en ambas ni asterisco actual en esas filas.

Envíos optimizados distintos aún anteriores conservan sus pares: Python #11325072, 0.125 s / 244 KB; Java #11303764, 0.109 s / 336 KB. Python didáctico #11288343 mide 0.093 s / 368 KB y Java didáctico #11288344 mide 0.140 s / 1680 KB. Son medidas de envíos separados; no se mezclan ni se asignan a revisiones de comentarios. Fuentes didácticos y metadatos de tablas se conservan.

## Notas por lenguaje

C++/Go/Java didácticos usan 701 contadores enteros indexados por diámetro 0..700, no 101 casillas con desplazamiento. El dominio fijo da O(701) espacio numérico y añade O(701) inicialización/suma a n entradas. Python didáctico usa Counter con U≤min(n,101) claves, todos los tokens y un slice temporal de n tokens: O(I+U) espacio. Rust didáctico conserva el String completo y 701 contadores usize: O(I+701). Los objetos de Scanner, búferes y entorno se cuentan aparte del estado de grupos. Python optimizado mantiene split completo y 101 frecuencias, O(I+101); Java optimizado usa 101 restos byte y un array compartido de 256 bytes. La respuesta máxima es floor(150/4)=37.

Rige la [política común](../../RATING_CRITERIA.md) para todos: primeros 10 o 15% en métricas aplicables, referencia de muestra pequeña y tolerancia de un tick; memoria estrictamente menor que 1024 KB implica solo tiempo. C++, Go y Rust didácticos ya cumplen. Los Accepted históricos de Java/Python optimizados cumplen el umbral numérico, pero los comentarios revisados necesitan Accepted de bytes exactos antes de recuperar cobertura verificada. Las versiones didácticas se conservan por corrección y claridad. La nota histórica del 18 de noviembre de 2026 no fija puestos nuevos: tiempos propios bajo 0.015 s se elevan a ese valor y los rivales bajo 0.015 s se excluyen. No rige admisión separada por mejora del 30%.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1617_implementation.cpp](1617_implementation.cpp) | G++ 13.2 x64 | implementation | O(n) | AC | 0.015 s | 128 KB | 11288341 |
| [1617_implementation.go](1617_implementation.go) | Go 1.14 x64 | implementation | O(n) | AC | 0.015 s | 1092 KB | 11288342 |
| [1617_implementation.java](1617_implementation.java) | Java 1.8 | implementation | O(n) | AC | 0.140 s | 1680 KB | 11288344 |
| [1617_implementation.py](1617_implementation.py) | Python 3.12 x64 | implementation | O(n) | AC | 0.093 s | 368 KB | 11288343 |
| [1617_implementation.rs](1617_implementation.rs) | Rust 1.75 x64 | implementation | O(n) | AC | 0.015 s | 240 KB | 11303771 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1617_implementation_optimized.java](1617_implementation_optimized.java) | Java 1.8 | implementation | O(N) time; 101 byte remainders | AC | 0.078 s | 336 KB | 11333996 |
| [1617_implementation_optimized.py](1617_implementation_optimized.py) | Python 3.12 x64 | implementation | O(N+101) time; O(I+101) storage | AC | 0.062 s | 724 KB | 11333475 |

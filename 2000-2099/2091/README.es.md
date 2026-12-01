# 2091. Dos asignaturas que reparten los planes de forma más pareja

[Timus 2091](https://acm.timus.ru/problem.aspx?space=1&num=2091) · dificultad 271 · bitmask, bruteforce

Problema original de Dmitry Ivankov, del Concurso Individual Abierto de la UrFU 2014.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Una tabla n × m dice cuáles de m asignaturas incluye cada uno de n
planes de estudio. Elegir dos asignaturas distintas A y B; reparten los
planes en cuatro grupos: con ambas, solo con A, solo con B y con
ninguna. Hacer el grupo mayor lo más pequeño posible e imprimir su
tamaño y las dos asignaturas. Se acepta cualquier pareja óptima. Los
límites son 1 segundo y 64 MB.

## Entrada

n y m, 4 ≤ n, m ≤ 100, y después las n filas de m ceros y unos.

## Salida

En la primera línea imprimir el mínimo tamaño posible del grupo mayor. En la segunda, dos números DISTINTOS A y B en 1..m, usando los índices originales de columna desde 1. Se admite cualquier pareja óptima en cualquier orden.

## Evaluación

El checker local lee tres enteros formados por dígitos y separados por blanco: tamaño y dos índices distintos de 1..m. Compara el tamaño con el PRIMER token esperado y recorre las filas para verificar que la pareja alcanza ese tamaño. No busca el óptimo por sí mismo: el valor esperado es una premisa fiable. Admite cualquier pareja óptima, orden y separación blanca; rechaza signos, tokens extra, índices inválidos o tamaño distinto. Los recuentos siguientes son informes históricos de los archivos nombrados, no nueva evidencia de todas las revisiones actuales.

- `2091_bitmask.cpp` (G++ 13.2 x64): 13 pruebas del repositorio.

- `2091_bitmask.go` (Go 1.14 x64): 13 pruebas del repositorio.

- `2091_bitmask.java` (Java 1.8): 13 pruebas del repositorio.

- `2091_bitmask.py` (Python 3.12 x64): 13 pruebas del repositorio.

- `2091_bitmask.rs` (Rust 1.75 x64): 13 pruebas del repositorio.

## Ejemplos

### Ejemplo 1

Entrada:

```
9 5
0 0 0 0 0
0 0 0 0 0
0 0 0 0 0
0 0 0 0 1
0 0 0 0 1
0 1 0 0 0
0 1 0 0 0
0 1 0 0 1
0 1 0 0 1
```

Salida:

```
3
2 5
```

## Solución

Hay menos de 5000 parejas de asignaturas, y los grupos de una pareja se
cuentan en una pasada por los planes, con número de grupo 2·[A] + [B].
Probar todas las parejas cuesta O(m² n), medio millón de pasos.

En el ejemplo propio, cursos 2 y 5 dan ambas={8,9}, solo 2={6,7}, solo 5={4,5}, ninguna={1,2,3}. Máximo 3=ceil(9/4), por tanto óptimo. Las otras columnas son constantes; las filas repetidas siguen contando como planes diferentes.

I denota bytes de entrada, n,m≤100. Todas las bases guardan nmvalores: tiempoO(I+nm²), espacioO(nm), más entradaO(I) en Python/Rust. Versiones nativas rápidas leen una vez y prueban hasta 4950 parejas con dos intersecciones/popcounts de 64 bits: tiempoO(I+nm+m²). Máscaras Python de hasta 100 bits permiten el mismo tiempo bajo el límite real. C++/Go/Java antiguo rápidos guardan estado numéricoO(m) y búferes fijos; Python/Rust además entradaO(I). Java nuevo reserva además cabezas de cubetasO(n), espacio totalO(m+n), no soloO(m). La cota por columna ceil(max(c,n−c)/2) vale porque cada lado se divide en máximo dos grupos; ordenar cotas ascendentes permite descartar solo parejas que no mejoran el mejor.

## Soluciones optimizadas

`2091_bitmask_optimized.java`. Conserva dos máscaras long por columna para N≤100 y popcounts exactos de cuatro grupos. Columna con c unos impone cota ceil(max(c,N−c)/2) a cada pareja que la contiene. Ordenación estable por cubetas permite detener cuando la cota no mejora el mejor. Mantiene salida óptima ceil(N/4) e índices originales. Peor caso O(NM+M²), O(M+N) palabras; poda sin prometer menor cota asintótica.

Fuente exacto: Java 1.8 Accepted #11327755: 0.078 s / 468 KB. Puestos guardados del grupo de compilador del 2026-11-20, tiempo y luego memoria: 1/43; 1/43. Admisión estricta usa solo tiempo bajo 1024 KB: diez primeros o 15% superior, empates comparten puesto y corte se redondea arriba. Ambas son primeras, sin asterisco. La variante anterior conservada tiene su par propio #11308008 (Java 1.8): 0.125 s / 400 KB; no mezclar métricas ni runtimes. Bases didácticas intactas.

- `2091_bitmask_optimized.java`: 0.078 s / 468 KB; base didáctica conservada `2091_bruteforce.java` (Java 1.8): 0.125 s / 5664 KB.

Se conserva enumerar cada pareja y programa. Las variantes bitmask codifican los programas por curso. Con totales ca,cb e intersección t, los cuatro grupos son t,ca-t,cb-t,N-ca-cb+t. Intersección y popcount sustituyen recorrer N programas por pareja. Se prueban cursos distintos minimizando el grupo máximo; ceil(N/4) es cota inferior universal y permite salida óptima al alcanzarla. Filas de programas repetidas conservan bits separados y su multiplicidad. Para N<=100, cada curso nativo usa dos palabras64bits; Python, enteros grandes. Máscaras de pertenencia: O(M ceil(N/W))palabras; Java nuevo añade O(N)cabezas de cubetas. Python/Rust conservan O(I)bytes de entrada, O(NM)con separación canónica. Tiempo O(NM+M² ceil(N/W)), con máximo dos palabras nativas reales. Se acepta cualquier pareja óptima.

- `2091_bitmask.cpp`: 0.015 s / 112 KB; base `2091_bruteforce.cpp`: 0.015 s / 228 KB; cambio respecto a la base: tiempo -0.0%, memoria -50.9%.
- `2091_bitmask.go`: 0.015 s / 304 KB; base `2091_bruteforce.go`: 0.031 s / 1200 KB; cambio respecto a la base: tiempo -51.6%, memoria -74.7%.
- `2091_bitmask.java`: 0.125 s / 400 KB; base `2091_bruteforce.java`: 0.125 s / 5664 KB; cambio respecto a la base: tiempo -0.0%, memoria -92.9%.
- `2091_bitmask.py`: 0.078 s / 592 KB; base `2091_bruteforce.py`: 0.125 s / 676 KB; cambio respecto a la base: tiempo -37.6%, memoria -12.4%.
- `2091_bitmask.rs`: 0.015 s / 220 KB; base `2091_bruteforce.rs`: 0.015 s / 464 KB; cambio respecto a la base: tiempo -0.0%, memoria -52.6%.

## Notas por lenguaje

Los [criterios comunes](../../RATING_CRITERIA.md) se aplican a TODAS las familias: top 10 o top 15% ordinario; con 1–10 rivales del compilador exacto lo reemplaza referencia primera/segunda/tercera, margen 15% y tolerancia mínima de un tic temporal. Nuestra memoria<1024 KB exime memoria; en otro caso ambas métricas. Excluir nuestro autor y tiempos externos<0.015 s ANTES de elegir cohorte; elevar nuestros menores tiempos a ese suelo. NO hay corte deID ni límite 1000 filas de memoria. Sin rivales, evidencia numérica desconocida requiere aprobación algorítmica explícita y vinculada. Caché actual: C++ ambas tiempo 1/57 (memoria rápida 1/57,base 4/57), pasan solo tiempo; Go tiene 3 rivales EXACTOS, tercero#10231443 a 0.046 s/1624 KB, límites 0.062 s/1867.60 KB, base 0.031 s/1200 KB pasa AMBAS y rápida 0.015 s/304 KB solo tiempo. Java nuevo#11327755 tiempo 1/43 pasa; antiguo#11308008 tiempo 28/43 pese a 400 KB es incumplimiento CONOCIDO y conserva asterisco. Base Java 0.125 s/5664 KB se conserva por corrección. Python tiene 10 rivales CPython EXACTOS; tercero#11186416 a 0.140 s/832 KB, límite 0.1610 s: base 0.125 s/676 KB y rápida 0.078 s/592 KB pasan solo tiempo. Rust tiene 1 rival EXACTO#11251278 a 0.031 s/320 KB, límite 0.046 s: ambas 0.015 s pasan solo tiempo. CPython/PyPy son intérpretes exactos distintos.

SOLO perfil histórico, 1–2 noviembre 2026: los dos párrafos y cinco puntos siguientes conservan los ANTIGUOS filtros de primer puesto, corteID y límite de filas, junto con sus rangos. NO determinan admisión, cohortes, archivos de cobertura o asteriscos actuales. Java actual queda cubierto por `2091_bitmask_optimized.java`, no el archivo antiguo marcado. Pares de mediciones siguen vinculados a sus propios Accepted; ahorrar memoria o un tic no demuestra aceleración reproducible.

Instantáneas guardadas: 1–2 de noviembre de 2026. C++ exige el 15% superior o los primeros 10 puestos en ambas métricas; las otras familias exigen el primer puesto en ambas. Los empates comparten puesto. Las muestras vacías solo acreditan cobertura formal.

Se usa el perfil guardado de compiladores actuales, sin nuestro autor ni registros antiguos inferiores a 0,015 s; salvo C++, se exige ID de envío ≥10770000. La memoria de C++ se compara con las primeras 1000 filas admisibles. Los tiempos propios inferiores a 0,015 s se consideran 0,015 s. El corte por ID es una regla fija, no un filtro exacto de fechas.

- C++: base didáctica preferida `2091_bruteforce.cpp`; fuente que cubre `2091_bitmask.cpp`; puestos tiempo/memoria 1/1, registros de otros autores 56/56.

- Go: base didáctica preferida `2091_bruteforce.go`; fuente que cubre `2091_bitmask.go`; puestos tiempo/memoria 1/1, registros de otros autores 1/1.

- Java: base didáctica preferida `2091_bruteforce.java`; fuente que cubre `2091_bitmask.java`; puestos tiempo/memoria 2/1, registros de otros autores 3/3.

- Python/PyPy: base didáctica preferida `2091_bruteforce.py`; fuente que cubre `2091_bitmask.py`; puestos tiempo/memoria 1/1, registros de otros autores 12/12.

- Rust: base didáctica preferida `2091_bruteforce.rs`; fuente que cubre `2091_bitmask.rs`; puestos tiempo/memoria 1/1, registros de otros autores 1/1.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2091_bruteforce.cpp](2091_bruteforce.cpp) | G++ 13.2 x64 | bruteforce | O(I+nm²) time; O(nm) space | AC | 0.015 s | 228 KB | 11308118 |
| [2091_bruteforce.go](2091_bruteforce.go) | Go 1.14 x64 | bruteforce | O(I+nm²) time; O(nm) space | AC | 0.031 s | 1200 KB | 11294643 |
| [2091_bruteforce.java](2091_bruteforce.java) | Java 1.8 | bruteforce | O(I+nm²) time; O(nm) space | AC | 0.125 s | 5664 KB | 11308125 |
| [2091_bruteforce.py](2091_bruteforce.py) | Python 3.12 x64 | bruteforce | O(I+nm²) time; O(I+nm) space | AC | 0.125 s | 676 KB | 11308827 |
| [2091_bruteforce.rs](2091_bruteforce.rs) | Rust 1.75 x64 | bruteforce | O(I+nm²) time; O(I+nm) space | AC | 0.015 s | 464 KB | 11308829 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2091_bitmask.cpp](2091_bitmask.cpp) | G++ 13.2 x64 | bitmask | O(I+nm+m²) time; O(m) words for n≤100 | AC | 0.015 s | 112 KB | 11308002 |
| [2091_bitmask.go](2091_bitmask.go) | Go 1.14 x64 | bitmask | O(I+nm+m²) time; O(m) words for n≤100 | AC | 0.015 s | 304 KB | 11309740 |
| [2091_bitmask.java](2091_bitmask.java) \* | Java 1.8 | bitmask | O(I+nm+m²) time; O(m) words for n≤100 | AC | 0.125 s | 400 KB | 11308008 |
| [2091_bitmask_optimized.java](2091_bitmask_optimized.java) | Java 1.8 | bitmask | O(I+nm+m²) time; O(m+n) space | AC | 0.078 s | 468 KB | 11327755 |
| [2091_bitmask.py](2091_bitmask.py) | Python 3.12 x64 | bitmask | O(I+nm+m²) time; O(I+m) space for n≤100 | AC | 0.078 s | 592 KB | 11308000 |
| [2091_bitmask.rs](2091_bitmask.rs) | Rust 1.75 x64 | bitmask | O(I+nm+m²) time; O(I+m) space for n≤100 | AC | 0.015 s | 220 KB | 11308009 |

\* Accepted; aún no se alcanza la meta de clasificación. Esta versión admite más optimización.

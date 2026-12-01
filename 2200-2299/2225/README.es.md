# 2225. Menos golpes de un martillo que cubre dos clavos

[Timus 2225](https://acm.timus.ru/problem.aspx?space=1&num=2225) · dificultad 422 · dsu, sorting

Problema original de Vadim Barinov, del Campeonato de los Urales 2025.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Verificación actual del código fuente.** Las tablas actuales vinculan los archivos revisados con envíos Accepted cuyo código está verificado. Las notas anteriores sobre envíos pendientes o filas históricas describen el estado previo al reenvío; sus afirmaciones de espera de Accepted quedan sustituidas por esta verificación. El tiempo y la memoria de cada fila actual proceden de su único envío indicado. Las versiones sencillas separadas se conservan por claridad y no son objetivos de optimización.

## Tarea

N clavos sobresalen lᵢ centímetros. Un golpe cae sobre dos clavos
vecinos: el más alto baja 1, o ambos si están igual de altos. Hallar el
menor número de golpes para clavarlos todos. Los límites son 1 segundo y
256 MB.

## Entrada

Dos líneas:N,2≤N≤100000,y exactamenteNenteros positivosl₁…l_N,1≤lᵢ≤1000000000. Golpe siempre sobre par adyacente de fila fija:mayor positivo baja1,o ambos positivos iguales. Clavo terminado permanece0 y sirve como vecino menor;golpear dos ceros no ayuda.

## Salida

El menor número de golpes.

## Evaluación

Manifiesto exact:run_tests.py compara cadenas completas tras rstrip() en ambas. Solo blancos finales ignorados,no iniciales,ceros iniciales,signo más,decimales ni tokens extra. Imprimir mínimo único entero64bits.

## Ejemplos

### Ejemplo 1

Entrada:

```
2
7 2
```

Salida:

```
7
```

### Ejemplo 2

Entrada:

```
3
4 4 4
```

Salida:

```
8
```

## Solución

Se miran los clavos nivel por nivel, desde arriba. En el nivel h los
clavos de altura al menos h forman rachas maximales de vecinos. Un golpe
baja a lo sumo dos clavos, y solo dos clavos de la misma altura que
están juntos, así que una racha de k clavos en ese nivel necesita
⌈k / 2⌉ golpes, y clavar las rachas nivel a nivel desde arriba alcanza
exactamente esa cuenta. La respuesta es la suma de ⌈k / 2⌉ sobre todas
las rachas de todos los niveles, lo que también confirma una fuerza
bruta en casos pequeños.

Hay hasta 10⁹ niveles, pero las rachas solo cambian en las alturas de
los clavos. Se procesan los clavos del más alto hacia abajo y se une
cada uno con los vecinos ya procesados en una unión de conjuntos
disjuntos. Un clavo nuevo es una racha de longitud 1, que suma 1 en cada
nivel hasta su altura, así que suma su altura. Unir dos rachas cambia
⌈a / 2⌉ + ⌈b / 2⌉ por ⌈(a + b) / 2⌉, uno menos exactamente cuando ambas
longitudes son impares, y la racha unida dura en todos los niveles hasta
la altura actual, así que esa unión resta la altura actual.

Cinco bases usan división de caminos/union por tamaño. Grafo línea sin ciclos:dos vecinos activos del nuevo clavo son componentes distintos. Empates de altura en cualquier orden,fronteras intermedias de desnivel0se cancelan. O(N)find/union,O(N α(N))amortizado después de ordenar.

Ibytes entrada,S(N)coste de ordenar:completoO(I+S(N)+N α(N));con ordenación garantizadaO(N log N),O(I+N log N). C++/Go/Rust/Python usan ordenación habitual. Java8Arrays.sort(long[])híbrido quicksort doble pivote/merge:O(N log N)usual no garantía peor caso,cota conservadoraO(N²). Particularidad de biblioteca,no cambioDSU;[implementaciónOpenJDK8](https://raw.githubusercontent.com/openjdk/jdk8u/master/jdk/src/share/classes/java/util/DualPivotQuicksort.java).

Alturas/orden/padres/tamañosO(N). C++cuatro vectoresint,Go cuatro slicesintmáquina64en x64aceptado. Java unlongheight*N+index más dosarreglosint;división/restoNrecuperan campos,valor<10^14+100000<2^63. Rust String completo/alturasi64/arreglosusize;Python lista de todos enteros,slicealturas,índices ordenados,parent,size:O(I+N). OtrosO(N)+lectores acotados;espacio/recursión de ordenación≤O(N).

Golpear cada clavo aparte darespuesta≤Σlᵢ≤10^14,suma de capas no negativa. Alturas≤10⁹/anchos≤100000caben32bits,productos/respuesta64. Ejemplo propio7,2:cinco golpes igualan,dos compartidos terminan,7. Tres4necesitan dos por capa,8. Entradas originales reemplazadas,salidas conservadas.

## Soluciones optimizadas

Go calcula misma suma con pila monótona,sin ordenar/DSU. Entrada altura/ancho izquierdo acumulado;al llegarh≤cima,desapilar/acumularspan;altura taporta(t−max(h,cima_restante))·ceil(span/2),niveles donde componente completo tiene spanclavos. Iguales desnivel0,centinela0final vacía. Cada clavo entra/sale una vez,O(I+N). Go real tiene arregloFIJO100000paresuint32,800000bytes de datos sin dependerN;syscall.Read256bytes/salida20bytes. Espacio asignadoO(MAX_N),entradas usadasO(N). ReintentaEINTR/writeAllmaneja escrituras parciales;diferencia no negativa antes de restauint32.

Python optimizado usa mismo árbol cartesiano mínimo implícito conDOSlistas dinámicaslevels/sizes. Al sacar suma tamaño guardado+right_size,parentmax(altura_nueva,cima_restante);vaciado explícito final en vez de centinela. Cada valor entra/sale una vez,O(I+N),pilaO(N)+os.read4096bytes/tokenparcial≤10dígitos. Programa independiente vacía stdout Y stderr antes deos._exit(0),respuesta completa ya escrita,omite solo limpieza. Cinco basesDSU intactas.

Pares intactos:Pythonopt#11328777(CPython3.12)0.187s/3924KB frente base#11295847(PyPy3.10)0.359s/19808KB,diferentes intérpretes,no razón controlada de aceleración. Gopila#11314953 0.031s/1136KB frenteDSU#11295845 0.125s/5764KB. Cada par unido a su fuente intacta.

## Notas por lenguaje

**Procedencia.** Solo puntuación/mayúscula en comentario matemáticoPythonopt,cambiando punto para evitar falso aviso estructural de código comentado. Tres líneas explicativas preservadas,AST ejecutable idéntico. FilaHISTÓRICA Accepted#11328777,0.187s/3924KB ANTES del cambio;bytes actuales esperan nuevo Accepted exacto,sin recibo nuevo heredado. Otras seis fuentes/cinco bases/pares intactos.

[Criterios comunes](../../RATING_CRITERIA.md):top10 O top15%,empates/porcentaje arriba;1–10rivales compiladorEXACTO sustituyen puestos por referencia primera/segunda/tercera,15% y mínimo un tick mostrado. Memoria nuestra<1024KBomitida,si no AMBAS. Excluir autor propio/tiempos ajenos<0.015s antes de cohorte;suelo solo nuestros menores. Sin objetivo separado por lenguaje/primer puesto/ganancia30%/admisión sin rivales.

C++base1788KB AMBAS tiempo2/54/memoria8/54. Java TRESexactos1.8,TERCERO#11171474 límites0.25070s/9029.80KB,base0.14s/2776KB AMBAS. Rust TRESexactos1.75,TERCERO#11143513 límites0.1610s/14227.80KB,base0.062s/4660KB AMBAS. PYTHONBASE NO CUMPLE:CUATROexactosPyPy3.10,TERCERO#11313730 límites0.23345s/17420.20KB,0.359s/19808KB fallaAMBAS. OptimizadoCPython17exactos3.12(más4PyPyactuales),ordinario tiempo4/22/memoria1/22top10. Solo basesC++/Java/Rust cubren directamente rápido;Python requiere distinto optimizado,sin copias idénticas.

GoCEROajenos todas versiones del caché completo,numéricoDESCONOCIDO. Gopila#11314953intacto tiene revalidación cualitativa individual independiente frente aC++DSU#11295843intacto bajo contrato completo. Registro anterior por modelo preservado literalmente como evidencia histórica. EstrellaGo retenida,nota ahoraDESCONOCIDO,no fallo conocido. BasesC++/Go/Java lectores acotados(JavaBufferedInputStream8192bytes),Rust/Pythontoda entrada. Cuatro bases son archivosAcceptedverificados;Java/Gopila/Pythonopt recibos exactos,no nuevos envíos inventados.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2225_dsu_sorting.cpp](2225_dsu_sorting.cpp) | G++ 13.2 x64 | dsu, sorting | O(I+N log N) | AC | 0.031 s | 1788 KB | 11295843 |
| [2225_dsu_sorting.go](2225_dsu_sorting.go) | Go 1.14 x64 | dsu, sorting | O(I+N log N) | AC | 0.125 s | 5764 KB | 11295845 |
| [2225_dsu_sorting.java](2225_dsu_sorting.java) | Java 1.8 | dsu, sorting | O(I+N²) worst case | AC | 0.14 s | 2776 KB | 11328353 |
| [2225_dsu_sorting.py](2225_dsu_sorting.py) | PyPy 3.10 x64 | dsu, sorting | O(I+N log N) | AC | 0.359 s | 19808 KB | 11295847 |
| [2225_dsu_sorting.rs](2225_dsu_sorting.rs) | Rust 1.75 x64 | dsu, sorting | O(I+N log N) | AC | 0.062 s | 4660 KB | 11295852 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2225_trees.go](2225_trees.go) \* | Go 1.14 x64 | trees | O(I+N) | AC | 0.031 s | 1136 KB | 11314953 |
| [2225_greedy_trees_optimized.py](2225_greedy_trees_optimized.py) | Python 3.12 x64 | greedy, trees | O(I+N) | AC | 0.203 s | 3784 KB | 11333497 |

\* GoAccepted,clasificación numérica desconocida por ausencia de rivales en caché familiar completo. Marcador existente retenido;revisión cualitativa vinculada a fuente separada de puesto numérico.

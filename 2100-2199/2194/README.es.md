# 2194. Menos turnos en un tablero de serpientes donde un seis vuelve a tirar

[Timus 2194](https://acm.timus.ru/problem.aspx?space=1&num=2194) · dificultad 495 · bfs

Problema original de Vadim Barinov, de la clasificatoria del Campeonato Regional de los Urales ICPC 2023.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Ficha inicia en1 de N casillas numeradas de izquierda a derecha. Dado de SEIS caras,k∈{1,2,3,4,5,6}, destino min(i+k,N), rebasar también llega aN.1 yN VACÍAS;pᵢ=0 significa vacía intermedia,pᵢ>0 teletransporta a i−pᵢ. Seguir TODA cadena hasta vacío; después seis permite tirar en MISMO turno,1…5 lo terminan. Llegar aN gana inmediatamente,sin cobrar turno posterior. Mínimo de turnos entre secuencias favorables,o−1 si ninguna gana. Terminar voluntariamente racha de seis no mejora mínimo. Límites1segundo,256MB.

## Entrada

Dos líneas: enteroN,2≤N≤200000,luego exactamenteN−2 enteros p₂…p_{N−1},0≤pᵢ<i. ConN=2 segunda línea sin números. Extremos implícitos p₁=pN=0. Teletransporte positivo baja estrictamente,la cadena termina; entre tiradas puede haber ciclos.

## Salida

El menor número de turnos, o −1.

## Evaluación

Manifiesto exact. run_tests.py compara salida completa tras rstrip() en ambas,ignora blancos finales,no iniciales,ceros iniciales,signo más,decimales ni tokens extra. Imprimir mínimo único de turnos,o−1.

## Ejemplos

### Ejemplo 1

Entrada:

```
9
1 2 3 4 5 6 7
```

Salida:

```
-1
```

### Ejemplo 2

Entrada:

```
8
0 0 0 0 0 0
```

Salida:

```
1
```

### Ejemplo 3

Entrada:

```
9
0 2 3 4 5 6 0
```

Salida:

```
2
```

## Solución

Precalcular land[i] de izquierda a derecha:i si pᵢ=0,si no land[i−pᵢ]. Índice menor y≥1 colapsa toda cadena sin recursión ni deslizamiento cuadrático repetido. land[1]=1,land[N]=N.

Vértice es casilla vacía antes de tirar,turns[1]=1 cuenta turnos empezados. Para cara1…6 resolver land[min(cell+face,N)]. SiN,registrar turno ACTUAL:última tirada no-seis no cobra otro turno tras ganar. Si no,seis peso0,1…5 peso1 para próxima tirada.0–1 BFS pone mejoras0 al frente y1 al fondo,guarda mejor victoria y poda etiquetas que no mejoran;mejoras estrictas evitan ciclos infinitos de seis. Turnos mínimos no equivale a tiradas mínimas.

HastaN posiciones,seis aristas por posición,E≤6N.0–1 BFS estándar O(N+E)=O(N) tiempo/registros de cola,incluidos duplicados obsoletos de relajación que no mejoran etiquetas mínimas ya examinadas. jump/land/turns O(N). C++ tres vectoresint+deque;Go tres slicesint(64bits en x64 aceptado),pila frontal/cola posterior que conserva prefijo consumido,aúnO(N). Java tres arreglosint+ArrayDeque deInteger boxed. Python entrada completa/listas/deque,RustString completo/tres vectoresusize/deque. ConI bytes entrada,tiempo O(I+N),espacioC++/Go/Java O(N)+lectores acotados,Python/Rust O(I+N). Seis caras no implica memoria constante.

Ejemplos propios:primeroN=9,todas intermedias vuelven directo a1,imposible−1. SegundoN=8 sin teletransportes,6 luego1 gana en un turno. TerceroN=9,solo2 y8 vacías intermedias;seis desde1 vuelve por7 a1. Primero1 llega a2 y termina turno1,luego6 a8 y1 gana en turno2. No se llega a2 en turno1 sin terminarlo.

## Soluciones optimizadas

C++ optimizado calcula land al leer pᵢ,sin jump. Cola uint32 solo crece,por capas[first,end):primero cerrar TODOS caminos gratuitos de seis,añadiendo gratis amplía end dentro del mismo bucle;solo después explorar1…5 para próxima capa. Un visited global basta:primera visita tiene mínimo turno. Semillas actuales ya marcadas se expanden todas;casilla vieja ya expuso gratis/pagado no más tarde. Marcar pagados antes de completar cierre gratis no justificaría argumento.

Si cell+6≥N,seis gana en turno actual;cualquier cara menor ganadora implica eso. Si falso,todos índices menores son<N y dentro de land. N+1 uint32 land y reservaN uint32 cola O(N) bytes,mapa floor(N/64)+1 palabrasuint64 cubre extremos,entrada4096 bytes. Cada no-terminal entra una vez,tiempo O(I+6N)=O(I+N),espacioO(N). ConN≤200000,cell+6 y turnos caben enteros nativos.

Cinco bases/comentarios intactos. ParesC++ base#11328352 0.14s/2740KB,optimizado#11315428 0.015s/1196KB. Medidas no prueban proporción portable. BasesGo/Java/Python/Rust cubren conjunto rápido,sin copias idénticas.

## Notas por lenguaje

[Criterios compartidos](../../RATING_CRITERIA.md):top10 O top15%,empates y porcentaje arriba.1–10 rivales del compiladorEXACTO sustituyen puestos con referencia primera/segunda/tercera,15% y mínimo un tick mostrado. Memoria propia<1024KB omitida;si no,AMBAS. Excluir autor propio/tiempos ajenos<0.015s antes de cohorte;suelo solo a nuestros tiempos menores. Sin primer puesto,mejora30% ni admisión sin rivales.

Go DOS exactos1.14,SEGUNDO#11208308 0.171s/15132KB,límites0.19665s/17401.80KB:nuestro0.156s/8952KB cumple AMBAS. Java CUATRO exactos1.8,TERCERO#11170928 0.203s/13948KB,límites0.23345s/16040.20KB:0.171s/6876KB cumple AMBAS. Rust DOS exactos1.75,SEGUNDO#10982993 0.062s/11200KB,límites0.078s/12880.00KB:0.062s/7856KB cumple AMBAS. Son comparaciones pequeñas,no puestos ordinarios. Python26 exactosCPython3.12(otros5PyPy actuales),tiempo7/32 y memoria4/32 cumplen top10;corte top15% es5. CPython0.296s/21880KB cumple.

Tres estrellasGo/Java/Python obsoletas se eliminan de cuatro tablas:fuentes actuales verificados cumplen criterio,sin excepción cualitativa. C++ optimizado1196KB exige AMBAS y cumple tiempo1/70/memoria2/70;base2740KB falla tiempo40/70/memoria13/70,queda didáctica. Go mantiene vínculo de archivoAccepted verificado,otros cinco archivos recibos exactos;ninguno se presenta como nuevo envío. IDs/compiladores/pares tiempo-memoria/bases intactos. Es caché,no clasificación viva;registro manual intacto.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2194_bfs.cpp](2194_bfs.cpp) | G++ 13.2 x64 | bfs | O(I+N) | AC | 0.14 s | 2740 KB | 11328352 |
| [2194_bfs.go](2194_bfs.go) | Go 1.14 x64 | bfs | O(I+N) | AC | 0.156 s | 8952 KB | 11295296 |
| [2194_bfs.java](2194_bfs.java) | Java 1.8 | bfs | O(I+N) | AC | 0.171 s | 6876 KB | 11328354 |
| [2194_bfs.py](2194_bfs.py) | Python 3.12 x64 | bfs | O(I+N) | AC | 0.296 s | 21880 KB | 11328355 |
| [2194_bfs.rs](2194_bfs.rs) | Rust 1.75 x64 | bfs | O(I+N) | AC | 0.062 s | 7856 KB | 11328356 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2194_bfs_optimized.cpp](2194_bfs_optimized.cpp) | G++ 13.2 x64 | bfs | O(I+N) | AC | 0.015 s | 1196 KB | 11315428 |

# 2113. Menor altura de salto para escapar de una inundación

[Timus 2113](https://acm.timus.ru/problem.aspx?space=1&num=2113) · dificultad 432 · bfs, binary_search

Problema original de Anton Lipin, de la Olimpiada Académica Universitaria Escolar de Informática 2019.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Verificación actual del código fuente.** Las tablas actuales vinculan los archivos revisados con envíos Accepted cuyo código está verificado. Las notas anteriores sobre envíos pendientes o filas históricas describen el estado previo al reenvío; sus afirmaciones de espera de Accepted quedan sustituidas por esta verificación. El tiempo y la memoria de cada fila actual proceden de su único envío indicado. Las versiones sencillas separadas se conservan por claridad y no son objetivos de optimización.

## Tarea

Liebre y agua empiezan en casillas distintas de cuadrícula n×m. Alternan, liebre primero:puede esperar o ir a vecina lateral como máximo J más alta; bajada sin límite. Cada turno de agua inunda SIMULTÁNEAMENTE casillas con vecina lateral previamente inundada al menos igual de alta; lo inundado permanece. Ninguno sale del campo. Hallar mínimo entero no negativo J para sobrevivir siempre, o−1. Límites 2 segundos,256 MB.

## Entrada

Primera línea enteros n,m,1≤n,m≤100,n·m≠1. Siguientes n líneas exactamente m alturas enteras hᵢⱼ por línea separadas por espacios,0≤hᵢⱼ≤100000. Siguiente r₁,c₁:fila y columna inicial de liebre; última r₂,c₂:agua. Ambos 1≤r≤n,1≤c≤m y casillas distintas. Filas 1..n ARRIBA ABAJO,columnas 1..m IZQUIERDA DERECHA.

## Salida

La menor J, o −1.

## Evaluación

Comparación local exacta: run_tests.same compara textos COMPLETOS tras rstrip(). Solo blanco al final de toda salida se ignora. Espacios iniciales/interiores,respuestas extra,signo más,ceros iniciales y notación decimal importan. Un entero−1 o 0..100000,sin tolerancia flotante.

## Ejemplos

### Ejemplo 1

Entrada:

```
2 4
9 5 8 6
1 2 3 4
2 1
2 4
```

Salida:

```
3
```

### Ejemplo 2

Entrada:

```
2 2
7 7
7 7
1 1
2 2
```

Salida:

```
-1
```

## Solución

Agua independiente:BFS por aristas descendentes/iguales da F(c),primer turno de AGUA completado que inunda c. FuenteF=0 y suelo siempre seco infinito. Tras movimiento k debe sobrevivir al mismo turno de agua:k<F(c),no≤. Casilla de salida puede inundarse después de abandonarla. Esperar no ayuda:llegar antes a igual sitio no empeora plazos.

Para J fija BFS prueba saltos y plazos estrictos. Sobrevivir siempre equivale a alcanzar suelo permanentemente seco:las demás casillas se inundan en tiempo finito;en seca puede esperar siempre. Aumentar J solo añade aristas,predicado monótono. J=100000 permite toda subida posible;si falla,−1;si no,búsqueda binaria del mínimo,incluido 0.

Sean N=n·m,I bytes,H=100000,L=1+ceil(log 2(H+1)). BFS agua/cada prueba O(N),máximo 18 pruebas incluida inicial máxima. Tiempo total O(I+N*L). Espacio auxiliar lógicamente vivo O(N)en C++/Java en flujo y Go/Rust rápidos;O(I+N)en bases Go/Rust/Python con entrada entera. BordeP=(n+2)(m+2)≤6 N conN≥2. Arrays máximos fijos abajo;espacio vivo no garantiza GC inmediato.

Ejemplo propio 1:agua abajo derecha 4,inunda inferiores 3,2,1 en turnos 1,2,3;superiores 9,5,8,6 siempre secos. Liebre 1→2 turno 1,2→5 turno 2,J=3. ConJ≤2 no sube 5 ni entra 3 ya inundada turno 1. Ejemplo 2 cuadrado plano 2×2,vecinos inundados turno 1,esperar mortal turno 2:−1.

## Soluciones optimizadas

Go/Rust rápidos conservan BFS agua y binaria. Alturas 32 bits con signo;tiempos/cola 16 bits,65535 no alcanzado. N≤10000,P≤10404,IDs reales≤10300,caminos simples≤9999;próxima llegada candidata 10000 también cabe. Borde con inundación 0 rechaza toda llegada positiva ANTES de encolar:no salir fuera. Cada casilla real entra una vez,cola 10000 suficiente. Go reutiliza buffers en vez de asignar por prueba;bases Rust/Java ya reutilizan. Capacidad estática HEIGHT+FLOOD+DISTANCE+QUEUE=8*10404+2*10000=103232 bytes INCLUSOen campo pequeño,másE/S/escalares,no asignación dinámica reducida conN.

[Criterios compartidos](../../RATING_CRITERIA.md):top 10 Otop 15% ordinario,empates comparten puesto,porcentaje arriba.1–10 rivales EXACTOS SUSTITUYEN puestos por referencia 1/2/3,15% y mínimo tic. Nuestra memoria<1024 KB exime memoria,si no ambas;excluir autor/externos<0.015 s ANTES de cohorte,elevar solo propios menores. Sin primer puesto/mejora 30%/corteIDfecha extra. C++1/54 tiempo 432 KBsolo tiempo. Java EXACTOS 10,TERCERO#10268791 a 0.140 s/928 KBda 0.1610 s,nuestro 0.125 s/668 KBpasa tiempo. Python EXACTOS 6,TERCERO#11167017 a 0.218 s/2168 KBda 0.25070 s/2493.20 KB,nuestro 0.125 s/2492 KBpasa AMBAS. Se eliminan dos estrellas antiguas y pie inútil;bases cubren rápidas sin copias.

Go EXACTO 1#10545485 a 0.062 s/5688 KBda 0.078 s/6541.20 KB;base 0.031 s/3712 KBpasa AMBAS,rápida histórica 0.031 s/364 KBsolo tiempo. Rust sin actuales 1.75 pero 2 antiguos 1.45:fallback explícito todas versiones usa puestos ORDINARIOS,no tope escaso exacto. Base 3/3 tiempo y rápida 2/3 top 10,ambas<1024 KB,sin aprobación cualitativa. Todos IDs/mediciones Accepted conservados.

Un comentario inglés existente de Go rápido se mueve de salida final a constante infinito usada por búsquedas. Código ejecutable y texto de todos comentarios intactos. Tabla mantiene Accepted histórico#11315082;bytes nuevos esperan Accepted en próxima gran tanda,no se afirman enviados.

## Notas por lenguaje

C++ base int-arrays y distance/cola nuevos por prueba;Go base int de máquina,ioutil.ReadAll completo y nuevas asignaciones. Java int-arrays/BufferedInputStream. Python iterador perezoso retiene tokens read().split(),colas listas,distance nuevo por prueba y cola de agua retenida. Rust base String,i 32 alturas/tiempos/llegadas,usizecola,reutiliza buffers. BFS polinómico,no recursión.

Go rápido arrays globales fijos,syscall entrada 8192 bytes/salida 64;Rust rápido arrays Terrain,interfaces declaradas WindowsCRT/POSIX con bloques 8192,salida 20 bytes suficiente−1 o 100000 con salto. Diferencias de alturas caben 32 bits con signo,IDs/casts cola 16,llegada no alcanza 65535. Ceros del borde no son suelo seco. Se prueban lectura/escritura normales y EOF,no erroresIOarbitrarios. Comentario Go trasladado describe sentinel,no formato numérico.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2113_bfs_binary_search.cpp](2113_bfs_binary_search.cpp) | G++ 13.2 x64 | bfs, binary_search | O(I+N*L) | AC | 0.015 s | 432 KB | 11294935 |
| [2113_bfs_binary_search.go](2113_bfs_binary_search.go) | Go 1.14 x64 | bfs, binary_search | O(I+N*L) | AC | 0.031 s | 3712 KB | 11294936 |
| [2113_bfs_binary_search.java](2113_bfs_binary_search.java) | Java 1.8 | bfs, binary_search | O(I+N*L) | AC | 0.125 s | 668 KB | 11328342 |
| [2113_bfs_binary_search.py](2113_bfs_binary_search.py) | Python 3.12 x64 | bfs, binary_search | O(I+N*L) | AC | 0.125 s | 2492 KB | 11294937 |
| [2113_bfs_binary_search.rs](2113_bfs_binary_search.rs) | Rust 1.75 x64 | bfs, binary_search | O(I+N*L) | AC | 0.046 s | 364 KB | 11294939 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2113_bfs_binary_search_optimized.go](2113_bfs_binary_search_optimized.go) | Go 1.14 x64 | bfs, binary_search | O(I+N*L) | AC | 0.031 s | 420 KB | 11333327 |
| [2113_bfs_binary_search_optimized.rs](2113_bfs_binary_search_optimized.rs) | Rust 1.75 x64 | bfs, binary_search | O(I+N*L) | AC | 0.031 s | 164 KB | 11315092 |

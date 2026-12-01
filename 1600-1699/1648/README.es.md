# 1648. Yates

[Timus 1648](https://acm.timus.ru/problem.aspx?space=1&num=1648) · dificultad 387 · greedy

Problema original de Alexey Samsonov, del USU Junior Contest, octubre de 2008.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un astillero construye a lo sumo d yates al mes. Al final del mes i
llegan aᵢ nuevos multimillonarios, cada uno quiere un yate en el acto;
quien no lo encuentra se va para siempre. Se pueden construir yates por
adelantado, pero guardar uno durante un mes cuesta un lingote de oro. Hay
que hallar el mayor número de yates que se pueden vender en n meses y el
menor gasto de almacenaje para vender tantos.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

La primera línea contiene enteros n y d, 1≤n≤20000 y 1≤d≤100000. La segunda da exactamente n enteros a_i, 0≤a_i≤100000, por orden mensual. No hay inventario inicial; lo producido en un mes está disponible para sus compradores al final de ese mes. Quien se marcha no se atiende después.

## Salida

Imprime dos enteros decimales separados por espacio: ventas totales máximas y después almacenamiento mínimo entre planes con ese total. Un yate que cruza una frontera mensual cuesta un lingote; producir y vender en el mismo mes no cuesta almacenaje.

## Ejemplos

### Ejemplo 1

Entrada:

```
4 2
3 0 5 1
```

Salida:

```
7 2
```

## Solución

Ventas: al final del mes i el astillero ha construido a lo sumo i · d
yates, y los compradores del mes i solo compran entonces. Atender a cada
comprador que el inventario permita es óptimo, así que el total
acumulado de ventas es Sᵢ = min(Sᵢ₋₁ + aᵢ, i · d), y Sₙ es la
respuesta. Vender lo antes posible además deja el menor inventario al
final de cada mes.

Almacenaje: con las ventas de cada mes fijadas, cada yate se construye lo
más tarde posible. Yendo del último mes hacia atrás, un mes construye lo
que vende más lo que los meses siguientes no pudieron construir, hasta d;
el resto pasa un mes antes y cuesta un lingote por cada frontera de mes
que espera. La suma de esos arrastres es el menor gasto de almacenaje.
`O(n)`.

Las ventas no superan 20000 · 100000 = 2.000.000.000 y caben en un
entero de 32 bits con signo. El almacenaje necesita 64 bits: puede llegar
a unos n² · d / 2.

Detalles a tener en cuenta:

- los compradores de un mes no se pueden atender más tarde, así que las
  ventas de un mes están limitadas por sus compradores y por lo que exista
  para entonces (prueba 03);
- los compradores agrupados al final obligan a almacenar mucho tiempo
  (pruebas 04, 05), más allá de los enteros de 32 bits (gen3).

Un oráculo independiente enumera toda decisión de producción y venta:
2340 entradas pequeñas y 120 aleatorias contra cada main real de Python.
Los ocho programas intactos también pasan 64 entradas independientes cada
uno, incluidos cinco casos máximos con respuesta demostrada, y las 13 pruebas
actuales del repositorio. Verifican corrección, no nuevos tiempos del juez.

El vector de ventas también minimiza costo entre planes de ventas máximas. Si se rechaza a un comprador anterior pese a existir capacidad disponible hasta entonces, traslada una venta posterior a ese comprador (o añádela si no desplaza ninguna), usando un hueco de producción anterior disponible. No disminuyen las ventas ni aumenta la espera. Repetir da el voraz hacia delante. Fijadas las ventas, el arrastre inverso es el mínimo inventario que debe cruzar la siguiente frontera, porque después solo se producen d unidades por mes. Producir lo más tarde posible alcanza todas esas cotas. La capacidad ociosa no obliga a construir yates sin vender. Costo≤d·n·(n−1)/2 < 2·10^13: bastan enteros con signo de 64 bits y 32 bytes de salida final; ventas≤2·10^9.

## Evaluación

El repositorio usa `judging: tokens`: exactamente dos tokens enteros en el orden indicado, con escritura decimal exacta. Ignora blancos; rechaza campos invertidos, tokens extra/ausentes, ceros iniciales y punto decimal. El oráculo independiente pequeño enumera toda producción y venta mensual permitida, guarda el costo mínimo por estado (inventario,ventas acumuladas) y al final maximiza ventas antes de minimizar costo. No usa ninguna recurrencia voraz. La muestra publicada anterior queda en 07; 08 obliga a inventarios 2,4,6 en tres fronteras y costo 12. Los generadores cubren n máximo y costos mayores que 32 bits.

## Soluciones optimizadas

C++ `1648_greedy_optimized.cpp` guarda capacidad acumulada no usada `B_i=i*d-S_i`, no existencias físicas; `B_i=max(0,B_(i-1)+d-a_i)`. El inventario necesario tras mes i es `B_i-min(B_j,j>=i)`; sumar diferencias con mínimos sufijos da costo mínimo. Incluir j=i asegura no negatividad; el último mes aporta cero. El arreglo fijo de 20000 int contiene 80000 bytes de elementos; entrada de 16384 bytes más centinela, salida de 128 bytes y veinte de dígitos. Déficit más capacidad cabe en 32 bits con signo; costo usa 64. Mismo objetivo y voraz lineal, otras coordenadas. #11327771: 0,015 s / 168 KB. Los puestos 1/35 en ambas métricas del 20 de noviembre de 2026 son históricos; no existe objetivo actual distinto para C++. El anterior #11310644, 0,031 s / 208 KB, es otro par histórico.

Go `1648_greedy_optimized.go` mantiene ventas mensuales con arreglo fijo de 20000 int32, entrada de 4096 bytes y salida de 32. Ventas/capacidad acumuladas≤2000000000 y ventas más una demanda≤2000100000, bajo el límite int32. Arrastre inverso y costo son int64. #11311107: 0,031 s / 876 KB, frente al didáctico #11288507: 0,062 s / 1584 KB.

Ambos Python actuales leen y dividen toda la entrada en bytes. El didáctico materializa todos los enteros más un corte de compradores; `1648_greedy_implementation_optimized.py` retiene iterador de tokens en bytes y convierte un entero cada vez, sin esas listas. Usa comparaciones explícitas en vez de min/max. El antiguo auxiliar de flujo `words()` sigue presente, pero main no lo llama y no limita el almacenamiento de esta entrada. Ambos guardan ventas y dos pasadas voraces. La ruta independiente optimizada vacía stdout/stderr antes de os._exit(0), tras la respuesta completa, sin cambiar objetivo matemático. #11329019 exacto: 0,093 s / 2692 KB; didáctico #11328284: 0,109 s / 2968 KB. La comparación con generadores de flujo se refería a una revisión anterior, no al sencillo actual.

## Notas por lenguaje

C++/Go/Java didácticos guardan n ventas en elementos de 64 bits, con entrada stdio/bufio o BufferedReader/StreamTokenizer. Rust retiene String de entrada, vector i64 analizado y ventas. Python sencillo guarda enteros completos, corte de referencias de compradores y ventas; el optimizado aún retiene tokens de bytes, no tiene espacio constante. Versiones dinámicas: O(n) almacenamiento numérico más O(I) para entrada retenida de I bytes; C++/Go fijos reservan MAX_MONTHS=20000 incluso para un mes. O(n) operaciones numéricas más O(I) análisis es óptimo en orden para inspeccionar toda demanda.

Rigen los [criterios compartidos](../../RATING_CRITERIA.md): solo tiempo estrictamente bajo 1024 KB, ambas métricas en otro caso; referencia y tick sustituyen puestos para muestra pequeña del compilador exacto. La caché actual admite C++ optimizado, ambos Go, Java, ambos Python y Rust. C++ didáctico se conserva por claridad/corrección pese a su puesto temporal más lento. Python tiene seis rivales exactos: tercero #11243152, 0,093 s / 4260 KB; límite temporal 0,109 s incluido un tick, memoria 4899 KB. Pasan ambos pares. Rust tiene un rival #10811215 a 0,015 s; sus 0,031 s pasan un tick, sin comparar memoria. No necesita igualar el tick del primero. Las viejas descripciones de diez primeros/15% en ambas métricas no dan admisión actual. Se conservan bases útiles, ocho fuentes exactas y todos los pares Accepted/compilador/tiempo/memoria; una base admitida no necesita copia rápida idéntica.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1648_greedy.cpp](1648_greedy.cpp) | G++ 13.2 x64 | greedy | O(n) | AC | 0.031 s | 360 KB | 11288506 |
| [1648_greedy.go](1648_greedy.go) | Go 1.14 x64 | greedy | O(n) | AC | 0.062 s | 1584 KB | 11288507 |
| [1648_greedy.java](1648_greedy.java) | Java 1.8 | greedy | O(n) | AC | 0.109 s | 688 KB | 11288509 |
| [1648_greedy.py](1648_greedy.py) | Python 3.12 x64 | greedy | O(n) | AC | 0.109 s | 2968 KB | 11328284 |
| [1648_greedy.rs](1648_greedy.rs) | Rust 1.75 x64 | greedy | O(n) | AC | 0.031 s | 840 KB | 11328286 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1648_greedy_optimized.cpp](1648_greedy_optimized.cpp) | G++ 13.2 x64 | greedy | O(N) time; O(N) storage | AC | 0.015 s | 168 KB | 11327771 |
| [1648_greedy_optimized.go](1648_greedy_optimized.go) | Go 1.14 x64 | greedy | O(n) | AC | 0.031 s | 876 KB | 11311107 |
| [1648_greedy_implementation_optimized.py](1648_greedy_implementation_optimized.py) | Python 3.12 x64 | greedy, implementation | O(n) | AC | 0.093 s | 2692 KB | 11329019 |

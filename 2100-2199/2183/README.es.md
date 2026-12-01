# 2183. Invertir los signos de un segmento para subir el mínimo

[Timus 2183](https://acm.timus.ru/problem.aspx?space=1&num=2183) · dificultad 687 · binary_search, dp

Problema original de Artyom Abaturov, del Concurso de Programación por Equipos de los Urales 2024.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Cambiar el signo de todos los números de exactamente un segmento no vacío
de un arreglo para que su mínimo sea lo mayor posible, e imprimir ese
mínimo. El arreglo tiene un número negativo. Los límites son 1 segundo y
256 MB.

## Entrada

Dos líneas: entero n,1≤n≤100000, luego n enteros−10⁹≤aᵢ≤10⁹, al menos uno estrictamente negativo. Invertir exactamente UN segmento continuo no vacío; no se permite omitir ni varios segmentos disjuntos.

## Salida

El mayor mínimo posible.

## Evaluación

Manifiesto exact. run_tests.py compara cadenas completas tras rstrip() en ambas: ignora blancos finales, no iniciales,ceros iniciales,signo más,notación decimal ni tokens extra. Imprimir el mínimo óptimo único como entero decimal.

## Ejemplos

### Ejemplo 1

Entrada:

```
3
-1 4 -3
```

Salida:

```
-1
```

### Ejemplo 2

Entrada:

```
3
2 -6 -9
```

Salida:

```
2
```

## Solución

Se pregunta si es posible un mínimo de al menos x. Todo número menor que
x debe invertirse, así que el segmento tiene que cubrirlos a todos, y
todo número dentro del segmento debe quedar al menos en x, es decir, ser
a lo sumo −x. Un segmento más largo solo añade condiciones, así que basta
probar el más corto, del primer al último número menor que x. Si ningún
número es menor que x, igualmente hay que invertir un número a lo sumo
−x, lo que se cumple cuando el menor número es a lo sumo −x.

Definir V=10⁹,C=2V+1=2000000001, cantidad de umbrales enteros en[−V,V]. Búsqueda con punto medio superior requiere como máximo31 pruebas. Tiempo completo O(I+n log C), I bytes de entrada; espacio O(n) para arreglo C++/Go/Java, Rust además String completo O(I+n). Salida única de longitud acotada. Valores,negaciones y mínimosDP quedan en[−V,V],32 bits seguros; búsqueda usa64 bits. No se busca precisión numérica ilimitada.

Ejemplo propio−1,4,−3: óptimo−1 invirtiendo solo último−3 a−1,4,3; cubrir ambos negativos invertiría4 a−4. Segundo2,−6,−9 invierte negativos a2,6,9, y2 intacto limita óptimo2.

## Notas por lenguaje

[Criterios compartidos](../../RATING_CRITERIA.md): top10 O top15%,empates/porcentaje arriba.1–10 rivales de compiladorEXACTO sustituyen puestos con referencia primera/segunda/tercera,15% y al menos un tick mostrado. Memoria propia<1024KB se omite;si no,AMBAS. Excluir autor propio y tiempos ajenos<0.015s antes de cohorte,suelo solo a nuestros tiempos menores. Sin primer puesto,mejora30% ni admisión sin rivales.

C++DP optimizado96KB cumple tiempo1/55;base binaria964KB yDP normal116KB fallan tiempo46/55,memoria omitida. Java DOS exactos1.8,SEGUNDO#10920939,límites0.12535s/1812.40KB;base0.14s/1296KB yDP0.14s/416KB fallan tiempo,binario optimizado0.109s/1208KB cumple AMBAS,mayor memoria aceptable. Python UN exactoCPython3.12,#11243065,límites0.59225s/13873.60KB:0.109s/8144KB cumple AMBAS. Rust DOS exactos1.75,SEGUNDO#10884266,límites0.078s/8027.00KB:base binaria0.046s/3660KB cumple AMBAS,DP0.046s/208KB solo tiempo. Base apta no necesita copia.

Go tiene CERO rivales elegibles en TODAS versiones del caché completo:numérico DESCONOCIDO,no fracaso probado ni primer puesto. GoDP seleccionado Accepted#11317402 intacto tiene revalidación cualitativa individual independiente frente a C++DP optimizado#11326641 intacto bajo contrato actual completo. La revisión anterior asistida por modelo se conserva literalmente como evidencia histórica. Estrella Go existente conservada,sin inventar puesto. Estrellas C++DP normal/JavaDP indican fallos conocidos de tiempo. No cambia marcador.

## Soluciones optimizadas

DP numérica en flujo: U mínimo intacto del prefijo,E mejor mínimo con segmento no vacío terminando aquí,W mejor mínimo con un cambio usado en cualquier posición. InicioU=a₁,E=W=−a₁ obliga operación no vacía incluso n=1. Nuevo v:E′=min(−v,max(E,U)),W′=max(E′,min(v,W)),U′=min(v,U). Extender/iniciar segmento o mantener activo/terminar antes de v. Max/min distribuyen en orden total, conservar óptimo por estado basta. RespuestaW. C++/Go/Java/Rust directo; Python estado terminado-antes-del-actual se actualiza ANTES del activo, al finalmax(active,ended), equivalente sin invertir v dos veces.

Tiempo completoDP O(I+n). Nativas en flujo O(1) estados más búferes; Python read().split() completo tiene pico O(I+n) pese a tres números. C++DP normal scanf,optimizado fread16384 bytes y aún printf. HelperOutput declarado sin uso,no objeto de búfer asignado. GoDP bufio.Reader,JavaDP BufferedInputStream,RustDP BufRead bloqueado conserva signo entre recargas,sin arreglo.

Java búsqueda base usa StreamTokenizer sobre BufferedReader/InputStreamReader, NO Scanner. Optimizado reemplaza lector por GoalInput real4096 bytes,conservando long[]/possible(x)/búsqueda. nextToken guarda enteros acotados en double nval,exactos pues magnitud≤10⁹<2⁵³. Ambos usan System.out.println,ninguno Formatter,por tanto sin atribuir mejora por quitarlo. EOF sin salto final funciona; helpers adicionalesGoalInput no son ruta principal.

OnceAcceptedbytes,comentarios y cinco bases intactos,incluidoDP C++ corto. Pares:C++ optimizado#11326641 0.015s/96KB frente aDP normal#11317399 0.093s/116KB;Java binario optimizado#11328647 0.109s/1208KB frente a base#11321932 0.14s/1296KB. Observaciones,no garantía portable.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [2183_binary_search.cpp](2183_binary_search.cpp) | G++ 13.2 x64 | binary_search | O(I+n log C) | AC | 0.093 s | 964 KB | 11321929 |
| [2183_binary_search.go](2183_binary_search.go) | Go 1.14 x64 | binary_search | O(I+n log C) | AC | 0.031 s | 3500 KB | 11322055 |
| [2183_binary_search.java](2183_binary_search.java) | Java 1.8 | binary_search | O(I+n log C) | AC | 0.14 s | 1296 KB | 11321932 |
| [2183_binary_search.rs](2183_binary_search.rs) | Rust 1.75 x64 | binary_search | O(I+n log C) | AC | 0.046 s | 3660 KB | 11321934 |
| [2183_dp.py](2183_dp.py) | Python 3.12 x64 | dp | O(I+n) | AC | 0.109 s | 8144 KB | 11321738 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [2183_dp.cpp](2183_dp.cpp) \* | G++ 13.2 x64 | dp | O(I+n) | AC | 0.093 s | 116 KB | 11317399 |
| [2183_dp_optimized.cpp](2183_dp_optimized.cpp) | G++ 13.2 x64 | dp | O(I+n) | AC | 0.015 s | 96 KB | 11326641 |
| [2183_dp.go](2183_dp.go) \* | Go 1.14 x64 | dp | O(I+n) | AC | 0.031 s | 1008 KB | 11317402 |
| [2183_dp.rs](2183_dp.rs) | Rust 1.75 x64 | dp | O(I+n) | AC | 0.046 s | 208 KB | 11317407 |
| [2183_dp.java](2183_dp.java) \* | Java 1.8 | dp | O(I+n) | AC | 0.14 s | 416 KB | 11317412 |
| [2183_binary_search_optimized.java](2183_binary_search_optimized.java) | Java 1.8 | binary_search | O(I+n log C) | AC | 0.109 s | 1208 KB | 11328647 |

\* Accepted. C++ DP normal y Java DP fallan umbral temporal conocido. Go DP tiene clasificación numérica desconocida por falta de rivales; revisión cualitativa ligada al fuente se trata aparte y conserva marcador.

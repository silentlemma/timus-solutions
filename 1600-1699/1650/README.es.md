# 1650. Multimillonarios

[Timus 1650](https://acm.timus.ru/problem.aspx?space=1&num=1650) · dificultad 174 · segment_tree

Problema original de Pavel Atnashev, del cuarto de final de la subregión oriental del NEERC 2008.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

n multimillonarios con fortunas conocidas empiezan en ciudades dadas.
Durante m días viajan: un viaje del día d sale por la tarde y llega a la
mañana siguiente, así que cuenta desde el día d + 1. Para cada ciudad hay
que contar los días en que sus multimillonarios juntos fueron
estrictamente los más ricos de todas las ciudades, y listar las ciudades
con al menos un día así, ordenadas por nombre.

Límite de tiempo: 3 segundos. Límite de memoria: 64 MB.

## Entrada

n (1 ≤ n ≤ 10000) y luego n líneas «nombre ciudad fortuna» (fortunas de
1 a 10¹¹). Después m y k (1 ≤ m ≤ 50000, 0 ≤ k ≤ 50000) y k líneas «día
nombre destino» (1 ≤ día ≤ m − 1) en orden no decreciente de día; varias personas pueden viajar el mismo día,
pero cada persona viaja como máximo una vez al día. Nombres y ciudades tienen hasta 20 letras
latinas, distinguiendo mayúsculas.

## Salida

«ciudad días» para cada ciudad que lideró al menos un día, en el orden
llano de los caracteres (ABC…Zabc…z).

## Ejemplos

### Ejemplo 1

Entrada:

```
3
Ada Alpha 10
Ben Beta 10
Cyd Gamma 5
5 3
1 Cyd Alpha
2 Ada Beta
4 Ben Gamma
```

Salida:

```
Alpha 1
Beta 2
```

## Solución

Cada ciudad que aparece recibe un índice y se mantiene un árbol de
segmentos sobre los totales de las ciudades. Cada nodo guarda el mayor
total por debajo, cuántas hojas lo alcanzan y una de ellas, así que la
raíz dice al instante si una ciudad va estrictamente delante y cuál. Un
viaje son dos actualizaciones puntuales: la fortuna sale de una ciudad y
entra en otra.

Entre dos días de viaje el líder no cambia, así que los días se cuentan
por bloques: antes de aplicar los viajes del día d, el líder actual (si
es único) recibe los días desde el último contado hasta d; tras el último
viaje recibe los días hasta m. Los totales llegan a 10¹⁵, así que son de
64 bits. `O((n+k)log(C+1))` para C ciudades.

Detalles a tener en cuenta:

- un empate arriba significa que nadie lidera ese día (prueba 03), así
  que la entrada puede no producir salida alguna;
- los viajes del día d aún dejan el día d a la ciudad de antes;
- el orden es por códigos de carácter, así que los nombres con mayúscula
  van antes que todos los de minúscula (prueba 05).

Sean C las ciudades distintas reales, C0 las iniciales e I los bytes de entrada. Los didácticos reúnen viajes y dimensionan el árbol por C. Tiempo esperado con orden de nombres O(I+(n+k)log(C+1)); espacio O(n+k+C) registros más entrada/nombres/salida retenidos. La riqueza total positiva impide que hojas vacías de cero ganen. Sumas≤10^15, índices de ciudad<60000 y días≤50000.

Los árboles en flujo reservan S hojas, la menor potencia de dos≥C0+k. S≤65536, pero puede ser grande aunque viajes repetidos mantengan C pequeño. Construir desde abajo cuesta O(S); cada viaje exige hasta dos cambios O(log(S+1)), incluso con parada temprana. Con orden final: tiempo esperado O(I+n+S+k·log(S+1)+C·log(C+1)), espacio O(n+C+S) registros más nombres/salida. Solo log C ocultaba construcción y altura real. Los mapas tienen cotas esperadas, no garantía del peor caso de hashing.

## Evaluación

El repositorio usa `judging: tokens`: pares ciudad/días exactos en mayúsculas, escritura numérica y orden. Ignora blancos, sin imponer saltos de línea. Omite ciudades con cero días; si nunca hay líder único, se esperan cero tokens. Rechaza pares extra/ausentes, caja incorrecta, ceros iniciales y ciudades desordenadas. Los viajes del mismo día rigen juntos la mañana siguiente; estados intermedios no reciben días. Ir a la ciudad actual no cambia totales. Un oráculo independiente simula cada día y suma fortunas directamente, sin árbol, heap ni fórmula por intervalos. La muestra publicada se conserva en 09. Los conjuntos del generador se ordenan antes de barajar/elegir; se comprobaron iguales argumentos en procesos con distinto PYTHONHASHSEED.

## Soluciones optimizadas

Los árboles de flujo C++/Go/Java/Python guardan máximo e índice único, o -1 en empate, sin arreglo didáctico de multiplicidades. Se construyen desde abajo y paran al conservar (máximo,ganador), sin afectar ancestros. No retienen viajes, pero reservan S, no C real. Go usa Scanner; Java tokens de líneas BufferedReader; Python de flujo una ficha por línea. C++ usa claves de 21 bytes con strcmp completo para igualdad/orden; colisiones hash no fusionan nombres. #11326653: 0,187 s / 8912 KB frente al didáctico #11304018: 0,125 s / 20700 KB, menos memoria pero más tiempo mostrado. Los previos 0,187 s / 10156 KB son históricos.

`1650_segment_tree_parsing_optimized.go` convierte solo where y days a int32. Person.city, IDs del mapa, day/today, contadores, size e índices del árbol siguen Go int; fortunas y best, int64. Hasta 65536 hojas y 50000 días caben en int32. La salida especializada procesa los string e int realmente pasados. #11328883: 0,093 s / 15588 KB, predecesor #11307269: 0,093 s / 18224 KB: mismo tiempo mostrado y aproximadamente 14,46% menos memoria, sin exigir mejora del 30%.

`1650_greedy.py` usa heap máximo perezoso y frecuencias de totales actuales por ciudad. Empaquetar (-wealth,city) es válido pues city<60000 cabe en los 16 bits bajos, incluso con claves negativas. Descarta máximos viejos; duplicados válidos al volver no crean empate, porque frecuencia cuenta ciudades. Reconstruye al exceder 3C+1024, limitando entradas y amortizando limpieza. Tiempo esperado/amortizado O(I+(n+k)log(C+1)+C log(C+1)); espacio O(n+C+1024) registros más nombres/salida. Lee por líneas y escribe respuesta completa con bucle para escrituras parciales antes de _exit(0). Accepted elegido #11327774: 0,39 s / 14828 KB; comparación actual verificada tras normalizar finales de línea, no un nuevo recibo de bytes exactos. Python didáctico: 1,062 s / 27776 KB; árbol de flujo conservado #11307267: 1,046 s / 16232 KB, otro par.

### Mejora medida

Las reducciones siguientes describen solo los pares históricos nombrados, no una regla de admisión. Valor negativo indica aumento medido. El nuevo ajuste Go reduce memoria aproximadamente 14,46% frente al predecesor inmediato con tiempo mostrado igual; se admite por criterios actuales, no por exigir 30%. No se combinan mediciones de ejecuciones distintas.
- `1650_segment_tree_optimized.cpp`: reducción de tiempo -49.60%; reducción de memoria +56.95%; base: `1650_segment_tree.cpp`.

- `1650_segment_tree_optimized.go`: reducción de tiempo +45.61%;
  reducción de memoria +1.04%; base: `1650_segment_tree.go`.

- `1650_segment_tree_optimized.java`: reducción de tiempo -15.27%;
  reducción de memoria +46.58%; base: `1650_segment_tree.java`.

- `1650_segment_tree_optimized.py`: reducción de tiempo +1.51%;
  reducción de memoria +41.56%; base: `1650_segment_tree.py`.

## Notas por lenguaje

Los didácticos C++/Go retienen viajes y mapas; Java además StringBuilder/StringTokenizer y mapas con objetos; Rust, String bruto y nombres/registros prestados; Python, tokens completos y cortes de referencias. El flujo reúne home/wealth en personas, pero conserva nombres, mapas, arreglos de S y salida. El heap Python usa enteros de precisión arbitraria, no claves fijas de 64 bits: las fortunas caben en 64, pero la clave puede necesitar unos 66 bits de magnitud. Hasta 20 letras ASCII garantizan igual orden por bytes/strcmp/Java String.

Rigen los [criterios compartidos](../../RATING_CRITERIA.md), incluida excepción temporal estrictamente bajo 1024 KB y referencia/tick de muestra exacta pequeña. Todas estas versiones exceden 1024 KB: ambas métricas cuentan. C++ optimizado pasa 15% superior, Java y heap Python diez primeros; base Rust y Go nuevo las referencias pequeñas. Bases didácticas conservadas por claridad/corrección sin exigir velocidad. Permanecen estrellas en Go anterior #11307269 y Python de flujo #11307267: memoria Go 18224 KB supera límite 18220,60 KB; puesto temporal Python 45/49 falla ambas reglas. No exigen primer puesto. Go nuevo #11328883 con 15588 KB y heap Python #11327774 pasan sin estrella. No hay admisión por mejora relativa del 30%. Las once fuentes y todos los pares Accepted/compilador/tiempo/memoria se conservan.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1650_segment_tree.cpp](1650_segment_tree.cpp) | G++ 13.2 x64 | segment_tree | Expected O(I+(n+k)log(C+1)); O(n+k+C) records plus retained input/names/output | AC | 0.125 s | 20700 KB | 11304018 |
| [1650_segment_tree.go](1650_segment_tree.go) | Go 1.14 x64 | segment_tree | Expected O(I+(n+k)log(C+1)); O(n+k+C) records plus retained input/names/output | AC | 0.171 s | 18416 KB | 11288517 |
| [1650_segment_tree.java](1650_segment_tree.java) | Java 1.8 | segment_tree | Expected O(I+(n+k)log(C+1)); O(n+k+C) records plus retained input/names/output | AC | 0.203 s | 27324 KB | 11288519 |
| [1650_segment_tree.py](1650_segment_tree.py) | Python 3.12 x64 | segment_tree | Expected O(I+(n+k)log(C+1)); O(n+k+C) records plus retained input/names/output | AC | 1.062 s | 27776 KB | 11288518 |
| [1650_segment_tree.rs](1650_segment_tree.rs) | Rust 1.75 x64 | segment_tree | Expected O(I+(n+k)log(C+1)); O(n+k+C) records plus retained input/names/output | AC | 0.046 s | 13036 KB | 11304019 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1650_segment_tree_optimized.cpp](1650_segment_tree_optimized.cpp) | G++ 13.2 x64 | segment_tree | Expected O(I+n+S+k log(S+1)+C log(C+1)); O(n+C+S) records plus names/output | AC | 0.187 s | 8912 KB | 11326653 |
| [1650_segment_tree_optimized.go](1650_segment_tree_optimized.go) \* | Go 1.14 x64 | segment_tree | Expected O(I+n+S+k log(S+1)+C log(C+1)); O(n+C+S) records plus names/output | AC | 0.093 s | 18224 KB | 11307269 |
| [1650_segment_tree_optimized.java](1650_segment_tree_optimized.java) | Java 1.8 | segment_tree | Expected O(I+n+S+k log(S+1)+C log(C+1)); O(n+C+S) records plus names/output | AC | 0.234 s | 14596 KB | 11307271 |
| [1650_segment_tree_optimized.py](1650_segment_tree_optimized.py) \* | Python 3.12 x64 | segment_tree | Expected O(I+n+S+k log(S+1)+C log(C+1)); O(n+C+S) records plus names/output | AC | 1.046 s | 16232 KB | 11307267 |
| [1650_greedy.py](1650_greedy.py) | Python 3.12 x64 | greedy | Expected/amortized O(I+(n+k)log(C+1)+C log(C+1)); O(n+C+1024) records plus names/output | AC | 0.39 s | 14828 KB | 11327774 |
| [1650_segment_tree_parsing_optimized.go](1650_segment_tree_parsing_optimized.go) | Go 1.14 x64 | segment_tree, parsing | Expected O(I+n+S+k log(S+1)+C log(C+1)); O(n+C+S) records plus names/output | AC | 0.093 s | 15588 KB | 11328883 |

\* Accepted; aún no se alcanza el objetivo de [RATING_CRITERIA.md](../../RATING_CRITERIA.md). Esta versión puede optimizarse más.

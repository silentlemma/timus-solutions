# 1804. Las Ametralladoras en la eliminatoria

[Timus 1804](https://acm.timus.ru/problem.aspx?space=1&num=1804) · dificultad 411 · implementation

Problema original de Alex Samsonov, de la subregión oriental del NEERC 2010.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Dos equipos juegan un partido en casa y otro fuera. Pasa el que marca
más goles en total; con totales iguales, el que marca más en el campo
rival; si también empatan, decide una moneda. Ningún equipo marca más
de 30 en un partido. Dado el primer partido, hallar el menor número de
goles que las Ametralladoras deben marcar en el segundo para tener
alguna opción de pasar, y el mayor que aún deja una opción a las
rivales.

Tiempo límite:0.5 segundos. Memoria límite:64MB.

## Entrada

t (1 ≤ t ≤ 200), luego t líneas de la forma "The Machinegunners played
where game, scored x goals, and conceded y goals.", donde where es home
o away, 0 ≤ x, y ≤ 30.

## Salida

Para cada línea, los dos números.

## Evaluación

Comparación literal de tokens separados por espacios: exactamente dos por partido de entrada y en su orden, sin cabecera de cantidad. Espacios/saltos pueden variar, signos/ceros iniciales no se normalizan. Igualdad total y fuera permite AMBOS resultados por sorteo.

## Ejemplos

### Ejemplo 1

Entrada:

```
2
The Machinegunners played away game, scored 4 goals, and conceded 7 goals.
The Machinegunners played home game, scored 4 goals, and conceded 7 goals.
```

Salida:

```
3 30
4 30
```

## Solución

Las cinco bases enumeran todo(g,o) del segundo partido en0..30. Comparar primero totalesx+g,y+o; solo empatados, goles fuera:g frente y si primero en casa, x frente o si fuera. Ganar primer criterio distinto permite avanzar, perder permite eliminarse, igualdad completa ambas. Menor g con alguna clasificación y mayor g con alguna eliminación son las respuestas; pares lexicográficos del fuente son equivalentes con igualdad en ambas comparaciones.

Ejemplo propio primer4:7 en ambos campos. Si fuera, segundo3:0 empata7:7 y cuatro goles fuera vencen cero, mínimo3. Si en casa, pierde fuera3:7, necesita4. En ambos segundo30:30 todavía pierde por déficit previo: respuestas3 30 y4 30.

Con límite generalG, aritmética O(t(G+1)²), estado por casoO(1); G=30 fijo da filasO(t). Leer entradaO(I), frase máxima77bytes con salto, entrada total≤15404bytes para t=200. Nuestros30 contra0 siempre permiten avanzar, nuestros0 contra30 permiten eliminación, incluyendo sorteo al empatar. No se imprime−1, límites0..30, totales0..60.

EspacioI/O: basesC++/Go una línea acotada y salida transmitida,O(1) respecto t. AmbosJava leen líneas pero guardan StringBuilderO(t). Python base conserva entrada/líneas más salidaO(t),O(I+t); compacto por línea pero salida/JoinO(t). Rust base String entrada/salidaO(I+t). C++compacto256bytes por línea; Go/Rust compactos256entrada y2048salida fijos. Cada respuesta≤6bytes con dos separadores,200≤1200<2048; estado aritmético constante y arreglos no crecen.

Pruebas independientes cruzan fórmulas cerradas de umbral con decisiones separadas total/fuera/sorteo en TODOS1922primeros estados y961segundos por cada uno. Diez lotes legales cubren todos los primeros estados en cada programa completo, además de máximo salida/EOF.

## Soluciones optimizadas

Para g fijo subir o no mejora posición: empeora total y fuera no lo rescata al empatar. Algún o clasificante existe exactamente si o=0 funciona; algún eliminante exactamente si o=30. Compactos recorren31g,dos comparaciones,62por caso en vez31×31pares, empate sigue admitiendo ambos. O(t(G+1)) conG variable,O(t) con30, espacio aritmético constante.

C++compacto fgets/sscanf con línea256bytes y patrón fijo. Java/Python compactos por línea usan campos3,6,10 para lugar/marcados/recibidos; bases reúnen palabras numéricas. home/away tienen4letras. Go compacto lee tokens/números por manejadores nativos estándar con recarga256; Rust CRT/POSIX read/write y entrada C. Búfer acotado contiene salida completa y bucles completan escrituras parciales. Fuentes/comentarios sustantivos sin cambios.

Rust actual docente#11328308:0.031s/268KB, compacto#11314666:0.031s/44KB. Tiempos mostrados IGUALES, no0.015frente0.031; usa menos memoria. Otros pares de tablas siguen ligados a sus propios bytesAccepted. Menos comparaciones no prueba por sí solo una reducción reproducible del tiempo del juez.

## Notas por lenguaje

[Criterios comunes](../../RATING_CRITERIA.md): primeros10 O15%, solo tiempo bajo1024KB, referencia prescrita/mayor margen relativo-de un tick para1–10exactos; excluir tiempos ajenos bajo0.015s. Datos de caché.

C++24actuales, ambos tiempo1/25 pasan bajo1024KB. Go sin actual, un Go1.3 histórico: base tiempo1/2,memoria2/2 y compacto1/2,1/2 pasan puestos ordinarios, no regla escasa EXACTA en ampliación antigua. Java17rivales: base tiempo10/18 pero memoria14/18 falla; compacto2/18,9/18 pasan AMBAS.

CPython NUEVE exactos de17familia(8PyPy), tercero#11125340,0.078s/936KB da max(0.08970,0.093)=0.093s. Base0.14s/552KB falla tiempo, compacto0.078s/420KB pasa solo tiempo, bases conservadas.

Rust sin rivales incluso tras ampliación del lenguaje, puesto numérico DESCONOCIDO. Compactos Rust/C++ sin cambios tienen Accepted exactos; revisión individual registra equivalencia, todos los datos acotados, búferes/salida y cierra cobertura cualitativa separada, no primer puesto/pase numérico. Estrella histórica conservada con explicación: desconocimiento y aprobación cualitativa no cambian marcas automáticamente.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1804_implementation.cpp](1804_implementation.cpp) | G++ 13.2 x64 | implementation | O(t) | AC | 0.015 s | 364 KB | 11328305 |
| [1804_implementation.go](1804_implementation.go) | Go 1.14 x64 | implementation | O(t) | AC | 0.015 s | 1216 KB | 11289992 |
| [1804_implementation.java](1804_implementation.java) | Java 1.8 | implementation | O(t) | AC | 0.14 s | 2548 KB | 11328306 |
| [1804_implementation.py](1804_implementation.py) | Python 3.12 x64 | implementation | O(t) | AC | 0.14 s | 552 KB | 11328307 |
| [1804_implementation.rs](1804_implementation.rs) | Rust 1.75 x64 | implementation | O(t) | AC | 0.031 s | 268 KB | 11328308 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1804_implementation_optimized.cpp](1804_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(t) | AC | 0.015 s | 116 KB | 11314652 |
| [1804_implementation_optimized.go](1804_implementation_optimized.go) | Go 1.14 x64 | implementation | O(t) | AC | 0.015 s | 336 KB | 11314653 |
| [1804_implementation_optimized.java](1804_implementation_optimized.java) | Java 1.8 | implementation | O(t) | AC | 0.093 s | 1088 KB | 11314657 |
| [1804_implementation_optimized.py](1804_implementation_optimized.py) | Python 3.12 x64 | implementation | O(t) | AC | 0.078 s | 420 KB | 11314659 |
| [1804_implementation_optimized.rs](1804_implementation_optimized.rs) \* | Rust 1.75 x64 | implementation | O(t) | AC | 0.031 s | 44 KB | 11314666 |

\* Accepted; marcador histórico conservado: no hay rivales Rust comparables, el puesto numérico es desconocido. Una revisión individual separada cierra cobertura cualitativa.

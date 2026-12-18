# 1576. Facturas de llamadas redondeadas por separado

[Timus 1576](https://acm.timus.ru/problem.aspx?space=1&num=1576) · dificultad 147 · implementation

Problema original del folclore, del USU Junior Contest (XIV Campeonato Abierto por Equipos de Programación para Escolares de la Región de Sverdlovsk), octubre de 2007.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Tres tarifas: básica, una cuota N1 más C1 por minuto; combinada, una
cuota N2 que incluye T minutos, más C2 por cada minuto por encima de T;
ilimitada, una cuota N3. Las llamadas de como mucho 6 segundos son
gratis, y las más largas se redondean hacia arriba a minutos enteros.
Dadas hasta 1000 llamadas como mm:ss, hay que imprimir la factura del
mes con cada tarifa.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

La línea 1 contiene N1 y C1; la 2, N2, T y C2; la 3, N3. Los seis enteros están entre 1 y 1000. La línea 4 contiene K (1 ≤ K ≤ 1000). Cada una de las K líneas siguientes contiene una duración `mm:ss`, con 0 ≤ mm, ss ≤ 59.

## Salida

Tres líneas con el formato de los ejemplos.

## Evaluación

Las pruebas del repositorio comparan todo el texto de salida, ignorando solo el espacio en blanco final. Conserva los espacios significativos, los saltos de línea, las mayúsculas y la puntuación.

## Ejemplos

### Ejemplo 1

Entrada:

```
120 3
200 5 4
600
5
00:06
00:07
01:00
01:01
02:59
```

Salida:

```
Basic:     141
Combined:  208
Unlimited: 600
```

### Ejemplo 2

Entrada:

```
25 2
80 6 3
250
2
02:00
00:06
```

Salida:

```
Basic:     29
Combined:  80
Unlimited: 250
```

## Solución

Se suman los minutos cobrados: una llamada de s segundos no añade nada
si s ≤ 6 y ⌈s / 60⌉ en otro caso. Con M minutos las facturas son
N1 + C1·M, N2 + C2·max(0, M − T) y N3, todas por debajo de 7·10⁷.
`O(K)`.

Detalles a tener en cuenta:

- una llamada de exactamente 6 segundos es gratis, una de 7 segundos
  cuesta un minuto entero, y una de exactamente un minuto cuesta uno
  (prueba 03);
- la tarifa combinada no cobra nada extra mientras los minutos no pasen
  de T, así que el exceso nunca es negativo;
- las etiquetas se alinean al mismo ancho: `Basic:` con cinco espacios,
  `Combined:` con dos y `Unlimited:` con uno.

Fórmulas y total de minutos usan O(1) estado numérico. C++/Go/Java sencillos consumen un mm:ss acotado cada vez con búferes habituales, sin retener K llamadas. Python sencillo guarda entrada y tokens, O(I+K); Rust sencillo conserva String, O(I), y usa iteradores. Java/Rust distintos usan búferes fijos. Leer cuesta O(I), la aritmética O(K) y el texto temporal está acotado por el formato. Solo se emiten tres líneas de anchura acotada.

## Soluciones optimizadas

versión optimizada de Java. Java lee cada llamada mm:ss como dos enteros sin dividir cadenas. Las llamadas de hasta seis segundos son gratuitas; las demás pagan mm+(ss>0) minutos. Solo conserva la suma. Las tres fórmulas tarifarias siguen iguales y usan int: hasta 1000 llamadas de 60 minutos facturados y tarifas de hasta 1000 limitan la factura máxima a 60001000. Búferes reutilizables de entrada y salida de 1024 bytes emiten las etiquetas, espacios y números exactos sin concatenación StringBuilder. Tiempo O(K), espacio auxiliar O(1). Los 3600 pares de minutos y segundos se verificaron mediante redondeo desde segundos.

Las medidas seleccionadas de la tabla dan a Java menos tiempo y memoria que la base legible, conservando las mismas tres fórmulas de facturación.

versión optimizada de Rust. Conserva llamadas gratis de hasta seis segundos y redondeo por llamada facturada. Lee k mm:ss en flujo: el lector entero consume dos puntos, sin buscar ni dividir cadenas. Acumula solo minutos cobrados y conserva tres fórmulas, etiquetas y espacios de alineación. O(k) tiempo, O(1) espacio; mismas reglas de facturación.

Frente a versión básica de Rust: tiempo 0.015 s → 0.015 s; memoria 232 KB → 52 KB.

### Mejora medida

Las parejas de las tablas describen costes observados de programas completos. Los detalles anteriores explican las diferencias reales de almacenamiento y algoritmo; se conservan las bases útiles.

## Notas por lenguaje

La admisión sigue los [criterios compartidos](../../RATING_CRITERIA.md), con parejas de medidas de cada fuente y entorno. Para un candidato estrictamente por debajo de 1024 KB se compara solo tiempo. Las bases se conservan por corrección y legibilidad; una base admisible cubre su familia sin duplicado. Distintos entornos y un solo tic no demuestran una aceleración algorítmica causal.

La cobertura actual usa C++/Go/Python/Rust sencillos sin cambios que cumplen y Java optimizado distinto; Java sencillo queda docente. Rust tiene evidencia numérica elegible de su familia y se sustituye la antigua explicación sin rivales por mejora. Todos aplican el mismo umbral gratuito, redondeo por llamada y tres fórmulas; analizar y retener entrada explica diferencias de espacio.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1576_implementation.cpp](1576_implementation.cpp) | G++ 13.2 x64 | implementation | O(K) | AC | 0.015 s | 132 KB | 11287847 |
| [1576_implementation.go](1576_implementation.go) | Go 1.14 x64 | implementation | O(K) | AC | 0.015 s | 1168 KB | 11287851 |
| [1576_implementation.java](1576_implementation.java) | Java 1.8 | implementation | O(K) | AC | 0.109 s | 2244 KB | 11287858 |
| [1576_implementation.py](1576_implementation.py) | Python 3.12 x64 | implementation | O(K) | AC | 0.078 s | 508 KB | 11287853 |
| [1576_implementation.rs](1576_implementation.rs) | Rust 1.75 x64 | implementation | O(K) | AC | 0.015 s | 232 KB | 11287860 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1576_implementation_optimized.java](1576_implementation_optimized.java) | Java 1.8 | implementation | O(K) time; O(1) auxiliary space | AC | 0.093 s | 376 KB | 11341099 |
| [1576_implementation_optimized.rs](1576_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(k) time; O(1) space | AC | 0.015 s | 52 KB | 11325528 |

# 1729. El cofre del hombre muerto

[Timus 1729](https://acm.timus.ru/problem.aspx?space=1&num=1729) · dificultad 630 · geometry

Problema original de Fedor Fominykh (preparado por Denis Dublennykh), del Concurso Regional por Equipos de Programación de los Urales 2009.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Límite de tiempo: 0.5 segundos. Memoria: 64 MB.

Jack está en el centro de una isla redonda de radio r cubierta de
selva, así que solo ve el mar desde la orilla. Su bote está junto a la
orilla en algún lugar, y se ve desde los puntos de la orilla a lo sumo
a a grados del punto de la orilla más cercano a él. Hallar la longitud
mínima de una ruta que le permita ver el bote en el peor caso.

## Entrada

r y a (1 ≤ r ≤ 1000, 0.001 ≤ a ≤ 45), con a lo sumo tres cifras tras
el punto decimal.

## Salida

La distancia en el peor caso para la mejor ruta, con al menos seis
cifras tras el punto decimal.

## Comprobación

Manifiesto `float:1e-6`: exactamente un token numérico finito con |respuesta−referencia|≤10⁻⁶·max(1,|referencia|). Ignora blancos extremos; extra/ausentes, NaN/infinito fallan. Esta comparación local no impone escritura decimal, el enunciado pide al menos seis cifras decimales. Programas imprimen siete, C++ compacto nueve. No exigir últimos dígitos idénticos entre bibliotecas. Aritmética independiente de alta precisión verifica fórmula y DP separado de particiones en grados enteros comprueba mínimo de cuerdas en su malla discreta.

## Ejemplos

### Ejemplo 1

Entrada:

```
2.000 45.000
```

Salida:

```
10.4852814
```

## Solución

Llegar a la orilla cuesta r. Desde ahí, cada punto de la orilla que
Jack visita le muestra un arco de 2 a grados centrado en él, y en el
peor caso el bote solo se ve desde el último. Entre dos puntos de la
orilla el camino más corto es la cuerda; puntos consecutivos pueden
distar a lo sumo 2 a, mientras que el barrido del primero al último debe
cubrir al menos 360 − 2 a para que los arcos se cierren alrededor de la isla.

Así la ruta es r más cuerdas cuyos ángulos suman 360 − 2 a, cada uno a
lo sumo 2 a. Una cuerda de ángulo θ mide 2 r·sin(θ/2), que crece más
despacio que θ, así que con el total fijo la suma es mínima cuando los
trozos son lo más desiguales posible: k − 1 cuerdas completas de 2 a,
con k = ⌊180/a⌋, y una cuerda corta para el resto, 360 − 2 ka grados,
vacía cuando 2 a divide a 360. `O(1)`.

Ejemplo propio: a = 45°, cuatro puntos separados 90°, tres cuerdas de longitud r√2; total 2 (1+3√2)=10.485281374… y salida 10.4852814.

Trampas:

- ⌊180/a⌋ calculado en coma flotante puede salir uno menos; las
  soluciones leen a exactamente en milésimas de grado. Ese error, de
  todos modos, daría la misma longitud, porque la cuerda completa que
  falta vuelve como una cuerda corta de 2 a;
- para a = 0.001 la ruta tiene 179 999 cuerdas, así que la suma es un
  producto y no un bucle sobre ellas.

Versiones realizan número fijo de operaciones/trigonometría; a=0.001 usa producto para 179999 cuerdas, sin recorrerlas. Tiempo/estado matemático O(1) con dos tokens acotados; I bytes físicos dan parsing O(I), String/línea completa O(I), streaming búfer fijo. Distancia positiva<r(1+2π)<7284, salida escalada a 7 lugares<7.284·10¹⁰ cabe en 64 bits, como máximo 13 bytes de salida. Pruebas numéricas independientes usan seno decimal de 80 dígitos/unidades exactas, sin medir rendimiento del juez.

## Soluciones optimizadas

Las bases YA convierten texto del ángulo a milésimas exactas separando/rellenando fracción; cociente/resto enteros evitan floor flotante incierto en divisores. Radio flotante. Diferencias siguientes son entrada/conversión/salida, no fórmula.

C++ compacto scanf lee ambos floats, lround(1000·a) recupera unidades, constante de radianes y printf nueve decimales. Rust compacto aún retiene String completo, pero parsea a como float y redondea 1000·a en vez de subcadenas/relleno, cociente/resto directo y siete decimales. Python igual: float/round, pi/sin/constante global y divmod, sin helper de partition ni función chord anidada. En todos a=j/1000, j = 1..45000, error binario muy inferior a media unidad; recuperar 45000 anchos se verifica aparte. Rust nativo en cambio lee AMBOS como milésimas exactas en bloques de 256 bytes mediante C, entrada C y printf de C siete decimales en vez de println de Rust, sin String completo.

Primer Java compacto cambia Scanner/subcadenas/printf general por BufferedInputStream, parser entero exacto de AMBOS valores, formato de siete cifras mediante long redondeado/partes String. Nuevo Java coloca 128 bytes de entrada en Main, 40 bytes de salida numérica, evita wrapper/cadenas decimales; tras escribir completo flush de stdout/stderr y Runtime.halt independiente. Go también lee ambos exactos con recargas de 32 bytes y escribe siete desde 24 bytes. Cierre de procesos/inicio de bibliotecas no garantiza rapidez portable, matemática constante.

Pares Accepted intactos: C++ #11322451 (0.015 s/452 KB)→#11316978 (0.031 s/136 KB), 316 KB menos pero tiempo mayor. Rust #11321953 (0.046 s/256 KB)→#11318489 (0.031 s/256 KB), memoria empatada; antiguo párrafo 260 KB no correspondía a base Accepted y se corrige. Nativo #11328988 (0.015 s/84 KB) ahorra 172 KB frente 256 KB. Python #11322454 (0.109 s/464 KB)→#11318496 (0.078 s/520 KB) usa 56 KB más. Java #11322453 (0.140 s/1800 KB)→#11322411 (0.125 s/392 KB), 1408 KB menos; nuevo #11329243 (0.078 s/476 KB) usa 84 KB más que 392 KB. Go #11322452 (0.031 s/1088 KB)→#11322864 (0.031 s/304 KB), 784 KB menos/tiempo empatado. Un tick no demuestra aceleración fiable; cada par pertenece a sus bytes Accepted, variantes útiles conservadas.

## Notas de los lenguajes

Rigen [criterios](../../RATING_CRITERIA.md). C++ ambos<1024 KB solo tiempo: base 1/24 cumple, compacto 21/24 falla top 10/15%, estrella queda. Java: 9 exactos tercero #6581079 (0.093 s/996 KB), límite 0.109 s; base 0.140 s/1800 KB falla tiempo/memoria 1145.40 KB, primer compacto 0.125 s/392 KB falla tiempo pese al puesto 8/10. Nuevo parser 0.078 s/476 KB solo tiempo cumple. CPython: 7 exactos (no 12 de la familia), tercero #10894608 (0.078 s/500 KB), límite 0.093 s; base 0.109 falla/compacto 0.078 cumple, solo tiempo. Rust: 1 exacto #11117202 (0.015 s/536 KB), límite 0.031 s; base 0.046 falla, compacto 0.031/nativo 0.015 cumplen, todos<1024 KB. Bases aptas/otras variantes cubren familias, simples quedan por claridad.

Go sin rivales aptos aun tras fallback familiar tiene rango desconocido; aprobación cualitativa individual ligada a su Accepted exacto intacto contra base C++ exacta intacta consta en privado, revalidada para contrato actual. Su estrella previa significa desconocido, no fallo medido. Estrellas de C++ compacto/primer Java son fallos numéricos conocidos, otras versiones cubren. IDs/compiladores/veredictos/medidas/marcas intactos, sin reenvío.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1729_geometry.cpp](1729_geometry.cpp) | G++ 13.2 x64 | geometry | O(1) | AC | 0.015 s | 452 KB | 11322451 |
| [1729_geometry.go](1729_geometry.go) | Go 1.14 x64 | geometry | O(1) | AC | 0.031 s | 1088 KB | 11322452 |
| [1729_geometry.java](1729_geometry.java) | Java 1.8 | geometry | O(1) | AC | 0.14 s | 1800 KB | 11322453 |
| [1729_geometry.py](1729_geometry.py) | Python 3.12 x64 | geometry | O(1) | AC | 0.109 s | 464 KB | 11322454 |
| [1729_geometry.rs](1729_geometry.rs) | Rust 1.75 x64 | geometry | O(1) | AC | 0.046 s | 256 KB | 11321953 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1729_geometry_optimized.cpp](1729_geometry_optimized.cpp) \* | G++ 13.2 x64 | geometry | O(1) | AC | 0.031 s | 136 KB | 11316978 |
| [1729_geometry_optimized.rs](1729_geometry_optimized.rs) | Rust 1.75 x64 | geometry | O(1) | AC | 0.031 s | 256 KB | 11318489 |
| [1729_geometry_optimized.py](1729_geometry_optimized.py) | Python 3.12 x64 | geometry | O(1) | AC | 0.078 s | 520 KB | 11318496 |
| [1729_geometry_optimized.java](1729_geometry_optimized.java) \* | Java 1.8 | geometry | O(1) | AC | 0.125 s | 392 KB | 11322411 |
| [1729_geometry_optimized.go](1729_geometry_optimized.go) \* | Go 1.14 x64 | geometry | O(1) | AC | 0.031 s | 304 KB | 11322864 |
| [1729_geometry_parsing_optimized.rs](1729_geometry_parsing_optimized.rs) | Rust 1.75 x64 | geometry, parsing | O(1) | AC | 0.015 s | 84 KB | 11328988 |
| [1729_geometry_parsing_optimized.java](1729_geometry_parsing_optimized.java) | Java 1.8 | geometry, parsing | O(1) | AC | 0.078 s | 476 KB | 11329243 |

\* Accepted. C++compacto/primer Java fallan objetivo numérico. Go desconocido con aprobación cualitativa individual aparte; marca previa conservada.

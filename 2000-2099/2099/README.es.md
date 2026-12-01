# 2099. Un giro en ángulo recto a través de cuatro puntos

[Timus 2099](https://acm.timus.ru/problem.aspx?space=1&num=2099) · dificultad 574 · geometry

Problema original de Denis Dublennykh, del Concurso Individual Abierto de la UrFU 2014.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Verificación actual del código fuente.** Las tablas actuales vinculan los archivos revisados con envíos Accepted cuyo código está verificado. Las notas anteriores sobre envíos pendientes o filas históricas describen el estado previo al reenvío; sus afirmaciones de espera de Accepted quedan sustituidas por esta verificación. El tiempo y la memoria de cada fila actual proceden de su único envío indicado. Las versiones sencillas separadas se conservan por claridad y no son objetivos de optimización.

## Tarea

¿Puede un punto que vuela en línea recta pasar por A y luego por B,
girar 90° y luego volar en línea recta por C y después por D? El punto
de giro puede ser B o C. Los límites son 1 segundo y 64 MB.

## Entrada

Cuatro líneas contienen tres enteros de A,B,C,D en ese orden. Coordenadas en[-1000000,1000000], inclusive. Puntos distintos dos a dos; se permite girar en B o C y el orden A,B,C,D es obligatorio.

## Salida

`Valid` o `Invalid`.

## Evaluación

Localmente exact usa run_tests.same: compara cadenas COMPLETAS real/esperada tras rstrip(). Solo ignora blanco final completo; importan mayúsculas, blanco inicial, espacios dentro de `Valid`/`Invalid` y salida extra. Imprimir exactamente `Valid` o `Invalid`, sin tolerancia numérica.

## Ejemplos

### Ejemplo 1

Entrada:

```
1 2 3
2 3 3
5 4 4
7 2 6
```

Salida:

```
Valid
```

## Solución

La primera recta es A + t·AB y la segunda pasa por C con dirección CD,
ambas recorridas hacia delante. El vuelo es posible exactamente cuando:

- AB · CD = 0, el giro es un ángulo recto;
- AC · (AB × CD) = 0, las dos rectas están en un plano y, al ser
  perpendiculares, se cortan en un punto P;
- P = A + t·AB con t = (AC · AB) / |AB|² (el pie de la segunda recta en
  la primera, pues CD ⊥ AB) no está antes de B: AC · AB ≥ |AB|²;
- C no está antes de P en la segunda recta: (C − P) · CD = AC · CD ≥ 0,
  porque la parte de C − P a lo largo de AB es ortogonal a CD.

El producto mixto coincide, salvo el signo, con el determinante de
AB, AC y AD. El determinante es afín en cada punto, así que el
máximo absoluto se alcanza en los vértices del cubo y vale
1,6·10¹⁹. Este valor excede el rango de los enteros con signo de
64 bits. Las versiones sencillas de C++ y Rust usan enteros de
128 bits, mientras que Go y Java usan enteros grandes.

En el ejemplo propio AB=(1,1,0), CD=(2,-2,2), giro P=(4,5,3), después de B. C=P+CD/2 y D=P+3 CD/2 respetan el orden; direcciones perpendiculares, luego Valid.

Doce coordenadas acotadas requierenO(1) trabajo/estado numérico, incluidos enteros grandes de dimensión fija. I son bytes de entrada, lecturaO(I): ambos Python y Rust sencillo retienen entrada/tokens completos,O(I). Scanner sencillo Java tiene cota conservadoraO(I), constante en entrada corta común. C++/Go y Java/Rust optimizados usan E/S acotada/coordenadas fijas,O(1)espacio. No confundir búfer con aritmética constante. Productos escalares≤12000000000000 en valor absoluto, componentes cruzados≤8000000000000, mixto≤16000000000000000000: requieren 128 bits con signo o enteros grandes.

## Soluciones optimizadas

Java divide cada coordenada de AC entre 65 536 y acumula por
separado las contribuciones del cociente y del resto. Cada componente
de AB × CD tiene valor absoluto de hasta 8·10¹², así que las dos sumas
H y L caben en 64 bits con signo. El producto mixto es cero si y solo
si L es divisible entre 65 536 y H + L / 65 536 es cero.

Python optimizado inserta aritmética escalar local en vez de funciones vectoriales, listas temporales,zip y sum. Rechaza ángulo incorrecto y comprueba ambos órdenes ANTES del mixto; la base comprueba coplanaridad antes del orden. Lee sys.stdin.buffer con map perezoso, pero read().split() aún retieneO(I) máximo. Mismo criterio exacto entero. Pares base.093 s/520 KB y optimizado.078 s/472 KB son observaciones individuales, no prueba de aceleración repetible ni asintótica.

**Envíos de Timus**

- Versiones sencillas · G++ 13.2 x64, №11318402 · Java 1.8, №11318403 · Python 3.12 x64, №11318407 · Rust 1.75 x64, №11318409.
- Versiones optimizadas · Java 1.8, №11318393 · Python 3.12 x64, №11318399.

**Envíos de las versiones sencillas en Timus**

G++ 13.2 x64 №11318402 · Java 1.8 №11318403 · Python 3.12 x64 №11318407 · Rust 1.75 x64 №11318409 · Go 1.14 x64 №11322396.

Rust calcula los productos escalares con 64 bits y amplía el producto triple escalar a 128 bits. Rust 1.75 x64, envío 11323329. Tiempo 0,015 → 0,046 s, memoria 232 → 48 KB.

## Notas por lenguaje

C++ usa__int 128 para mixto; Go math/big.Int y Java sencillo BigInteger amplían solo esa cuenta. Rust sencillo usa vectoresi 128 y read_to_string completo; Rust optimizado usai 64 para escalares/i 128 para mixto, lector native 1024 bytes y 12 coordenadas, EOF completa último entero y detecta escritura corta. Java optimizado usa BufferedInputStream y base 65536:|AC_i|≤2000000,|q_i|≤30 y|r_i|≤65535 con truncamiento. Así|H|≤720000000000000,|L|≤1572840000000000000 caben en long incluso con restos negativos. Total 65536*H+L es cero siL%65536==0 yH+L/65536==0. Sin coma flotante ni epsilon.

Cuatro bases(C++,Go,Java,Rust) solo corrigen comentario de 5*10^19 a 1.6*10^19; código ejecutable intacto. IDs/medidas siguen HISTÓRICOS de bytes anteriores: requieren NUEVOS Accepted exactos. Otras cuatro fuentes y bases significativas conservadas. La aprobación Rust previa vincula AMBOS baseRust y referenciaC++ anteriores: no se aplica tras cambiar bytes/Checking hasta nuevos Accepted y revisión individual. Pasar pruebas locales no crea aprobación de bytes nuevos.

[Criterios comunes](../../RATING_CRITERIA.md): top 10 O top 15% ordinario;1–10 EXACTOS lo sustituyen por referencia 1/2/3,margen 15% y mínimo un tic. Nuestra memoria<1024 KB exime memoria; si no, ambas. Excluir autor propio y externos<0.015 s ANTES de cohorte; elevar solo nuestros menores tiempos. Sin primer puesto separado,30% mejora o corteID. Filas históricas:C++tiempo 1/72 pasa; Go 2 EXACTOS, SEGUNDO#10871477 a 0.031 s/1276 KB, límites 0.046 s/1467.40 KB, propio 0.031 s/1168 KB pasa AMBAS. Java 11 exactos usa ordinario:base tiempo 10/12 y memoria 9/12 TOP 10, rápida tiempo 2/12 con 360 KB solo tiempo. Python 43 exactos usa cohorte actual ordinaria:base tiempo 10/48 y rápida 1/48 con 520/472 KB pasan solo tiempo. Números no proporcionan Accepted de comentarios cambiados. Rust sin rivales incluso fallback: rango DESCONOCIDO; aprobación previa pendiente de Accepted nuevo de candidato/referencia. Conserva estrella optimizada sin afirmar fallo medido.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [2099_geometry.cpp](2099_geometry.cpp) | G++ 13.2 x64 | geometry | O(I) input + O(1) arithmetic; O(1) space | AC | 0.015 s | 112 KB | 11333987 |
| [2099_geometry.go](2099_geometry.go) | Go 1.14 x64 | geometry | O(I) input + O(1) arithmetic; O(1) space | AC | 0.031 s | 1136 KB | 11333431 |
| [2099_geometry.java](2099_geometry.java) | Java 1.8 | geometry | O(I) input + O(1) arithmetic; O(I) space | AC | 0.125 s | 1668 KB | 11333989 |
| [2099_geometry.py](2099_geometry.py) | Python 3.12 x64 | geometry | O(I) input + O(1) arithmetic; O(I) space | AC | 0.093 s | 520 KB | 11318407 |
| [2099_geometry.rs](2099_geometry.rs) | Rust 1.75 x64 | geometry | O(I) input + O(1) arithmetic; O(I) space | AC | 0.031 s | 228 KB | 11333994 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [2099_geometry_optimized.java](2099_geometry_optimized.java) | Java 1.8 | geometry | O(I) input + O(1) arithmetic; O(1) space | AC | 0.093 s | 360 KB | 11318393 |
| [2099_geometry_optimized.py](2099_geometry_optimized.py) | Python 3.12 x64 | geometry | O(I) input + O(1) arithmetic; O(I) space | AC | 0.078 s | 472 KB | 11318399 |
| [2099_geometry_optimized.rs](2099_geometry_optimized.rs) \* | Rust 1.75 x64 | geometry | O(I) input + O(1) arithmetic; O(1) space | AC | 0.046 s | 48 KB | 11323329 |

\* Rango Rust desconocido por falta de rivales. Marcador conservado; aprobación previa espera nuevos Accepted de candidato/referencia, no es fallo numérico medido.

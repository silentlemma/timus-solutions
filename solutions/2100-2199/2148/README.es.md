# 2148. Rebotar un disparo en un tanque redondo entre dos jugadores equidistantes

[Timus 2148](https://acm.timus.ru/problem.aspx?space=1&num=2148) · dificultad 491 · geometry

Problema original de Kirill Meshcheryakov, del Concurso por Equipos de Programación de los Urales 2019.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Verificación actual del código fuente.** Las tablas actuales vinculan los archivos revisados con envíos Accepted cuyo código está verificado. Las notas anteriores sobre envíos pendientes o filas históricas describen el estado previo al reenvío; sus afirmaciones de espera de Accepted quedan sustituidas por esta verificación. El tiempo y la memoria de cada fila actual proceden de su único envío indicado. Las versiones sencillas separadas se conservan por claridad y no son objetivos de optimización.

## Tarea

Un tanque redondo tiene centro C y radio r. Dos jugadores A y B están
fuera de él a la misma distancia de C. Hallar un punto del borde del
tanque en el que un disparo desde A rebote hacia B, con el ángulo de
incidencia igual al de reflexión y sin ninguna parte del camino dentro
del tanque; un disparo rasante por una tangente no cuenta. Imprimir
"No way" si no existe. Los límites son 0.5 segundos y 256 MB.

## Entrada

Tres líneas de enteros:cx cy r; ax ay; bx by. Coordenadas de valor absoluto≤3000, radio POSITIVO 1≤r≤3000. A y B son posiciones DISTINTAS estrictamente exteriores y equidistantes de C. Son garantías esenciales para la bisectriz y viabilidad estricta.

## Salida

Imprimir No way si imposible, o dos coordenadas finitas en una línea. Nueve decimales fijos NO son requisito del problema. Las cinco bases,C++ y Python optimizados emiten nueve; Java optimizado usa Double-to-string ordinario con otra cantidad de dígitos o notación científica. Todo formato debe cumplir tolerancias geométricas.

## Evaluación

checker.py local compara No way como dos tokens sensibles a mayúsculas si referencia/guardado declara imposible; esta rama NO prueba imposibilidad por sí sola. Un punto exige dos números finitos,error radial absoluto≤10⁻⁶,diferencia absoluta angular≤10⁻⁶ radianes,cosenos estrictamente positivos con normal exterior,ambos rayos fuera de tangente y direcciones de jugadores a lados opuestos de normal. Proyección exterior admite 10⁻⁶ de holgura; coseno estricto rechaza tangencia. Tokens son más permisivos que una línea original. Veredictos de referencia necesitan validación independiente; no se compara número de decimales.

## Ejemplos

### Ejemplo 1

Entrada:

```
4 6 2
1 0
7 0
```

Salida:

```
4.000000 4.000000
```

### Ejemplo 2

Entrada:

```
0 0 2
-6 -2
-2 6
```

Salida:

```
-1.788854 0.894427
```

## Solución

Como |A − C| = |B − C|, la figura es simétrica respecto a la bisectriz
del ángulo ACB, y el punto de esa bisectriz P = C + r · w / |w|, con
w = A + B − 2C, refleja A hacia B: la normal en P es la propia
bisectriz. El camino A → P queda fuera del tanque sin ser tangente exactamente
cuando A está estrictamente más allá de la tangente en P, es decir,
(A − C) · w > r · |w|; por simetría lo mismo vale entonces para B. Con
igualdad el disparo roza la tangente, y w = 0 significa que A y B están
enfrentados, lo que hace 0 el lado izquierdo.

Si la condición falla, tampoco hay otro punto: los puntos del borde
visibles desde A forman un arco alrededor de la dirección de A, los
visibles desde B otro alrededor de la de B, y cuando el punto de la
bisectriz no está estrictamente dentro de ambos arcos, sus interiores no
se solapan.

Primero viabilidad entera. Equidistancia da(A−C)·w=|w|²/2, equivalente estricto a|w|²>4 r²; igualdad es tangencia y w=0 oposición. Componente|w|≤12000,|w|²≤288000000,|(A−C)·w|≤144000000 y su cuadrado≤20736000000000000<2⁶³:enteros nativos seguros. Raíz solo en rama viable.

El PUNTO MEDIO DE CUERDA AB es M=(A+B)/2, sobre la bisectriz; una bisectriz infinita no tiene ese punto medio,y M no es punto reflejado P. Si viable,|M−C|>r y P=C+r(M−C)/|M−C| está estrictamente entre C y M. Se corrige comentario inglés Python optimizado con ese hecho e identidad de producto escalar; AST ejecutable igual, pero nuevos bytes requieren nuevo Accepted exacto.

Ejemplo propio 1:C=(4,6),r=2,A=(1,0),B=(7,0),w=(0,−12),P=(4,4). Ejemplo 2:A=(−6,−2),B=(−2,6),C=(0,0),r=2 produce respuesta válida guardada a seis decimales(−1.788854,0.894427). Ejemplos y programas pueden diferir en dígitos.

I son bytes de entrada,tiempo completo O(I+1),geometría O(1) palabras. Lectores nativos de flujo tienen almacenamiento acotado para siete campos acotados; Java optimizado 4096 bytes entrada,C++64 salida. Python/Rust completos usan pico O(I),no constante ante relleno arbitrario de blancos. Con campos canónicos todo O(1). Cinco sencillas y comentarios explicativos preservados; solo un comentario inglés incorrecto cambia.

## Soluciones optimizadas

C++/Python optimizados usan prueba estricta equivalente de longitud cuadrada antes de P. C++ redondea coordenadas por 10⁹ a 64 bits con signo y emite dígitos enteros/fraccionarios,sin printf flotante. |coordenada|≤|coordenada C|+r≤6000,escala≤6·10¹²,64 bytes bastan. Java optimizado conserva prueba básica dot/cuadrados,sustituye Scanner con lector real recargable 4096 bytes y String.format(Locale.US,...) por conversión ordinaria; EOF inmediatamente tras último dígito funciona.

Base Java actual queda didáctica. Optimizado Accepted#11328635:0.109 s/504 KB; comparación histórica guardada base#11295013:0.14 s/1800 KB. Tabla simple ACTUAL registra aparte#11329309:0.14 s/1812 KB. Python optimizado histórico#11324242:0.093 s/444 KB frente a sencillo#11295012:0.093 s/524 KB; bytes del comentario nuevo esperan Accepted,no se renombran métricas anteriores como nueva prueba. C++ sencillo 0.031 s/144 KB y optimizado 0.015 s/100 KB mantienen IDs propios. Bases claras Go/Python/Rust ya cubren conjuntos rápidos sin duplicados.

## Notas por lenguaje

Los [criterios compartidos](../../RATING_CRITERIA.md):top 10 O top 15% ordinario para toda familia,empates compartidos,porcentajes arriba. Con 1–10 rivales del compilador EXACTO,referencia 1/2/3 más 15% y al menos un tick mostrado SUSTITUYE puestos. Memoria NUESTRA<1024 KB omite memoria;si no,AMBAS. Excluir nuestro autor y tiempos ajenos<0.015 s ANTES de elegir cohorte;suelo solo a nuestros tiempos menores. Sin primer puesto aparte,30% de mejora,ID/fecha o admisión sin rivales.

Java tiene SIETE rivales exactos 1.8,TERCERO#9138124,0.140 s/1168 KB,límites 0.1610 s/1343.20 KB. Base#11329309 a 0.14 s/1812 KB cumple tiempo pero FALLA memoria;optimizado 504 KB solo tiempo cumple. Se elimina afirmación Java base admitida. Go tiene UN exacto 1.14,#10900137,0.031 s/1052 KB,límites 0.046 s/1209.80 KB;nuestro 0.031 s/1136 KB cumple AMBAS. Rust tiene UN exacto 1.75,#11166864,0.046 s/512 KB;límite temporal 0.062 s admite 0.015 s/248 KB,memoria omitida.

C++ base 144 KB solo tiempo 40/56 falla,optimizado 100 KB tiempo 1/56 cumple. Python simple 524 KB ya cumple tiempo 5/25,memoria omitida pese a 15/25 en memoria. Optimizado anterior 444 KB también 5/25,pero comentario nuevo requiere nuevo Accepted exacto;la base cubre actualmente. No cambian estrellas ni registro cualitativo. Evidencia C++ optimizado es vínculo verificado con normalización de saltos;bases C++/Go/Python son archivos Accepted verificados,no nuevos recibos idénticos inventados.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2148_geometry.cpp](2148_geometry.cpp) | G++ 13.2 x64 | geometry | O(I+1) | AC | 0.031 s | 144 KB | 11295009 |
| [2148_geometry.go](2148_geometry.go) | Go 1.14 x64 | geometry | O(I+1) | AC | 0.031 s | 1136 KB | 11295011 |
| [2148_geometry.java](2148_geometry.java) | Java 1.8 | geometry | O(I+1) | AC | 0.14 s | 1812 KB | 11329309 |
| [2148_geometry.py](2148_geometry.py) | Python 3.12 x64 | geometry | O(I+1) | AC | 0.093 s | 524 KB | 11295012 |
| [2148_geometry.rs](2148_geometry.rs) | Rust 1.75 x64 | geometry | O(I+1) | AC | 0.015 s | 248 KB | 11329298 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2148_geometry_optimized.cpp](2148_geometry_optimized.cpp) | G++ 13.2 x64 | geometry | O(I+1) | AC | 0.015 s | 100 KB | 11315372 |
| [2148_geometry_optimized.py](2148_geometry_optimized.py) | Python 3.12 x64 | geometry | O(I+1) | AC | 0.078 s | 492 KB | 11333501 |
| [2148_geometry_optimized.java](2148_geometry_optimized.java) | Java 1.8 | geometry | O(I+1) | AC | 0.109 s | 504 KB | 11328635 |

**Procedencia de mediciones.** Se conservan pares ID/tiempo/memoria. Fila Python optimizada describe Accepted histórico anterior a corregir comentario y requiere Accepted exacto nuevo;AST ejecutable igual no sustituye juez. Otros siete archivos intactos;admisión actual sigue [criterios compartidos](../../RATING_CRITERIA.md).

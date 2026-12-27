# 1562. Piña transgénica

[Timus 1562](https://acm.timus.ru/problem.aspx?space=1&num=1562) · dificultad 402 · geometry

Problema original de Denis Musin, del XII Campeonato de Programación de la Universidad Estatal de los Urales, 6 de octubre de 2007.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Una piña es un elipsoide de revolución alargado de anchura a y altura b
(1 ≤ a < b ≤ 100, en centímetros). Se tumba de lado y se corta
perpendicularmente a su eje en n trozos del mismo grosor
(1 ≤ n ≤ 100). Un centímetro cúbico pesa un gramo. Hay que imprimir el
peso de cada trozo en el orden en que se corta, con precisión de un
microgramo.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

a, b y n en una línea; a y b pueden ser fraccionarios.

## Salida

n líneas, una masa en gramos por línea, con precisión de un microgramo. Las implementaciones imprimen seis cifras fraccionarias, que bastan; ese número exacto de cifras no es un requisito de salida.

## Evaluación

El comprobador específico compara cada masa en gramos con una referencia Decimal independiente de 60 cifras de trabajo. Para la pieza i desde cero, la integral da `pi*a²*b*(3*n²-3*(2*i+1-n)²-1)/(12*n³)`. El coeficiente positivo evita restar volúmenes acumulados ya redondeados. Admite error absoluto de como máximo 0.000001 g, con solo 1e-40 g adicional por aritmética de referencia; la masa nunca multiplica la tolerancia. Se exigen n líneas con una masa decimal finita por línea. Se ignoran los espacios alrededor de cada masa y el espacio en blanco final. Se admite la notación científica ordinaria; los guiones bajos y otras sintaxis no decimales se rechazan antes de convertir a Decimal. `python tests/test_checker.py` comprueba la frontera del microgramo y rechaza un error de 0.2 g en una pieza grande que la antigua comparación relativa aceptaba.

## Ejemplos

### Ejemplo 1

Entrada:

```
12.5 31.25 5
```

Salida:

```
265.890003
634.045392
756.763855
634.045392
265.890003
```

## Solución

Se pone el eje a lo largo de z con el centro en 0. La sección a la
altura z es un círculo de radio (a/2)·√(1 − (2z/b)²), así que su área
es π·a²/4·(1 − 4z²/b²). Su integral de 0 a z,

V(z) = π·a²/4·(z − 4z³/(3b²)),

da el trozo entre los cortes z₁ y z₂ como V(z₂) − V(z₁), con los cortes
en −b/2 + b·i/n. La piña entera pesa π·a²·b/6, la suma de todos los
trozos. `O(n)`.

La función de volumen V es una integral orientada normalizada por V(0) = 0. Por debajo del centro V(z) es negativa: volume en los comentarios se usa en este sentido firmado de primitiva. Una pieza física tiene extremos ordenados z₁ < z₂ y masa positiva V(z₂) − V(z₁). Tomar el valor absoluto de cada integral de extremo sería incorrecto.

Detalles a tener en cuenta:

- a es la anchura completa, no el radio;
- las medidas pueden ser fraccionarias (la prueba 05 y el ejemplo);
- al resolver empates tras redondear, el generador debe mantener 1 ≤ a < b
  (gen1/gen4; semilla de regresión 1318341 en modo 1);
- los trozos de los extremos de una piña larga y fina pesan solo
  centésimas de gramo, y también necesitan seis cifras (prueba 04).

La fórmula requiere O(n) trabajo aritmético y O(1) estado numérico. La salida tiene Z = O(n) caracteres por dimensiones acotadas y precisión fija. Java y Rust sencillo retienen la respuesta O(Z); C++, Go y Python sencillos emiten con búferes habituales acotados. Go optimizado guarda la respuesta en2048bytes fijos, suficientes para100rodajas, y lee con256bytes rellenables. Los lectores completos Python/Rust añaden O(I) bytes retenidos. Procesar la entrada cuesta O(I), aparte de la fórmula.

## Soluciones optimizadas

La versión Go normaliza la coordenada vertical al intervalo [−1, 1]. Para una rodaja de centro m y semiancho h, la media del cuadrado de la coordenada es m² + h²/3. Para obtener el peso, se resta esa media de uno y se multiplica por el grosor y por el área del disco central. Se redondea a microgramos enteros y se formatea con seis cifras decimales en un búfer fijo. syscall.Read y syscall.Write usan los descriptores estándar, repiten llamadas interrumpidas y completan escrituras parciales.

Compromiso medido de Go: sencillo registra0.031s/1100KB; fórmula normalizada,0.031s/288KB. El tiempo registrado es igual y la memoria baja812KB. La fórmula del punto medio evita restar primitivas cercanas y el formato manual de microgramos evita formato general por línea; ambos mantienen O(n)trabajo. Estas ejecuciones no demuestran aceleración. Con memoria optimizada inferior a1024KB el criterio actual compara solo tiempo.

Java optimizado sustituye Scanner por FastInput con búfer fijo para las dimensiones decimales y el número de piezas. Conserva la primitiva, String.format por pieza y el StringBuilder de toda la respuesta. El par actual ligado al código es más rápido y usa menos memoria que Java didáctico. Las mediciones del programa completo no aíslan el efecto del análisis; tiempos distintos de los mismos bytes también muestran variación del juez. Las tablas indican los envíos y mediciones actuales.

## Notas por lenguaje

Rigen los [criterios comunes](../../../docs/RATING_CRITERIA.md): diez primeros o 15% superior para las cinco familias; con menos de 1024 KB solo tiempo. Si hay 1–10 rivales elegibles en el compilador exacto, se sustituyen puestos por la primera/segunda/tercera referencia robusta y 15% de tolerancia, con al menos un tick mostrado en tiempo. Se excluyen rivales menores de 0.015 s antes de seleccionar la muestra; el tiempo propio menor de 0.015 s se eleva a 0.015 s. Los empates comparten puesto. Se aplican los [criterios comunes](../../../docs/RATING_CRITERIA.md). La memoria estrictamente inferior a 1024 KB queda exenta; en otro caso se comparan ambas métricas. Las muestras pequeñas del mismo compilador usan la referencia designada y el límite temporal con tick. Una base admisible cubre su familia sin duplicados.

La cobertura admisible reutiliza las bases legibles C++, Go, Python y Rust. Java queda cubierto por su implementación optimizada distinta. Java básico se conserva para enseñanza aunque sus propias mediciones no alcancen el objetivo numérico. Los roles y las pruebas pertenecen a cada fuente: la admisión optimizada no se transfiere a Java básico. Las filas actuales no tienen marcadores obsoletos de objetivo.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1562_geometry.cpp](1562_geometry.cpp) | G++ 13.2 x64 | geometry | O(n) | AC | 0.015 s | 156 KB | 11287681 |
| [1562_geometry.go](1562_geometry.go) | Go 1.14 x64 | geometry | O(n) | AC | 0.031 s | 1100 KB | 11287682 |
| [1562_geometry.java](1562_geometry.java) | Java 1.8 | geometry | O(n) | AC | 0.109 s | 2072 KB | 11287687 |
| [1562_geometry.py](1562_geometry.py) | Python 3.12 x64 | geometry | O(n) | AC | 0.093 s | 424 KB | 11287683 |
| [1562_geometry.rs](1562_geometry.rs) | Rust 1.75 x64 | geometry | O(n) | AC | 0.015 s | 268 KB | 11287689 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1562_geometry_optimized.go](1562_geometry_optimized.go) | Go 1.14 x64 | geometry | O(n) | AC | 0.031 s | 288 KB | 11311208 |
| [1562_geometry_optimized.java](1562_geometry_optimized.java) | Java 1.8 | geometry | O(n) | AC | 0.093 s | 1108 KB | 11345886 |

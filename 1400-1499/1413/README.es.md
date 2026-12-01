# 1413. Saltador marciano

[Timus 1413](https://acm.timus.ru/problem.aspx?space=1&num=1413) · dificultad 180 · simulation

Problema original de Stanislav Vasiliev, del Campeonato de la Universidad Estatal de los Urales, 29 de octubre de 2005.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un vehículo se maneja con un teclado numérico: cada tecla de 1 a 9
salvo el 5 da un salto de exactamente un metro en la dirección de esa
tecla vista desde el 5 central (8 es norte, 6 este, 9 noreste, etc.),
el 5 toma una muestra del suelo y el 0 hace que el vehículo se
autodestruya. Dadas hasta 10⁶ pulsaciones, hay que imprimir dónde
termina el vehículo: en el primer 0 o, si no hay ninguno, tras la
última tecla. La respuesta es el desplazamiento al este y al norte, con
un error absoluto o relativo de como mucho 10⁻¹⁰.

Límite de tiempo: 0.5 segundos. Límite de memoria: 64 MB.

## Entrada

Las cifras de las teclas pulsadas.

## Salida

X e Y, el desplazamiento al este y al norte.

## Evaluación

Las pruebas del repositorio comparan tokens numéricos con |resultado-referencia| <= 0.0000000002·max(1,|referencia|), rechazan valores no finitos y comparan exactamente los tokens no numéricos.

## Ejemplos

### Ejemplo 1

Entrada:

```
1236987412369870234567890123456789
```

Salida:

```
1.0000000000 0.0000000000
```

## Solución

Se cuenta cuántas veces se pulsó cada tecla antes del primer 0. Un
salto recto mueve un eje un metro entero y uno diagonal mueve ambos
ejes 1/√2, así que el punto final en cada eje es (suma recta) + (suma
diagonal) / √2, calculado a partir de sumas enteras. Contar evita el
redondeo en cada salto, pero la multiplicación y la suma finales en
coma flotante y la salida con diez decimales todavía redondean; el
error absoluto puede superar ligeramente 10⁻¹⁰. `O(n)`.

Detalles a tener en cuenta:

- las teclas después del primer 0 se ignoran (pruebas 01, 05, gen2);
- un salto diagonal mide un metro, no √2 (prueba 04);
- las coordenadas diagonales son irracionales, por lo que contar no
  hace exactas las coordenadas finales (prueba 04);
- leer un millón de caracteres con una llamada de entrada lenta por cada
  uno puede llevarse buena parte de los 0.5 segundos, así que las
  soluciones leen tokens enteros, líneas o toda la entrada de una vez.

## Soluciones optimizadas

`1413_simulation_optimized.java`. Java conserva contadores enteros de direcciones del teclado y se detiene en el primer cero, leyendo bloques de 4096 bytes. Cada coordenada es straight+diagonal/sqrt(2). Representa el coeficiente por C/10^18, C=707106781186547524=floor(10^18/sqrt(2)), y emite dieciocho decimales con enteros. Dividir C en 707106781*10^9+186547524 mantiene los productos en long; floorDiv/floorMod conservan signo y préstamo cerca de cero. Hasta 10^6 movimientos, el error es menor que 1e-12 frente al límite 1e-10, sin conversión double. Es una constante matemática definida, no respuestas guardadas. Tiempo O(I) en bytes leídos y almacenamiento auxiliar fijo. Conserva la base corta de coma flotante.

Accepted exacto Java 1.8 #11327528: 0.093 s / 376 KB. Comparación guardada del grupo de compiladores del 2026-11-20: tiempo 3/49, memoria 1/49. Bajo 1024 KB la admisión estricta solo usa tiempo: diez primeros o 15% superior, con empates compartidos y corte porcentual redondeado hacia arriba. Tiempo 3/49 cumple el criterio común de sólo tiempo; la fila sin asterisco es correcta, sin meta separada de primer puesto en ambas métricas. El registro optimizado documentado antes #11307336 era 0.109 s / 936 KB; es un par histórico distinto, no la medición actual de este fuente. Las bases didácticas permanecen intactas.

- `1413_simulation_optimized.java`: 0.093 s / 376 KB; base didáctica conservada `1413_simulation.java`: 0.093 s / 5804 KB.

La solución optimizada en Go cuenta las teclas en un búfer reutilizable
de 4 KB en lugar de leer de una vez a memoria las hasta 10⁶ pulsaciones:
{1413_simulation_optimized.go}.

La solución optimizada en Python lee la entrada en trozos de 8 KB y
cuenta los dígitos de cada trozo con `bytes.count`, en lugar de leer de
una vez a memoria las hasta 10⁶ pulsaciones; tras el primer 0 el resto
de la entrada se lee pero no se cuenta: {1413_simulation_optimized.py}.

La solución optimizada en Rust cuenta las teclas en un búfer
reutilizable de 4 KB en lugar de leer de una vez las hasta 10⁶
pulsaciones en un vector: {1413_simulation_optimized.rs}.

### Mejora medida

Las reducciones siguientes son observaciones históricas emparejadas, no una regla de admisión por mejora del 30%. Se conservan los pares originales y las bases. Una reducción negativa significa mayor coste; la admisión actual sigue los criterios comunes.

- `1413_simulation_optimized.go`: reducción de tiempo +0.00%; reducción
  de memoria +68.46%; base: `1413_simulation.go`.

- `1413_simulation_optimized.py`: reducción de tiempo +16.13%; reducción
  de memoria +82.94%; base: `1413_simulation.py`.

- `1413_simulation_optimized.rs`: reducción de tiempo +0.00%; reducción
  de memoria +88.58%; base: `1413_simulation.rs`.

`1413_simulation_optimized.cpp`. Cuenta las teclas de dirección en bloques reutilizables de 8 KB y deja de contar en el primer cero. Conserva los nueve contadores y combina una vez las contribuciones enteras axiales y diagonales, con factor sqrt(1/2) para las diagonales. Tiempo O(n), espacio auxiliar O(1), sin guardar toda la entrada en una cadena.

Frente a `1413_simulation.cpp`: tiempo 0.015 s → 0.015 s; memoria 1832 KB → 92 KB.

## Notas por lenguaje

Todas las fuentes usan O(1) contadores de dirección, pero difiere la entrada retenida por las bases: C++/Go/Rust conservan palabra o flujo completo, Python entrada completa y prefijo anterior al cero, con pico O(I). Java conserva una línea, O(línea más larga), potencialmente O(I). Las optimizadas usan bloques acotados reutilizables, Go/Rust/Java de 4 KiB y C++/Python de 8 KiB, con espacio auxiliar O(1); el recorrido es O(I) en bytes leídos. Algunas siguen leyendo tras cero sin contar teclas posteriores.

Las bases flotantes combinan contadores enteros axiales/diagonales una vez y redondean; contar no elimina el error final de cálculo/salida. Java optimizada usa el coeficiente fijo documentado y dieciocho decimales; los demás lenguajes optimizados mantienen coordenadas flotantes. Precisión numérica y admisión de clasificación son afirmaciones distintas.

Los [criterios comunes](../../RATING_CRITERIA.md) ignoran memoria sólo estrictamente bajo 1024 KB, excluyen rivales menores de 0.015 s y sólo aplican suelo a nuestro tiempo. Cumplen C++ optimizado tiempo 1/62 y Java 3/49; las bases C++/Java incumplen memoria 24/62 y 21/49. Go tiene un rival exacto: optimizado de 1008 KB cumple tiempo 0.031 s, base de 3196 KB incumple memoria 1113.20 KB. Python tiene diez rivales exactos: ambos cumplen tiempo de tercera referencia 0.19665 s; base de 3072 KB también cumple memoria 3252.20 KB y optimizada de 524 KB ignora memoria. Rust sin rivales actuales usa comparación alternativa con dos resultados antiguos elegibles y ambas versiones cumplen. Los pares históricos no son excepciones por mejora.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1413_simulation.cpp](1413_simulation.cpp) | G++ 13.2 x64 | simulation | O(n) | AC | 0.015 s | 1832 KB | 11307301 |
| [1413_simulation.go](1413_simulation.go) | Go 1.14 x64 | simulation | O(n) | AC | 0.015 s | 3196 KB | 11286093 |
| [1413_simulation.java](1413_simulation.java) | Java 1.8 | simulation | O(n) | AC | 0.093 s | 5804 KB | 11307330 |
| [1413_simulation.py](1413_simulation.py) | Python 3.12 x64 | simulation | O(n) | AC | 0.093 s | 3072 KB | 11286094 |
| [1413_simulation.rs](1413_simulation.rs) | Rust 1.75 x64 | simulation | O(n) | AC | 0.015 s | 2136 KB | 11286097 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1413_simulation_optimized.go](1413_simulation_optimized.go) | Go 1.14 x64 | simulation | O(n) | AC | 0.015 s | 1008 KB | 11307331 |
| [1413_simulation_optimized.java](1413_simulation_optimized.java) | Java 1.8 | simulation | O(I) time; O(1) auxiliary space | AC | 0.093 s | 376 KB | 11327528 |
| [1413_simulation_optimized.py](1413_simulation_optimized.py) | Python 3.12 x64 | simulation | O(n) | AC | 0.078 s | 524 KB | 11307334 |
| [1413_simulation_optimized.rs](1413_simulation_optimized.rs) | Rust 1.75 x64 | simulation | O(n) | AC | 0.015 s | 244 KB | 11307332 |
| [1413_simulation_optimized.cpp](1413_simulation_optimized.cpp) | G++ 13.2 x64 | simulation | O(n) | AC | 0.015 s | 92 KB | 11326635 |

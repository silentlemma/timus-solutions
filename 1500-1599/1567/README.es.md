# 1567. Coste de escritura con teclado

[Timus 1567](https://acm.timus.ru/problem.aspx?space=1&num=1567) · dificultad 41 · implementation

Problema original de Denis Musin, del XII Campeonato de Programación de la Universidad Estatal de los Urales, 6 de octubre de 2007.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Se escribe un mensaje de como mucho 1000 caracteres en un teléfono
sin texto predictivo. Cada pulsación cuesta un rublo. Un carácter
requiere tantas pulsaciones como su lugar en su tecla:

| tecla | caracteres |
|-----|------------|
| 1 | a b c |
| 2 | d e f |
| 3 | g h i |
| 4 | j k l |
| 5 | m n o |
| 6 | p q r |
| 7 | s t u |
| 8 | v w x |
| 9 | y z |
| 0 | . , ! |
| # | espacio |

El eslogan tiene palabras en minúsculas, espacios, comas, puntos y
signos de exclamación. Hay que imprimir su precio.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

El eslogan en una línea.

## Salida

El número de pulsaciones.

## Evaluación

Las pruebas comparan toda la salida quitando solo blancos finales. Emita un entero de precio; blancos iniciales, texto interno y tokens extra son significativos. Los espacios del eslogan cuestan una pulsación y no deben recortarse, aparte del tratamiento de blancos de salida.

## Ejemplos

### Ejemplo 1

Entrada:

```
az, !  cab
```

Salida:

```
17
```

## Solución

Una tabla asigna a cada carácter su lugar en su tecla, contando desde 1,
y la respuesta es la suma sobre la línea. La línea se lee entera, ya que
los espacios también cuestan una pulsación. `O(n)`.

Detalles a tener en cuenta:

- la tecla 9 solo tiene y y z, así que z cuesta 2 (prueba 03);
- el espacio es un carácter aparte en la tecla #, una pulsación cada
  uno, también cuando hay dos espacios juntos (prueba 05);
- leer palabra a palabra pierde los espacios.

Con L caracteres, sumar cuesta O(L); grupos fijos o mapas de256entradas ocupan O(1) y el acumulador no supera3000. Quienes leen la línea retienen O(L)entrada.

Espacio de las implementaciones conservadas, incluyendo entrada y salida: C++/Go/Java/Python (básicas): `O(L)`; Rust (básicas): `O(I)`; C++/Go (alternativa separada conservada): `O(1)`; Python (alternativa separada conservada): `O(L)`. I indica bytes de entrada; N cuenta caracteres, L es la longitud de la línea almacenada y B representa los búferes acotados de E/S. Los campos canónicos acotados pueden hacer constante la parte de entrada. El algoritmo matemático y las cotas temporales de las tablas no cambian.

## Soluciones optimizadas

versión optimizada en Python deriva un mapa de256bytes de los grupos. El sencillo ya crea un diccionario y suma una consulta por carácter; no cuenta toda la línea repetidamente. El distinto usa bytes.translate y sum integrado en vez de consultas Python por carácter, conservando un temporal O(L). CR/LF pesan cero. Vacía salida antes de terminar directamente; mapa y salida no cambian trabajo O(L). Se conservan los pares Accepted siguientes.

La versión optimizada en C++ construye una tabla de 256 entradas con las pulsaciones de cada byte permitido y recorre el lema con getchar en lugar de getline. Cada byte requiere una consulta en vez de buscar entre los grupos del teclado. Espacios y signos conservan sus costes especificados.

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

Estas versiones usan los [criterios compartidos](../../RATING_CRITERIA.md) y Accepted del código exacto. Las discusiones anteriores describen ejecuciones y comparaciones históricas, no otra regla vigente. Se conservan las versiones sencillas y las implementaciones anteriores distintas.

versión optimizada en Go también crea el mapa y lee bytes con256bytes rellenables hasta LF o EOF. No analiza entrada numérica; solo convierte a decimal la respuesta no negativa acotada. Búferes y mapa fijos limitan memoria auxiliar.

Comparaciones registradas: C++: igual tiempo con menos memoria; Python: menos tiempo a costa de más memoria; Go: igual tiempo con menos memoria. Son observaciones de mediciones emparejadas del juez, no garantía de aceleración portable.

## Notas por lenguaje

Rigen los [criterios comunes](../../RATING_CRITERIA.md): diez primeros o 15% superior para las cinco familias; con menos de 1024 KB solo tiempo. Si hay 1–10 rivales elegibles en el compilador exacto, se sustituyen puestos por la primera/segunda/tercera referencia robusta y 15% de tolerancia, con al menos un tick mostrado en tiempo. Se excluyen rivales menores de 0.015 s antes de seleccionar la muestra; el tiempo propio menor de 0.015 s se eleva a 0.015 s. Los empates comparten puesto.

Las implementaciones básicas legibles ya proporcionan cobertura que cumple los criterios con fuentes verificadas para Rust; esas familias no necesitan otro archivo rápido. Las tablas conservan el Accepted propio y las mediciones emparejadas de cada implementación restante.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1567_implementation.cpp](1567_implementation.cpp) | G++ 13.2 x64 | implementation | O(n) | AC | 0.015 s | 376 KB | 11287740 |
| [1567_implementation.go](1567_implementation.go) | Go 1.14 x64 | implementation | O(n) | AC | 0.015 s | 1048 KB | 11287743 |
| [1567_implementation.java](1567_implementation.java) | Java 1.8 | implementation | O(n) | AC | 0.093 s | 424 KB | 11287747 |
| [1567_implementation.py](1567_implementation.py) | Python 3.12 x64 | implementation | O(n) | AC | 0.078 s | 380 KB | 11287745 |
| [1567_implementation.rs](1567_implementation.rs) | Rust 1.75 x64 | implementation | O(n) | AC | 0.031 s | 224 KB | 11287750 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|-------|
| [1567_implementation_optimized.cpp](1567_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(n) | AC | 0.015 s | 100 KB | 11303623 |
| [1567_implementation_optimized.py](1567_implementation_optimized.py) | Python 3.12 x64 | implementation | O(n) | AC | 0.062 s | 584 KB | 11335507 |
| [1567_implementation_parsing_optimized.go](1567_implementation_parsing_optimized.go) | Go 1.14 x64 | implementation, parsing | O(n) | AC | 0.015 s | 804 KB | 11328868 |

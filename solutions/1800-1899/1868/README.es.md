# 1868. Evaluar predicciones de medallas para doce nombres ordenados

[Timus 1868](https://acm.timus.ru/problem.aspx?space=1&num=1868) · dificultad 158 · implementation

Problema original de Denis Dublennykh, del Campeonato Abierto de la Universidad Federal de los Urales, 2011.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Se dan doce nombres de equipos por puesto: los primeros cuatro obtienen oro, los siguientes plata y los últimos bronce. Cada persona presenta afirmaciones coherentes de nombre y medalla, incluso para equipos ajenos a la lista. Una afirmación puntúa solo si coinciden nombre completo, mayúsculas/minúsculas y medalla. Cada persona con la puntuación máxima recibe cinco dólares. Calcula el pago total, también si todas las puntuaciones son cero.

Tiempo límite: 1.0 segundo. Memoria límite: 64 MB.

## Entrada

Doce nombres de equipos del primer puesto al duodécimo, luego n
(1 ≤ n ≤ 100) y n pronósticos. Un pronóstico empieza con su número de
apuestas kᵢ, seguido de kᵢ líneas "equipo : medalla" con la medalla
"gold", "silver" o "bronze". Ningún pronóstico da dos medallas a un
equipo ni una misma medalla a más de cuatro equipos. Los nombres tienen
de 1 a 30 letras latinas, guiones bajos, puntos y comas. Cada nombre,
número y apuesta va en su propia línea.

## Salida

Un entero: el pago total en dólares.

## Evaluación

Las pruebas comparan exactamente un token entero de respuesta. Puede variar el espacio alrededor; otro entero, notación decimal, tokens adicionales o salida vacía fallan. No hay tolerancia flotante ni comprobador personalizado.

## Ejemplos

### Ejemplo 1

Entrada:

```
North_A
North_B
North_C
North_D
East_A
East_B
East_C
East_D
West_A
West_B
West_C
West_D
3
3
North_A : gold
East_A : silver
West_A : bronze
4
North_B : gold
East_C : silver
West_D : bronze
Other : gold
3
North_C : silver
East_B : gold
Other : bronze
```

Salida:

```
10
```

## Solución

Los puestos 1–4 son gold,5–8 silver y 9–12 bronze. Solo acierta una apuesta si coinciden el nombre completo sensible a mayúsculas Y la medalla real. Equipos desconocidos y medallas incorrectas aportan cero. Se pagan 5dólares a cada pronosticador con puntuación máxima. Si todas son cero, ganan los n.

k_i es el tamaño del pronóstico i, k=max(k_i), K=sum(k_i), I los bytes de entrada. Consistencia permite cuatro medallas de cada tipo y una por equipo, luego 0≤k_i≤12. Aun con K=0 hay n encabezados. Todos tardan O(I+n+K): solo doce medallistas y nombres de hasta 30 caracteres, por lo que búsqueda ordenada, colisiones hash acotadas y comparación directa con doce tienen cota constante aquí. O(nk) solo no define k y omite pronósticos vacíos.

C++/Go sencillos leen tokens en flujo pero guardan n puntuaciones: O(n) auxiliar más doce nombres cortos. Java sencillo junta TODO en StringBuilder y crea UN StringTokenizer para el texto completo, no uno por línea. Python sencillo divide toda la entrada, Rust retiene String completo; esos tres tienen máximo O(n+I) incluidos puntuaciones y entrada/tokens.

El ejemplo propio tiene puntuaciones 3, 3, 0: dos personas reciben cinco dólares cada una, total 10. La última predicción contiene medallas incorrectas y un equipo ajeno. Los nombres pueden ser solo puntuación; se distingue el caso y la medalla depende del puesto, no del alfabeto. Puntuaciones 0..12, ganadores 1..100 y pago 5..500 caben en enteros ordinarios.

## Soluciones optimizadas

Las variantes compactas retienen mejor puntuación y ganadores online: un máximo nuevo reinicia a uno y un empate incrementa. Inicializarbest=0 también cuenta pronósticos vacíos empatados. Se conservan las bases con lista de puntuaciones.

Java usa un búfer ASCII recargable de1024 bytes en lugar de StringBuilder completo y un único StringTokenizer básico. Mantiene HashMap de doce nombres, compara cadenas completas y crea tokens String cortos. C++ guarda doce nombres de31 bytes, nombre actual31 y medalla7; scanf30/6 y strcmp recorren los doce nombres. El almacenamiento vivo queda acotado con estas longitudes fijas.

Python byte lee y divide toda la entrada, usa claves byte y agrega ganadores online. RequiereO(I+1), no espacio constante; vacía stdout y stderr antes de os._exit(0). C++ tiene igual tiempo registrado y menor memoria que su base; Python byte es más rápido pero usa más memoria y ambos registros Python quedan bajo1024KB. El parser Java reduce entrada retenida; sus métricas reales aparecen en la tabla.

Rust legible ya cumple el objetivo formal. Su adaptador por líneas tiene ahora mayor tiempo con fuente coincidente y pasa al archivo privado con comentario corregido completo y recibo propio. No añade un algoritmo de puntuación distinto. Se conservan todas las bases.

## Notas por lenguaje

Go, Python y Rust legibles ya cubren sus familias según los [criterios compartidos](../../RATING_CRITERIA.md), sin copias optimizadas idénticas. C++ compacto y el parser Java seleccionado aportan las rutas rápidas respectivas; Java básico sigue siendo pedagógico. Solo se ignora memoria estrictamente bajo1024KB; en otro caso se evalúan ambas métricas.

Los registros Python usan CPython3.12, no PyPy. El parser byte guarda toda la entrada dividida,O(I+1). Rust básico retiene entrada completa y vector de puntuaciones,O(I+n). C++/Java compactos guardan nombres/mapa acotados, afirmación actual, contadores online y búferes fijos; Java aún asigna cadenas cortas. Su comentario distingue cada afirmación del pronóstico completo. Cada par de la tabla pertenece al Accepted real de su fuente exacto.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1868_implementation.cpp](1868_implementation.cpp) | G++ 13.2 x64 | implementation | O(I+n+K) time; O(n) space | AC | 0.015 s | 440 KB | 11304080 |
| [1868_implementation.go](1868_implementation.go) | Go 1.14 x64 | implementation | O(I+n+K) time; O(n) space | AC | 0.015 s | 1220 KB | 11290927 |
| [1868_implementation.java](1868_implementation.java) | Java 1.8 | implementation | O(I+n+K) time; O(n+I) space | AC | 0.093 s | 1196 KB | 11290930 |
| [1868_implementation.py](1868_implementation.py) | Python 3.12 x64 | implementation | O(I+n+K) time; O(n+I) space | AC | 0.078 s | 692 KB | 11290928 |
| [1868_implementation.rs](1868_implementation.rs) | Rust 1.75 x64 | implementation | O(I+n+K) time; O(n+I) space | AC | 0.015 s | 536 KB | 11290931 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1868_implementation_optimized.cpp](1868_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(I+n+K) time; O(1) space | AC | 0.015 s | 108 KB | 11305924 |
| [1868_implementation_optimized.java](1868_implementation_optimized.java) | Java 1.8 | implementation | O(I+n+K) time; O(1) space | AC | 0.093 s | 944 KB | 11341153 |
| [1868_implementation_parsing_optimized.py](1868_implementation_parsing_optimized.py) | Python 3.12 x64 | implementation, parsing | O(I+n+K) time; O(I+1) space | AC | 0.062 s | 912 KB | 11329012 |


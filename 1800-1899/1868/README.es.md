# 1868. Concurso de pronósticos

[Timus 1868](https://acm.timus.ru/problem.aspx?space=1&num=1868) · dificultad 158 · implementation

Problema original de Denis Dublennykh, del Campeonato Abierto de la Universidad Federal de los Urales, 2011.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

En la final mundial los cuatro primeros equipos ganan oro, los cuatro
siguientes plata y los cuatro siguientes bronce. Varios veteranos
hicieron pronósticos del tipo "el equipo X gana una medalla de tipo Y",
y Vadik paga cinco dólares a cada veterano con más aciertos. Dados los
doce medallistas en el orden de sus puestos y todos los pronósticos,
¿cuánto paga Vadik?

Límite de tiempo: 1.0 segundo. Límite de memoria: 64 MB.

## Entrada

Doce nombres de equipos del primer puesto al duodécimo, luego n
(1 ≤ n ≤ 100) y n pronósticos. Un pronóstico empieza con su número de
apuestas kᵢ, seguido de kᵢ líneas "equipo : medalla" con la medalla
"gold", "silver" o "bronze". Ningún pronóstico da dos medallas a un
equipo ni una misma medalla a más de cuatro equipos. Los nombres tienen
de 1 a 30 letras latinas, guiones bajos, puntos y comas. Cada nombre,
número y apuesta va en su propia línea.

## Salida

Lo que paga Vadik, en dólares.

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

C++/Java compactos usan O(1) de almacenamiento algorítmico vivo bajo doce nombres de 30 caracteres: apuesta actual, máximo, empates y búferes/mapa acotados. Python/Rust por líneas guardan doce nombres y línea actual/reutilizada, O(B+1) para longitud máxima B; una línea canónica de apuesta ocupa hasta 40 bytes con salto. Python de bytes sigue leyendo y separando TODO: espacio O(I+1), no memoria constante de entrada. Los compactos no guardan n puntuaciones.

El ejemplo propio existente tiene puntuaciones 3,3,0; no empatan tres. Ganan los dos primeros y se pagan 10dólares; el tercero falla medallas y nombra un extraño. Nombres solo de puntuación son legales, importa el caso y las medallas siguen puestos, no orden alfabético. Puntuación 0..12, ganadores 1..100, pago 5..500 caben en enteros ordinarios.

## Soluciones optimizadas

Java compacto usa búfer ASCII recargable de 1024 bytes y conversión directa en vez de TODO el StringBuilder y UN StringTokenizer del sencillo. Mantiene HashMap de doce, igualdad completa y máximo/empates en una pasada. Sigue creando String cortos por token: no se afirma análisis sin asignaciones. Un máximo nuevo reinicia ganadores a 1, igualdad incrementa. Ese invariante vale en los demás compactos; best=0 inicial cuenta correctamente empates de pronósticos vacíos.

C++ compacto usa doce arreglos char de 31 bytes y búferes de 31/7, scanf con límites 30/6 y strcmp contra hasta doce nombres, en lugar de mapa ordenado. Rust compacto reutiliza String, posee doce nombres en Vec y busca con .any(); no es arreglo fijo de pila. Python de texto usa readline() y diccionario de doce. Evitan lista completa de tokens y n puntuaciones. Python de bytes utiliza claves bytes y puntuación en una pasada pero retiene toda la entrada separada; vacía stdout/stderr antes de os._exit(0), cambiando cierre, no coincidencias ni complejidad.

Pares históricos: C++0.015 s/440 KB → 0.015 s/108 KB; Rust0.015 s/536 KB → 0.015 s/212 KB; Java0.093 s/1196 KB → 0.078 s/956 KB. CPython antiguo por líneas 0.093 s/400 KB frente a base 0.078 s/692 KB es menor pero más lento. El otro CPython de bytes 0.062 s/912 KB es más rápido en esa pareja pero mayor. No se deduce beneficio universal ni admisión separada 30%. Todos los sencillos y compactos distintos permanecen, bytes de fuentes y parejas Accepted intactos.

## Notas por lenguaje

Se aplican [criterios comunes](../../RATING_CRITERIA.md): diez primeros O 15% superior, solo tiempo bajo 1024 KB. Con 1–10 rivales elegibles del compilador exacto se usa referencia primera/segunda/tercera prescrita con 15% y al menos un tick mostrado en vez de puestos. Se excluyen tiempos ajenos menores de 0.015 s antes de seleccionar, y se declara el compilador histórico. No hay 30%, primer puesto separado ni mejora 30% sobre base como regla.

C++ tiene 74 rivales actuales: ambos tiempo 1/75 con 440/108 KB pasan por tiempo. Go tiene uno exacto 9217640 de 0.062 s/1300 KB, límites 0.078 s/1495 KB; base intacta0.015 s/1220 KB pasa AMBAS y no necesita copia optimizada. Java tiene 56: sencillo6/57 tiempo pero23/57 memoria a 1196 KB falla; compacto2/57 a 956 KB pasa por tiempo.

CPython tiene ocho exactos. Tercero 11125178 de 0.062 s/832 KB da max(0.07130,0.078)=0.078 s: base 0.078 s/692 KB y bytes 0.062 s/912 KB pasan; líneas 0.093 s/400 KB falla y conserva asterisco. Puesto familiar ordinario 7/22 no sustituye la regla exacta de muestra pequeña. Los tres Accepted usan CPython3.12, no PyPy.

Rust no tiene rivales actuales, sí dos históricos Rust1.25 y 1.58 x64; ambos puestos temporales de recurso 1/3 con 536/212 KB pasan. Memoria pequeña no se compara, no se toma como cero. Fechas de descarga distintas y compiladores antiguos quedan explícitos. Porcentajes medidos anteriores describen parejas históricas y no reemplazan admisión vigente ni prueban que todos los compactos cumplan.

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
| [1868_implementation_optimized.py](1868_implementation_optimized.py) \* | Python 3.12 x64 | implementation | O(I+n+K) time; O(B+1) space | AC | 0.093 s | 400 KB | 11305927 |
| [1868_implementation_optimized.rs](1868_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(I+n+K) time; O(B+1) space | AC | 0.015 s | 212 KB | 11305928 |
| [1868_implementation_optimized.java](1868_implementation_optimized.java) | Java 1.8 | implementation | O(I+n+K) time; O(1) space | AC | 0.078 s | 956 KB | 11326969 |
| [1868_implementation_parsing_optimized.py](1868_implementation_parsing_optimized.py) | Python 3.12 x64 | implementation, parsing | O(I+n+K) time; O(n+I) space | AC | 0.062 s | 912 KB | 11329012 |

\* Accepted; aún no se alcanza el objetivo de [RATING_CRITERIA.md](../../RATING_CRITERIA.md). Esta versión puede optimizarse más.

# 1931. Quién participa en más comparaciones

[Timus 1931](https://acm.timus.ru/problem.aspx?space=1&num=1931) · dificultad 169 · simulation

Original problem from Open Ural FU Championship 2012 | by Olga Soboleva.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Personas en orden fijo tienen puntuaciones positivas distintas. Al inicio,
la persona 1 es candidata actual. Comparar cada siguiente con la actual;
reemplazarla exactamente cuando la nueva puntuación sea menor. Ambas
participan en la comparación, también cuando provoca el reemplazo.
Imprimir una persona que participe en más comparaciones; cualquier máximo
empatado sirve. Límites: 1 segundo, 64 MB.

## Entrada

Primero n, 1≤n≤100000. Luego n enteros distintos a1..an,
1≤ai≤1000000000. Los identificadores 1..n siguen el orden de entrada.

## Salida

Un identificador con máximo número de comparaciones. Para n=1 imprimir 1:
la única persona tiene cero comparaciones.

## Evaluación

Cualquier respuesta válida. checker.py exige un único entero entre 1 y n,
simula literalmente el proceso con un contador por persona y comprueba
que el elegido sea máximo. El índice guardado es solo uno de ellos;
se acepta cualquier otro ganador empatado.

## Ejemplos

```
7
9 12 8 11 10 7 13
```

```
3
```

## Solución

Guardar puntuación, índice y contador de la candidatura actual, además
del mayor contador e índice registrados. El contador actual empieza en
cero. Para cada nueva persona, incrementar primero el contador de la
ANTERIOR candidata y actualizar el mejor si es mayor. Después comparar
puntuaciones. Si la nueva es menor, reemplazar y fijar su contador en
1: ya participó en la comparación que la seleccionó. Si no reemplaza,
su cuenta total de por vida es exactamente 1.

La candidatura actual siempre es el mínimo del prefijo procesado y su
contador incluye todas sus comparaciones, incluidas entrada y derrota
cuando existan. Quien no llega a candidato no supera el máximo: su única
comparación tiene como pareja a alguien cuyo contador recién incrementado
ya es al menos 1. Lo mismo cubre la comparación inicial del nuevo candidato.
Cada aumento posterior ocurre durante su candidatura y se comprueba
explícitamente. Quien fue reemplazado no vuelve y su total queda fijo.
Por inducción, el resultado registrado alcanza el máximo global.
El identificador inicial 1 cubre también la ausencia de comparaciones.

O(n) tiempo y O(1) contadores de trabajo. Los programas almacenan entrada
como arreglo, vector o tokens, por lo que el espacio total es O(n).

La menor puntuación no implica más comparaciones. Contar la derrota de
la candidatura anterior ANTES del reemplazo. La nueva empieza en 1, no 0.
Devolver identificador, no cantidad. No rechazar una respuesta distinta
solo por empate: para [3,2,1,4] sirven tanto 2 como 3.

## Soluciones optimizadas

Las versiones C++/Go/Python procesan cada puntuación al leerla con el mismo invariante, sin retener todos los valores o tokens. C++ y Go usan búferes recargables de 4 KB; Python divide bloques conservando solo un token incompleto. Mantienen tiempo completo O(I+n), con I bytes de entrada, y espacio de trabajo acotado O(1), incluido el búfer. Los números que cruzan una recarga se conservan completos.

C++ iguala el tiempo básico registrado con menos memoria; Go y Python mejoran ambas métricas emparejadas. El adaptador Rust de flujo más lento no añade otro algoritmo y permanece privado con comentarios completos y recibo exacto, pues Rust legible ya cumple. Se conservan las cinco bases. Java básico apto no necesita copia optimizada.

## Notas por lenguaje

Las cinco familias tienen cobertura apta con fuentes coincidentes según los [criterios compartidos](../../RATING_CRITERIA.md); solo se ignora memoria estrictamente bajo 1024 KB. Cada fila usa tiempo y memoria del mismo Accepted real. No hay secuencia pregenerada.

Puntuaciones caben en enteros con signo de 32 bits; cada persona participa como máximo n−1≤99999 veces y solo se comparan valores. C++/Go/Java legibles guardan O(n) valores; Python/Rust retienen O(I+n) entrada y la simulación solo O(1) contadores. El tiempo completo es O(I+n). StreamTokenizer Java representa exactamente los enteros permitidos. El comprobador usa contadores separados por persona, independientes del invariante del algoritmo.

En el ejemplo propio, la persona 1 participa dos veces, la 3 cuatro (incluyendo victoria entrante y derrota saliente), y la 6 dos. La 3 es la única ganadora. `tests/test_counts.py` verifica todas las permutaciones de hasta siete rangos contra contadores literales, respuestas pequeñas guardadas y aceptación/rechazo de empates o salidas incorrectas. Las pruebas completas incluyen cantidad máxima y puntuaciones distintas grandes.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1931_simulation.cpp](1931_simulation.cpp) | G++ 13.2 x64 | simulation | O(n) | AC | 0.015 s | 812 KB | 11291700 |
| [1931_simulation.go](1931_simulation.go) | Go 1.14 x64 | simulation | O(n) | AC | 0.093 s | 3468 KB | 11291704 |
| [1931_simulation.java](1931_simulation.java) | Java 1.8 | simulation | O(n) | AC | 0.093 s | 840 KB | 11307245 |
| [1931_simulation.py](1931_simulation.py) | Python 3.12 x64 | simulation | O(n) | AC | 0.125 s | 8392 KB | 11291708 |
| [1931_simulation.rs](1931_simulation.rs) | Rust 1.75 x64 | simulation | O(n) | AC | 0.015 s | 2136 KB | 11291717 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1931_simulation_optimized.cpp](1931_simulation_optimized.cpp) | G++ 13.2 x64 | simulation | O(n) | AC | 0.015 s | 88 KB | 11341173 |
| [1931_simulation_optimized.go](1931_simulation_optimized.go) | Go 1.14 x64 | simulation | O(n) | AC | 0.015 s | 1000 KB | 11341175 |
| [1931_simulation_optimized.py](1931_simulation_optimized.py) | Python 3.12 x64 | simulation | O(n) | AC | 0.109 s | 452 KB | 11307249 |

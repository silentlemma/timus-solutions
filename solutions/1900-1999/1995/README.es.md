# 1995. Peso total mínimo para una cantidad seleccionada

[Timus 1995](https://acm.timus.ru/problem.aspx?space=1&num=1995) · dificultad 615 · greedy, constructive

Problema original de Denis Dublennykh, preparado por Oleg Dolgorukov.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Construya `n` pesos enteros positivos. El primero se descarta siempre.
En cada posición posterior `i`, numerada desde cero, cuente los pesos
estrictamente menores entre los `i` anteriores. Se conserva el actual
exactamente cuando esa cantidad alcanza al menos el `p` por ciento de
`i`. Se cuentan todos los anteriores, también los descartados y el
primero; los iguales no son menores.

Minimice el peso total con exactamente `k` objetos conservados y dé
cualquier secuencia óptima. `1≤k<n≤100000`, `1≤p≤100`; se garantiza
viabilidad. Tiempo: 1 segundo; memoria: 64 MB.

## Entrada

Primera línea `n k`, segunda `p`.

## Salida

El total mínimo en la primera línea, seguido en la segunda por `n` pesos
positivos en orden. Se admite cualquier óptimo.

## Evaluación

Un comprobador verifica la cantidad y la suma de los pesos, compara el
total con el óptimo y simula cada decisión; se acepta cualquier
secuencia óptima.

## Ejemplos

Entrada:

```
3 1
50
```

Salida:

```
4
1 2 1
```

Se conserva el 2 y se descarta el último 1. El programa puede producir
`1 1 2`, también de total 4 y uno conservado. No es posible menos que
`n+k=4`: cada peso vale al menos 1 y cada conservado al menos 2.

## Solución

### Construcción

Sea `D=n−k`. Coloque primero `D` unos descartados y luego construya los
`k` conservados en orden no decreciente. En la posición `i=D..n−1` hacen
falta `q=ceil(p·i/100)` anteriores menores. En un prefijo ordenado, el
mínimo entero viable es su elemento `q` más uno:

`a[i]=a[(p·i−1)//100]+1`, inicialmente `a[0..D−1]=1`.

El índice es `q−1` y pertenece a `0..i−1`, pues `i≥1` y `1≤p≤100`. Nunca
disminuye al avanzar `i`; por inducción, el prefijo permanece ordenado y
sus primeros `q` valores son estrictamente menores que el nuevo. Así se
conservan exactamente los últimos `k`.

### Optimalidad

Reduzca a 1 todos los descartados de cualquier solución viable. Siguen
descartados y reducir otros pesos no disminuye el conteo menor de un
conservado sin modificar. El total no aumenta.

Intercambie un conservado `x≥2` con el 1 descartado inmediatamente
posterior. Si antes había `i` anteriores y `L` menores, `100L≥pi`;
después hay `i+1` anteriores y `L+1` menores. Sigue siendo conservado
porque `100≥p`. El 1 se descarta y los multiconjuntos previos de
posiciones posteriores no cambian. Repitiendo se llevan todos los unos
descartados al inicio: existe un óptimo de esta forma.

Compare la secuencia voraz `a` con cualquier cola viable `b`. Si cada
valor anterior de `a` es como máximo el correspondiente de `b`, también
lo es su estadístico de orden `q`. La viabilidad de `b[i]` obliga a que
su elemento prefijo `q` sea como máximo `b[i]−1`. El voraz toma su
propio elemento más uno, por tanto no supera `b[i]`. La inducción
demuestra mínimo coordenada a coordenada y suma mínima, sin suponer
ordenada la cola competidora.

## Notas por lenguaje

Una consulta directa por elemento: `O(n)` operaciones aritméticas y
memoria `O(n)`, más el texto de salida. Cada peso es como máximo
`i+1≤n`. El total llega a `n(n+1)/2=5000050000` con `n=100000`, `k=n−1`,
`p=100`: use acumuladores de 64 bits. `p·i` cabe en 32 bits; Python usa
enteros sin ese límite.

No incluya el elemento actual en el denominador, ni cuente solo
conservados, ni considere iguales como menores, ni cambie `≥` por `>`.
Contar pesos menores necesita un árbol solo en el comprobador; la
construcción misma es lineal. Los intercambios justifican la forma óptima; la
implementación no los ejecuta.

## Soluciones optimizadas

Los cuatro optimizados generan tramos de igual peso sin almacenar los n pesos. Sea D=n−k: el peso 1 ocupa [0,D). Si el peso w ocupa [s,e), el índice de la recurrencia sencilla es floor((p·i−1)/100). Es menor que e exactamente cuando p·i≤100e, o i≤floor(100e/p). Por tanto el siguiente tramo, de peso w+1, empieza en e y termina sin incluir min(n,floor(100e/p)+1). Su primer índice ya es al menos s por la fórmula del extremo anterior (o s=0 en los unos iniciales), así que referencia el tramo recién terminado. Esto prueba la regla por inducción. Como p≤100, cada extremo aumenta al menos en uno.

Salvo la rama especial de Python indicada abajo, se recorren los tramos dos veces: primero se suma (end−start)·weight al total amplio y después se regeneran para emitirlos. Con r tramos, construir numéricamente cuesta O(r), pero escribir n enteros sigue siendo necesario. Con B caracteres de salida, el tiempo total es O(n+B), equivalente a O(n) para los anchos decimales acotados del enunciado. Java, Rust y Python sencillos además construyen todo el texto de salida junto al arreglo O(n); C++ y Go sencillos lo escriben en flujo desde el arreglo conservado.

Para p=100 cada tramo posterior tiene un elemento: D unos seguidos de 2,3,…,k+1, con suma n+k(k+1)/2. Python usa esa fórmula y escribe la cola en grupos de hasta 1024 números. Sin embargo, su cadena inicial "1 "·D aún ocupa Θ(D) texto temporal. Para p<100 Python construye todo un tramo como texto antes de escribirlo y puede necesitar espacio proporcional a su longitud renderizada aunque no guarde el arreglo de pesos. Por tanto no usa espacio constante para la salida.

Go, Rust y Java escriben pesos repetidos mediante búferes de salida acotados. Go reutiliza 24 bytes para dígitos, Rust seis bytes y Java crea una String/arreglo de bytes por peso de tramo, no un StringBuilder de toda la respuesta. El almacenamiento vivo de dígitos es O(log n) en general y acotado aquí; el búfer de salida no crece con n. Rust aún retiene I bytes de entrada en una String, mientras Go y Java leen flujos. Python también lee toda la entrada; una cota auxiliar segura es O(I+M), donde M es el mayor texto temporal de un tramo o del prefijo/lote final cuando p=100. Con los anchos indicados M=O(n), y el prefijo inicial puede llegar a Θ(n). Son cotas de almacenamiento y operaciones, no nuevas mediciones ni una atribución de toda la diferencia temporal a un cambio aislado.

Python 3.12 x64, envío 11318477. Tiempo 0,109 → 0,078 s, memoria 11060 → 912 KB.

Rust 1.75 x64, envío 11318480. Tiempo 0,031 → 0,015 s, memoria 2212 → 228 KB.

**Envíos de las versiones sencillas en Timus**

G++ 13.2 x64 №11322391 · Go 1.14 x64 №11322479 · Java 1.8 №11322434 · Python 3.12 x64 №11322485 · Rust 1.75 x64 №11322491.

Go 1.14 x64, envío 11322456. Tiempo 0,015 → 0,031 s, memoria 2716 → 1072 KB.

Java 1.8, envío 11322474. Tiempo 0,109 → 0,093 s, memoria 6036 → 5024 KB.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1995_greedy_constructive.cpp](1995_greedy_constructive.cpp) | G++ 13.2 x64 | greedy, constructive | O(n) | AC | 0.015 s | 800 KB | 11322391 |
| [1995_greedy_constructive.go](1995_greedy_constructive.go) | Go 1.14 x64 | greedy, constructive | O(n) | AC | 0.015 s | 2716 KB | 11322479 |
| [1995_greedy_constructive.java](1995_greedy_constructive.java) | Java 1.8 | greedy, constructive | O(n) | AC | 0.109 s | 6036 KB | 11322434 |
| [1995_greedy_constructive.py](1995_greedy_constructive.py) | Python 3.12 x64 | greedy, constructive | O(n) | AC | 0.109 s | 11060 KB | 11322485 |
| [1995_greedy_constructive.rs](1995_greedy_constructive.rs) | Rust 1.75 x64 | greedy, constructive | O(n) | AC | 0.031 s | 2212 KB | 11322491 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1995_greedy_constructive_optimized.py](1995_greedy_constructive_optimized.py) | Python 3.12 x64 | greedy, constructive | O(n) | AC | 0.078 s | 912 KB | 11318477 |
| [1995_greedy_constructive_optimized.rs](1995_greedy_constructive_optimized.rs) \* | Rust 1.75 x64 | greedy, constructive | O(n) | AC | 0.015 s | 228 KB | 11318480 |
| [1995_greedy_constructive_optimized.go](1995_greedy_constructive_optimized.go) | Go 1.14 x64 | greedy, constructive | O(n) | AC | 0.031 s | 1072 KB | 11322456 |
| [1995_greedy_constructive_optimized.java](1995_greedy_constructive_optimized.java) | Java 1.8 | greedy, constructive | O(n) | AC | 0.093 s | 5024 KB | 11322474 |

\* Las versiones marcadas aún pueden mejorar su clasificación.

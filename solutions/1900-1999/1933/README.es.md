# 1933. Una matriz de emparejamientos con participantes impares

[Timus 1933](https://acm.timus.ru/problem.aspx?space=1&num=1933) · dificultad 408 · constructive

Problema original de Alexander Ipatov, preparado por Oleg Dolgorukov para el Campeonato Abierto de Programación por Equipos de la Universidad Federal de los Urales de 2012.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

**Verificación actual del código fuente.** Las tablas actuales vinculan los archivos revisados con envíos Accepted cuyo código está verificado. Las notas anteriores sobre envíos pendientes o filas históricas describen el estado previo al reenvío; sus afirmaciones de espera de Accepted quedan sustituidas por esta verificación. El tiempo y la memoria de cada fila actual proceden de su único envío indicado. Las versiones sencillas separadas se conservan por claridad y no son objetivos de optimización.

## Tarea

Hay R=2n+1 participantes y R rondas. Cada ronda asigna n parejas disjuntas
y una persona sin pareja como responsable. No se repite ninguna pareja
y cada participante dirige exactamente una vez. Construir una matriz
simétrica que indique la ronda asignada a cada pareja.
Límites: 1 segundo, 64 MB.

## Entrada

Un entero n, 1≤n≤100.

## Salida

R líneas de R enteros entre 0 y R. La diagonal es cero. La entrada
fuera de diagonal (i,j) indica la ronda 1..R en que i y j colaboran.
Hay nR=C(R,2) plazas totales; sin repeticiones, cada pareja aparece
exactamente una vez. Sirve cualquier calendario con todas las propiedades.

## Evaluación

Los enteros de salida usan dígitos decimales ASCII con signo opcional. El comprobador rechaza guiones bajos y dígitos no ASCII antes de convertirlos; `python tests/test_checker.py` cubre estos casos y acepta la respuesta válida guardada.

checker.py exige R líneas de R enteros cada una. Las pruebas rechazan filas unidas o de anchura desigual aunque la secuencia de números sea correcta. El comprobador verifica diagonal, rangos, simetría, n parejas
disjuntas por ronda, una única persona responsable por ronda y responsables
distintos. Acepta otros calendarios válidos, incluidos cambios de etiquetas
de rondas y permutaciones de participantes.

## Ejemplos

```
2
```

```
0 2 4 1 3
2 0 1 3 5
4 1 0 5 2
1 3 5 0 4
3 5 2 4 0
```

## Solución

Usar índices i,j desde cero. Poner 0 en la diagonal y
A[i][j]=((i+j+R−1) mod R)+1 fuera de ella. Sumar R mantiene la expresión
no negativa en todos los lenguajes. Simetría y rango son inmediatos.

Fijar participante i. Al recorrer todos los R valores de j, la fórmula
da cada etiqueta de ronda una vez. Excluir j=i deja etiquetas distintas
para todos los acompañantes reales y omite solo
L_i=((2 i+R−1) mod R)+1. Como R es impar, multiplicar por 2 es invertible
módulo R. Las etiquetas omitidas L_i son, por tanto, distintas, también
si R es compuesto. Cada ronda tiene una sola persona ausente; todas
las demás aparecen una vez, y la simetría las agrupa en n parejas.
La ausente dirige. Cada persona falta en una ronda y estas rondas son
distintas, así que cada una dirige exactamente una vez. Cada pareja
sin orden recibe una sola etiqueta y no puede repetirse.
Esto demuestra toda la construcción.

O(n²) tiempo, igual al número de entradas que se deben imprimir.
Estas implementaciones guardan la matriz completa, con O(n²) espacio
incluido el posible búfer de salida.

Basta que R sea impar, no tiene que ser primo. Solo la diagonal lleva
ceros; ambas entradas simétricas deben dar la misma ronda. Tener una
persona responsable por ronda no basta sin que cada participante dirija
una vez. Reetiquetar rondas o participantes cambia la matriz manteniendo
su validez; comprobar propiedades en vez de igualdad textual.

## Soluciones optimizadas

C++, Go y Rust emiten incrementalmente el mismo calendario modular sin guardar la matriz. La fila i empieza en i, sustituyendo cero por R. El turno avanza con vuelta tras cada columna, incluida la diagonal cero, para conservar la fórmula de las etiquetas posteriores. El trabajo de salida sigue siendo Θ(n²). C++ reutiliza un búfer fijo de 804 bytes por fila; Go usa la misma capacidad de fila y salida acotada con búfer; Rust escribe cada campo mediante un escritor con búfer. Los pares de la tabla muestran ahorro de memoria, no una aceleración temporal demostrada por separado.

Las bases admisibles Java y Python cubren sus lenguajes sin copias optimizadas. Las clasificaciones completas Go y Rust no contienen envíos ajenos elegibles ni entre compiladores antiguos. Sus puestos numéricos son desconocidos; las revisiones cualitativas ligadas al código exacto aprueban los algoritmos optimizados frente a la referencia C++ Accepted. No se inventa un puesto. Se aplican los [criterios compartidos](../../../docs/RATING_CRITERIA.md) y los pares de la tabla.

## Notas por lenguaje

Las bases guardan la matriz R×R, R = 2n+1; Java y Rust acumulan también la salida. Python lee y convierte primero toda la entrada, luego conserva la matriz y formatea una fila cada vez; no retiene una referencia a los bytes originales. Sean L los bytes de entrada y B el token numérico más largo. El espacio total básico es O(n²) en C++, O(n²+B) en Go y conservadoramente O(L+n²) en Java, Python y Rust; el tiempo con lectura es O(L+n²). C++ rápido usa almacenamiento acotado O(1), Go O(B) y Rust O(L), pues Rust conserva toda la entrada. Para R ≤ 201 cada número tiene hasta tres dígitos y una fila ocupa como máximo 3R+(R−1)+1 = 4R ≤ 804 bytes con espacios y salto de línea. Ambos búferes de fila bastan sin terminador NUL.

Go legible lee el token numérico como texto y lo convierte en decimal con strconv.Atoi. Corrige la antigua interpretación octal de ceros iniciales por fmt.Fscan. La tabla ya contiene el Accepted del código actual y se conserva la construcción didáctica de matriz completa.

El ejemplo propio n = 2 usa rotación circular y un participante ficticio para indicar el descanso; su matriz válida difiere de la fórmula modular. Las pruebas cubren todos los n de 1 a 100. El checker valida tokens enteros y la estructura, sin exigir igualdad con el archivo de referencia. La validación independiente exige simetría, R−1 etiquetas legales distintas por fila y una permutación de etiquetas ausentes; esto implica un líder y n pares disjuntos por ronda.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1933_constructive.cpp](1933_constructive.cpp) | G++ 13.2 x64 | constructive | O(L+n^2) time; O(n^2) space | AC | 0.015 s | 492 KB | 11291736 |
| [1933_constructive.go](1933_constructive.go) | Go 1.14 x64 | constructive | O(L+n^2) time; O(n^2+B) space | AC | 0.031 s | 1788 KB | 11333315 |
| [1933_constructive.java](1933_constructive.java) | Java 1.8 | constructive | O(L+n^2) time; O(L+n^2) space | AC | 0.125 s | 2592 KB | 11291752 |
| [1933_constructive.py](1933_constructive.py) | Python 3.12 x64 | constructive | O(L+n^2) time; O(L+n^2) space | AC | 0.093 s | 700 KB | 11328323 |
| [1933_constructive.rs](1933_constructive.rs) | Rust 1.75 x64 | constructive | O(L+n^2) time; O(L+n^2) space | AC | 0.031 s | 640 KB | 11291760 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1933_constructive_optimized.cpp](1933_constructive_optimized.cpp) | G++ 13.2 x64 | constructive | O(L+n^2) time; O(1) space | AC | 0.015 s | 104 KB | 11310472 |
| [1933_constructive_optimized.go](1933_constructive_optimized.go) | Go 1.14 x64 | constructive | O(L+n^2) time; O(B) space | AC | 0.031 s | 912 KB | 11310477 |
| [1933_constructive_optimized.rs](1933_constructive_optimized.rs) | Rust 1.75 x64 | constructive | O(L+n^2) time; O(L) space | AC | 0.031 s | 232 KB | 11310484 |

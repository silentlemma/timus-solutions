# 1495. El menor múltiplo formado solo por unos y doses

[Timus 1495](https://acm.timus.ru/problem.aspx?space=1&num=1495) · dificultad 340 · bfs

Problema original de Igor Chevdar, del Decimotercer Campeonato por Equipos de Programación para Escolares de la Región de Sverdlovsk, 14 de octubre de 2006.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Hay que hallar el menor número escrito solo con las cifras 1 y 2 que sea
divisible entre N (1 ≤ N ≤ 10⁶). Si no existe o tiene más de 30 cifras,
se escribe «Impossible».

Límite de tiempo: 2 segundos. Límite de memoria: 256 MB.

## Entrada

La única línea contiene un entero N (1 ≤ N ≤ 10⁶).

## Salida

El número, o «Impossible».

## Comprobación

El repositorio compara toda la salida tras quitar solo el espacio en blanco final. Los espacios iniciales, cambios del espaciado interno y tokens extra son significativos: es comparación exacta de texto, no de tokens.

## Ejemplos

### Ejemplo 1

Entrada:

```
25
```

Salida:

```
Impossible
```

### Ejemplo 2

Entrada:

```
7
```

Salida:

```
21
```

## Solución

Para lo que puede seguir a un prefijo solo importa su resto módulo N,
así que se busca en anchura sobre los restos. Se parte de los números 1
y 2, y desde un número con resto r se va a (10r + 1) mod N y luego a
(10r + 2) mod N. Los números más cortos se alcanzan antes, y dentro de una
misma longitud la cola sigue el orden numérico, así que el primer
número que llega a un resto es el menor con ese resto; cualquier otro
posterior, y todas sus prolongaciones, serían mayores. Cada uno de los
N restos se guarda una vez con su última cifra y su padre, y la
respuesta se reconstruye por los padres en cuanto aparece el resto 0.
Los números dejan de crecer a las 30 cifras. `O(N)`.

Tiempo y memoria auxiliar son O(N): cada resto se encola como máximo una vez; las versiones sencillas guardan predecesor, última cifra, profundidad y cola. La reconstrucción usa hasta 30 cifras. Las compactas combinan predecesor/cifra en un uint32 e infieren profundidad mediante capas de cola, pero mantienen O(N) estado. Los restos admiten aritmética fija; la respuesta decimal completa se reconstruye como texto, no como entero de máquina.

Detalles a tener en cuenta:

- un número de unos y doses nunca acaba en 0 ni en 5, así que los
  múltiplos de 5 son imposibles (pruebas 01, 07, 09);
- la respuesta puede tener exactamente 30 cifras, como para 999999, y
  eso aún se admite (prueba 05);
- r·10 + d queda por debajo de 10⁷, pero la respuesta completa puede superar
  el rango de los enteros de 64 bits; se reconstruye a partir de sus cifras
  (pruebas 05, 08).

## Soluciones optimizadas

Las versiones en C++, Go y Python usan la misma búsqueda en anchura. Cada resto ocupa una entrada de 32 bits. Cero indica que aún no se ha visitado. En las demás entradas, los bits superiores guardan el predecesor más uno y el bit inferior guarda el dígito menos uno. La cola también usa entradas de 32 bits y los límites de cada nivel dan la longitud.

Estas diferencias se observan al comparar los registros de las tablas con las versiones básicas. Un solo intervalo del reloj no demuestra una aceleración reproducible.

- **C++** — menos tiempo, menos memoria.
- **Go** — menos tiempo, menos memoria.
- **Python 3.12 x64 → PyPy 3.10 x64** — menos tiempo, menos memoria.

## Notas por lenguaje

Las versiones básicas detectan la imposibilidad mediante BFS. Las tres optimizadas descartan los múltiplos de cinco antes de reservar la cola, ya que el último dígito no puede ser 0 ni 5. C++ y Go calculan ambos restos por separado. Python guarda la cola y los predecesores en arreglos compactos de enteros sin signo. Calcula el resto para el dígito 1 y lo incrementa para el 2, sustituyendo N por cero y evitando una segunda división.
## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1495_bfs.cpp](1495_bfs.cpp) | G++ 13.2 x64 | bfs | O(N) | AC | 0.046 s | 14636 KB | 11287220 |
| [1495_bfs.go](1495_bfs.go) | Go 1.14 x64 | bfs | O(N) | AC | 0.093 s | 32440 KB | 11287221 |
| [1495_bfs.java](1495_bfs.java) | Java 1.8 | bfs | O(N) | AC | 0.156 s | 17324 KB | 11287225 |
| [1495_bfs.py](1495_bfs.py) | Python 3.12 x64 | bfs | O(N) | AC | 0.906 s | 62744 KB | 11287224 |
| [1495_bfs.rs](1495_bfs.rs) | Rust 1.75 x64 | bfs | O(N) | AC | 0.062 s | 26080 KB | 11287226 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1495_bfs_optimized.cpp](1495_bfs_optimized.cpp) | G++ 13.2 x64 | bfs | O(N) | AC | 0.015 s | 7004 KB | 11310407 |
| [1495_bfs_optimized.go](1495_bfs_optimized.go) | Go 1.14 x64 | bfs | O(N) | AC | 0.046 s | 8964 KB | 11310363 |
| [1495_bfs_optimized.py](1495_bfs_optimized.py) | PyPy 3.10 x64 | bfs | O(N) | AC | 0.14 s | 11808 KB | 11326708 |

# 1635. Partición mínima en palíndromos

[Timus 1635](https://acm.timus.ru/problem.aspx?space=1&num=1635) · dificultad 202 · dp

Problema original de Igor Chevdar, del XIII Campeonato Abierto de Programación por Equipos de la Universidad Estatal de los Urales.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Partir una cadena de letras minúsculas en la menor cantidad de
palíndromos e imprimir cuántos son y los trozos en orden. Se acepta
cualquier partición óptima.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

Una cadena no vacía de letras latinas minúsculas, de longitud hasta 4000.

## Salida

Imprime el mínimo número de palíndromos en la primera línea. En la segunda, imprime las piezas no vacías de cualquier partición óptima, en el orden original y separadas por espacios.

## Evaluación

El comprobador separa los tokens por espacios en blanco. La cantidad debe coincidir con el mínimo de referencia. Se exigen exactamente tantos palíndromos como se indica y su concatenación debe ser la entrada. Sirve cualquier partición óptima. Hay que respetar las dos líneas aunque el comprobador ignore los saltos.

## Ejemplos

### Ejemplo 1

Entrada:

```
aab
```

Salida:

```
2
aa b
```

### Ejemplo 2

Entrada:

```
abbaxyz
```

Salida:

```
4
abba x y z
```

### Ejemplo 3

Entrada:

```
abacdc
```

Salida:

```
2
aba cdc
```

## Solución

Sea `d[j]` el mínimo de piezas para las primeras `j` letras,
`d[0]=0`. Cada palíndromo `s[l..r]` permite
`d[r+1]=min(d[r+1],d[l]+1)`. Se guarda `l` para reconstruir hacia atrás
y luego invertir las piezas. Toda partición tiene un último palíndromo,
de modo que las transiciones consideran todas las posibilidades.

Las bases C++, Go, Java y Rust expanden los `2n−1` centros pares e impares
de izquierda a derecha. Cada pieza que termina antes de `l` tiene su centro
estrictamente antes de `l`; el centro actual es al menos `l`. Por tanto,
`d[l]` ya es definitivo. Tiempo peor `O(n²)` y espacio `O(n)`, incluida
la reconstrucción, sin matriz cuadrática de palíndromos.

La base Python usa enteros como conjuntos de bits de inicios. Para el
extremo derecho `i`, desplaza los inicios anteriores una posición a la
derecha, interseca con las posiciones de `s[i]`, añade `i` y, si las dos
últimas letras coinciden, `i−1`. Es exactamente la recurrencia del interior
palindrómico con los casos base de longitudes uno y dos.

Añadir una letra cambia el mínimo a lo sumo en uno. La cota superior
usa una pieza de una letra. Para la inferior, quita la última letra del
último palíndromo óptimo: queda su primera letra y su interior palindrómico,
a lo sumo dos piezas en vez de una. Así `d[i+1]` es `d[i]−1,d[i],d[i]+1`.
`level[v]` guarda longitudes previas de prefijos con mínimo `v`; se prueban
los niveles `d[i]−2,d[i]−1` contra los inicios, por orden. Si ambas intersecciones
están vacías, la última pieza consta de una letra y se conserva el
predecesor `i`. En caso contrario, el bit activo de menor índice de la
primera intersección no vacía indica el predecesor elegido.

Con `w` bits por bloque del entero grande, Python requiere `O(n²/w+n)`
operaciones de bloques. Las máscaras de niveles pueden sumar `O(n²)` bits,
más `O(n)` índices/objetos: incluso un único bit necesita espacio hasta
su posición. No es el almacenamiento lineal del DP nativo ni se supone `w=64`.

## Soluciones optimizadas

La versión compacta de C++ examina primero la cadena completa. Si es un palíndromo basta una pieza y se tarda O(n). El peor caso sigue siendo cuadrático. Las cantidades, los índices y el centinela n+1 caben en 16 bits. Los arreglos fijos para el límite de 4000 caracteres sustituyen el almacenamiento dinámico y fwrite imprime fragmentos directamente. El tiempo registrado es el mismo y la memoria medida disminuye.

## Notas por lenguaje

C++, Go, Java y Rust reconstruyen como máximo n piezas de longitud total n. Python dedica memoria adicional a las máscaras de niveles para probar muchos inicios a la vez.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1635_dp.cpp](1635_dp.cpp) | G++ 13.2 x64 | dp | O(n²) | AC | 0.015 s | 676 KB | 11288441 |
| [1635_dp.go](1635_dp.go) | Go 1.14 x64 | dp | O(n²) | AC | 0.046 s | 1456 KB | 11288442 |
| [1635_dp.java](1635_dp.java) | Java 1.8 | dp | O(n²) | AC | 0.125 s | 796 KB | 11288444 |
| [1635_dp.py](1635_dp.py) | Python 3.12 x64 | dp | O(n²/w + n) | AC | 0.093 s | 2064 KB | 11288443 |
| [1635_dp.rs](1635_dp.rs) | Rust 1.75 x64 | dp | O(n²) | AC | 0.062 s | 304 KB | 11288445 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1635_dp_optimized.cpp](1635_dp_optimized.cpp) | G++ 13.2 x64 | dp | O(n²) | AC | 0.015 s | 144 KB | 11341596 |

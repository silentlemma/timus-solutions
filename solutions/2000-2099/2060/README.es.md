# 2060. Contar apariciones palindrómicas adyacentes

[Timus 2060](https://acm.timus.ru/problem.aspx?space=1&num=2060) · difficulty 650 · strings

Problema original de Mikhail Rubinchik, del Concurso Palindrómico del 11 de julio de 2015.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Contar los pares de palíndromos no vacíos adyacentes de una cadena:
ternas 0 ≤ i ≤ j < k < n en las que s[i..j] y s[j+1..k] son palíndromos.
Textos iguales en posiciones distintas cuentan por separado. Los límites
son 1 segundo y 64 MB.

## Entrada

Una cadena de 1 a 300 000 letras latinas minúsculas.

## Salida

La cantidad exacta.

## Evaluación

Las salidas se comparan token a token.

## Ejemplos

```
abbaca
```

```
10
```

Para abbaca, E=[1,1,2,2,1,2] y S=[2,2,1,2,1,1]. Las cinco fronteras aportan2,1,4,2,1: diez en total. En bb|aca se elige b o bb como sufijo izquierdo y a o aca como prefijo derecho: cuatro pares de apariciones.

## Solución

### Elecciones independientes en cada frontera

Sean `E[j]` las apariciones palindrómicas no vacías terminadas en `j` y
`S[j]` las iniciadas en `j`. En la frontera `j|j+1` se elige una
aparición izquierda entre `E[j]` y una derecha entre `S[j+1]`. Sus
posiciones definen una única terna válida. Recíprocamente, cada terna
define una frontera y ambas elecciones. Por ello la respuesta es
`sum(E[j]·S[j+1])` para `0≤j<n−1`. Se cuentan posiciones, no textos
palindrómicos distintos.

### Los radios de Manacher producen intervalos

Un centro impar `c` con radio `r≥1` incluye el carácter central y
representa longitudes `1,3,…,2r−1`. Sus posiciones finales recorren una
vez `[c,c+r−1]` y las iniciales `[c−r+1,c]`. Para un centro par en el
hueco anterior a `c`, radio `r≥0`, los finales son `[c,c+r−1]` y los
inicios `[c−r,c−1]`. Un radio par cero no aporta nada.

Calcular ambas familias con Manacher. Mantener la ventana palindrómica
que llega más a la derecha. Dentro de ella copiar el radio conocido de
la posición reflejada, limitado por el borde derecho, y después extender
comparando caracteres existentes. Fuera comenzar con uno para centros
impares y cero para pares. La reflexión demuestra la parte copiada y las
comparaciones determinan la extensión máxima. Cada centro causa como
máximo una comparación fallida; las nuevas comparaciones exitosas
avanzan el borde derecho. Cada recorrido cuesta `O(n)`.

Añadir cada intervalo a un arreglo de diferencias: para `[l,r]`
inclusivo, sumar uno en `l` y restar uno en `r+1`, en `O(1)`. Tras todos
los centros, las sumas prefijas producen exactamente `E` y `S`. Cada
aparición tiene un centro, paridad y radio únicos, por lo que contribuye
una vez a su inicio y final. No hay pérdidas ni duplicaciones; la
fórmula de las fronteras completa la demostración.

### Memoria y tamaños enteros

Los dos recorridos comparten un arreglo de radios; reiniciar la ventana
entre ellos. Al procesar el centro par `c`, la ventana procede de un
centro anterior `q<c`, y el índice reflejado es `2q−c<c`. Se lee, por
tanto, un radio par ya sobrescrito, nunca un radio impar antiguo. Los
arreglos de diferencias tienen `n+1` posiciones para permitir restar en
`n`; solo `0..n−1` representan posiciones reales.

Una ventana par creada antes de q con radio d tiene l=q−d y r=q+d−1. Por tanto, el índice del código l+r−c+1 es precisamente2q−c: el menos uno del extremo cancela el más uno de la fórmula. Añadir otro más uno después de2q−c sería incorrecto.

Cada contador es como máximo `n` y cabe en 32 bits con signo. Sin
embargo, el producto puede excederlos, y la respuesta alcanza
`n(n−1)(n+1)/6`: existen `C(n+1,3)` ternas posibles y todas son válidas
en una cadena constante. Para `n=300000` se obtiene `4499999999950000`.
C++, Go, Java y Rust convierten a 64 bits con signo antes de
multiplicar; Python usa enteros exactos.

## Notas por lenguaje

En las versiones sencillas, los dos recorridos de Manacher, las actualizaciones, las sumas prefijas
y la suma final requieren `O(n)` tiempo y `O(n)` espacio. Las
implementaciones son iterativas y comparan letras exactamente. Python
utiliza PyPy 3.10 y tres arreglos compactos de 32 bits con signo; los
demás lenguajes usan arreglos o vectores enteros. La entrada es una
palabra y la salida un número.

No contar solo el mayor palíndromo de cada posición. Incluir letras
individuales y ambas paridades; excluir el palíndromo par vacío. El
intervalo de inicios de un centro par termina en `c−1`, no en `c`.
Multiplicar `E[j]` por `S[j+1]`, no por `S[j]`, y omitir fronteras
exteriores. No deduplicar textos iguales ni exigir cubrir toda la
palabra. Una sola letra da cero. Convertir antes del producto, no
después de que un entero de 32 bits haya desbordado.

Python sencillo se ejecuta en PyPy. Su Accepted actual del código exacto #11322167 es 0.203 s /7200 KB, como en la tabla; optimizado #11318375 tiene su pareja separada0.218 s /7120 KB. El intento anterior CPython3.12 superó el límite en la prueba49. El texto anterior citaba 0.234 s sin vincularlo al código actual: solo se conserva como cita antigua, no como Accepted vigente.

## Soluciones optimizadas

Go conserva dos pasadas Manacher y dos arreglos de diferencias de extremos, pero sus tres arreglos usan int32 frente al int nativo de la base Go (64bits en el destino x64), reduciendo a la mitad el ancho del elemento. Integra ambas acumulaciones prefijas en el bucle de productos, sin escribir previamente todos los contadores completos en los arreglos. La entrada usa un arreglo fijo de300002 bytes en lugar de ioutil.ReadAll creciente. Tiempo y espacio siguen O(n).

El envío 11318179 en Go tardó 0.031 s y usó 5284 KB. La versión sencilla tardó 0.031 s y usó 9872 KB.

Fuera de los atajos constante/alternante, Rust optimizado realiza cuatro pasadas Manacher: dos forman solo diferencias de finales y dos enumeran intervalos de inicios posibles; no mantiene otro arreglo de inicios. Sea P(t)=sum(E[j] para j<t). Un palíndromo derecho iniciado en s>=1 aporta E[s−1], así que un intervalo[l,r] contribuye P(r)−P(max(l−1,0)). Guarda los32bits bajos de los prefijos y puntos de control completos de64bits cada4096 posiciones; el aumento desde un punto hasta el índice es como máximo4095·300000=1228500000<2^32, de modo que la resta modular reconstruye exactamente. Radios:16bits bajos y dos altos por posición, suficientes para150000. Las pasadas extra intercambian cálculo por memoria, manteniendo O(n) tiempo y espacio. Accepted #11322337:0.031 s /2832 KB, frente a base #11322097:0.031 s /4580 KB.

Rust cuenta directamente los casos de cadenas constantes y estrictamente alternas a partir de las longitudes de palíndromo posibles.

PyPy usa fórmulas directas para cadenas constantes y alternantes. El envío 11318375 tardó 0,218 s y usó 7120 KB.

Java usa fórmulas directas para cadenas constantes y alternantes. El envío 11318382 tardó 0,093 s y usó 6404 KB.

**Envíos de las versiones sencillas en Timus**

G++ 13.2 x64 №11321876 · Go 1.14 x64 №11322094 · Java 1.8 №11318388 · Rust 1.75 x64 №11322097 · PyPy 3.10 x64 №11322167.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [2060_strings.cpp](2060_strings.cpp) | G++ 13.2 x64 | strings | O(n) | AC | 0.015 s | 4248 KB | 11321876 |
| [2060_strings.go](2060_strings.go) | Go 1.14 x64 | strings | O(n) | AC | 0.031 s | 9872 KB | 11322094 |
| [2060_strings.java](2060_strings.java) | Java 1.8 | strings | O(n) | AC | 0.125 s | 5128 KB | 11318388 |
| [2060_strings.py](2060_strings.py) | PyPy 3.10 x64 | strings | O(n) | AC | 0.203 s | 7200 KB | 11322167 |
| [2060_strings.rs](2060_strings.rs) | Rust 1.75 x64 | strings | O(n) | AC | 0.031 s | 4580 KB | 11322097 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [2060_strings_optimized.go](2060_strings_optimized.go) \* | Go 1.14 x64 | strings | O(n) | AC | 0.031 s | 5284 KB | 11318179 |
| [2060_strings_optimized.py](2060_strings_optimized.py) | PyPy 3.10 x64 | strings | O(n) | AC | 0.218 s | 7120 KB | 11318375 |
| [2060_strings_optimized.java](2060_strings_optimized.java) | Java 1.8 | strings | O(n) | AC | 0.093 s | 6404 KB | 11318382 |
| [2060_strings_optimized.rs](2060_strings_optimized.rs) \* | Rust 1.75 x64 | strings | O(n) | AC | 0.031 s | 2832 KB | 11322337 |

\* Accepted. Los marcadores Go/Rust conservados corresponden a clasificación numérica desconocida: no hay rivales elegibles en tablas completas, ni tras recurrir a todas las versiones del mismo lenguaje. Los optimizados #11318179 y #11322337 tienen aprobaciones cualitativas existentes vinculadas a fuentes frente a C++ #11321876, mediante revisión asistida por modelo y adjudicación manual del lote. No asignan puesto numérico ni afirman pruebas individuales independientes anteriores. Un puesto desconocido por sí solo no añade ni elimina marcadores.

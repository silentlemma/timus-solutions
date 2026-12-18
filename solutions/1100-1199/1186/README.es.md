# 1186. ¿Tienen dos fórmulas químicas los mismos átomos?

[Timus 1186](https://acm.timus.ru/problem.aspx?space=1&num=1186) · dificultad 697 · strings

Problema original de Joseph Romanosky y Roman Elizarov, del concurso regional ACM ICPC del noreste de Europa 2001–2002.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Una fórmula es una lista de secuencias separadas por `+`, cada una con un
multiplicador opcional delante. Una secuencia es una serie de elementos,
cada uno seguido opcionalmente de un multiplicador; un elemento es un
símbolo químico (una mayúscula, quizá seguida de una minúscula) o una
secuencia entre paréntesis. Para un lado izquierdo y entre 1 y 10 lados
derechos de a lo sumo 100 caracteres, hay que decir si cada elemento
químico aparece el mismo número total de veces en ambos lados.

Los multiplicadores explícitos son enteros de al menos 2; si se omiten, valen 1.
En cada fórmula completa, el número total de átomos de cualquier elemento individual no supera 10000.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

Primera línea: fórmula izquierda no vacía de 1..100 caracteres,
sin espacios. Segunda: entero N, 1<=N<=10. Siguen N líneas con
una fórmula derecha no vacía de 1..100 caracteres, misma gramática
y cotas de multiplicadores/recuentos.

## Salida

Para cada lado derecho, `left==right` si los totales coinciden y
`left!=right` si no, copiando ambas fórmulas tal cual.

## Evaluación

Comparar líneas, separando tokens dentro de cada una, como lines
en tests.json. Cada línea reproduce izquierda y derecha correspondiente
con == o != correcto; importa el orden. La salida requerida
no contiene espacios.

## Ejemplos

### Ejemplo 1

Entrada:

```
2Na(OH)2+CO2
6
Na2O6H4C
2NaOH+CO2
2(NaO2H2)+CO2
Na2O6H4Co
Na2O5H4C
C+4H+6O+2Na
```

Salida:

```
2Na(OH)2+CO2==Na2O6H4C
2Na(OH)2+CO2!=2NaOH+CO2
2Na(OH)2+CO2==2(NaO2H2)+CO2
2Na(OH)2+CO2!=Na2O6H4Co
2Na(OH)2+CO2!=Na2O5H4C
2Na(OH)2+CO2==C+4H+6O+2Na
```

## Solución

Se cuentan los átomos de cada fórmula y se comparan. Se parte por `+`
(los paréntesis nunca contienen uno) y en cada término se lee el número
inicial, 1 si falta. Después se recorre el término con una pila de
contadores, uno por paréntesis abierto:

- `(` apila un contador vacío;
- `)` desapila el contador, lo multiplica por el número tras el paréntesis
  y lo suma al contador de debajo;
- un símbolo suma su multiplicador, 1 por defecto, al contador de arriba.

El contador inferior por coeficiente inicial aporta el término.
Sean L longitud, A símbolos distintos y D profundidad,
A<=min(L,702), D<=49. Cada cierre transfiere hasta A entradas:
O(LA) operaciones incluyendo suma de términos y comparación.
Go/Java/Python simples usan O(LA) esperado con hash; C++/Rust
ordenados O(LA log(A+1)). El recorrido lineal omitía transferencias.
Puede suprimirse alfabeto fijo 702, pero aquí se explicita. Las
entradas vivas de la pila son O(L): se cargan a ocurrencias leídas,
con factor constante para copias temporales. Resultado/izquierda
suman O(A); C++/Java/Python/Rust usan O(L+A) vivo. Go no limpia
los slots retirados del arreglo base al acortar la pila; pueden
retener hasta D mapas fusionados, cota O(DA+L+A) en esta versión. Entrada retenida
Python/Rust añade I bytes; salida Java/Rust acumulada P caracteres.
Todo el proceso paga además O(I+P) por entrada y fórmulas repetidas.

Python inverso evita transferir mapas: diccionario y D factores
padres, O(L) esperado y O(A+D+L) memoria incluyendo términos.
Java/Rust inversos limpian y comparan U=26·27=702 contadores,
tiempo O(L+U). Reservan 702 contadores y 50 padres incluso con
fórmulas cortas; Java dos arreglos, Rust también búferes para
100 caracteres y 10 lados derechos. Recuentos<=10000 caben en
short/u16; factores positivos acotan aportes por el total final.

Detalles a tener en cuenta:

- `Co` es un elemento, mientras que `CO` es carbono y oxígeno, así que una
  minúscula pertenece a la mayúscula anterior;
- los multiplicadores pueden tener ceros, como `10`, aunque los ejemplos
  evitan el dígito `0` porque se parece al oxígeno;
- un multiplicador ausente vale 1, tanto delante de un término como tras
  un elemento o un paréntesis.

Las respuestas se compararon con una solución escrita aparte en 300
pruebas aleatorias con paréntesis de hasta tres niveles, 3000 lados
derechos en total.

## Notas por lenguaje

- Todos los lenguajes analizan igual y comparan sus mapas de cuentas:
  Counter en Python, mapas ordenados en C++ y Rust, tablas hash en Go y
  Java.

Rigen los [criterios compartidos](../../RATING_CRITERIA.md). La
caché ligada a fuentes confirma bases C++/Go/Python y Java/Python
optimizados. Bajo 1024 KB solo tiempo; Go 1264 KB requiere ambas.
Java base no cumple pero sigue didáctica sin estrella. Rust no
tiene rivales de ninguna versión, puesto desconocido. Su revisión
previa asistida por modelo con adjudicación manual de excepciones
del lote es aparte del puesto, sin afirmar prueba independiente
de cada fuente. Input/Checking completados cambian vínculo del
enunciado: renovar en auditoría final. Todos los Accepted crudos
y fuentes simples conservados.

## Soluciones optimizadas

La aprobación cualitativa anterior de `1186_strings_optimized.rs` se ha revalidado individualmente frente a `1186_strings.cpp` con las restricciones y la regla de comprobación actuales. Ambos hashes de fuentes Accepted siguen iguales y candidato y referencia superaron las pruebas actuales del repositorio. El registro privado guarda el vínculo actualizado al enunciado. Esta evidencia corresponde a ese fuente; no asigna un puesto numérico ni aprueba todas las implementaciones distintas.

Se lee cada término de derecha a izquierda para conocer el multiplicador del grupo antes de visitar sus elementos. Un código numérico identifica el contador de cada elemento.

El envío 11317912 en Java tardó 0.093 s y usó 420 KB. La versión sencilla tardó 0.156 s y usó 4148 KB.

Python recorre la fórmula de derecha a izquierda. Lee el multiplicador de cada grupo antes de sus elementos y acumula sus cantidades en un solo diccionario. En la clasificación guardada comparte el tercer puesto en tiempo y el primero en memoria. Usa más memoria que la versión sencilla. Python 3.12 x64, envío 11317903. Tiempo 0,078 → 0,078 s, memoria 532 → 588 KB.

**Envíos de las versiones sencillas en Timus**

G++ 13.2 x64 №11321888 · Go 1.14 x64 №11321889 · Java 1.8 №11322193 · Python 3.12 x64 №11322194 · Rust 1.75 x64 №11322195.

Rust recorre la fórmula de derecha a izquierda para conocer el multiplicador de cada grupo antes de contar sus átomos. Rust 1.75 x64, envío 11323410. Tiempo 0,031 → 0,015 s, memoria 248 → 52 KB.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1186_strings.cpp](1186_strings.cpp) | G++ 13.2 x64 | strings | O(LA log(A+1)) per formula | AC | 0.001 s | 392 KB | 11321888 |
| [1186_strings.go](1186_strings.go) | Go 1.14 x64 | strings | O(LA) expected per formula | AC | 0.015 s | 1264 KB | 11321889 |
| [1186_strings.java](1186_strings.java) | Java 1.8 | strings | O(LA) expected per formula | AC | 0.156 s | 4148 KB | 11322193 |
| [1186_strings.py](1186_strings.py) | Python 3.12 x64 | strings | O(LA) expected per formula | AC | 0.078 s | 532 KB | 11322194 |
| [1186_strings.rs](1186_strings.rs) | Rust 1.75 x64 | strings | O(LA log(A+1)) per formula | AC | 0.031 s | 248 KB | 11322195 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1186_strings_optimized.java](1186_strings_optimized.java) | Java 1.8 | strings | O(L+U) per formula | AC | 0.093 s | 420 KB | 11317912 |
| [1186_strings_optimized.py](1186_strings_optimized.py) | Python 3.12 x64 | strings | O(L) expected per formula | AC | 0.078 s | 588 KB | 11317903 |
| [1186_strings_optimized.rs](1186_strings_optimized.rs) \* | Rust 1.75 x64 | strings | O(L+U) per formula | AC | 0.015 s | 52 KB | 11323410 |

\* Marca Rust histórica conservada con puesto desconocido; no demuestra fracaso. Revisión cualitativa y vínculo del enunciado son comprobaciones aparte.

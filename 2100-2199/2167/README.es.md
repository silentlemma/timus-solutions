# 2167. La menor clave XOR que convierte un número en primo

[Timus 2167](https://acm.timus.ru/problem.aspx?space=1&num=2167) · dificultad 503 · bitmask, number_theory

Problema original de Vadim Barinov, del Concurso por Equipos de Programación de los Urales 2022.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Para cada uno de los T números a menores que 2²⁰, hallar la menor clave
no negativa k tal que a XOR k sea primo. Los límites son 2 segundos y
256 MB.

## Entrada

Primera línea: entero T, 1≤T≤100000. Cada una de las siguientes T líneas contiene un entero a, 0≤a≤1048575. Definir U=2²⁰, B=20.

## Salida

Imprimir T enteros no negativos EN ORDEN DE ENTRADA, una clave XOR mínima por línea. Se pide la clave, no el primo resultante.

## Evaluación

Manifiesto exact: el ejecutor compara cadenas completas tras rstrip() en ambas. Ignora blancos finales, no iniciales, saltos internos cambiados, ceros iniciales, tokens extra ni otra escritura numérica. La clave mínima es única; otro primo con clave mayor se rechaza.

## Ejemplos

### Ejemplo 1

Entrada:

```
3
17
18
0
```

Salida:

```
0
1
2
```

## Solución

Para un a fijo, la clave k = a XOR p está en biyección con el primo p,
así que hay que hallar el primo p que minimiza a XOR p. Las claves
menores que 2²⁰ ya alcanzan todos los primos menores que 2²⁰, entre
ellos el 2, y un primo mayor necesitaría una clave de al menos 2²⁰, así
que solo importan los primos menores que 2²⁰.

El XOR es menor cuanto más bits altos de p coinciden con a. Se criban
los primos menores que 2²⁰ y se construye, para cada j, una tabla que
dice si algún primo empieza por un prefijo dado de j bits; cada tabla es
el OR de pares de entradas de la siguiente. Una consulta elige los bits
de p desde arriba: conserva el bit de a si algún primo tiene ese prefijo
más largo, y toma el otro bit si no. Son 20 pasos por número tras una
preparación de O(2²⁰ log log 2²⁰).

Tablas de prefijos:1+2+…+U=2U−1 celdas booleanas, O(U) espacio más entrada/salida. C++/Java acumulan J bytes de salida; Go emite con búferes acotados; Python retiene I bytes completos, listas de tokens/respuestas y temporales de formato; Rust String completo y salida creciente. Pico O(U+J) en C++/Java básicos, O(U) más búferes en Go, O(U+I+T+J) en Python/Rust. Booleanos/bytes no se suponen empaquetados; cortes pareados Python añaden O(U) temporal. Tiempo completo de estas cinco O(I+J+U log log U+T B), B=20.

Didáctica2167_number_theory.cpp usa criba de compuestos U bytes y prueba claves0,1,…hasta primo. Kᵢ=answer(aᵢ)+1 incluye la consulta exitosa. XOR permuta[0,U); clave aᵢ XOR 2<U llega al primo2, por lo que Kᵢ≤U sin supuesto exhaustivo. Tiempo O(I+J+U log log U+ΣKᵢ), espacio O(U) más I/O acotado. Cálculo independiente completo de distancia XOR min-plus para ESTE U confirma respuesta máxima95 y Kᵢ máximo96; evidencia de dominio fijo, no cota general de brechas primas ni límite codificado de búsqueda.

Ejemplo propio17,18,0:17 primo,18 XOR 1=19,0 XOR 2=2. Para18 clave0 da compuesto; para0 claves0,1 no dan primo, así0,1,2 son mínimos.

## Soluciones optimizadas

C++ optimizado almacena árbol en2U bits (262144 bytes). Hojas son criba: impares candidatos y2, quitar1 y compuestos impares; máscara de paridad no tabla de primos/respuestas. Nodos internos OR de hijos. Conservar bit de entrada si subárbol contiene primo; si no, otra rama forzada. Índice hoja menos U da p, respuesta a XOR p. Búferes4096 entrada/8192 salida evitan cadenas completas. Tiempo O(I+J+U log log U+T B), espacio O(U) bits más búferes.

Python optimizado genera criba/tablas al ejecutar. Cada bloque16 calcula mínimo XOR bajo con ocho posiciones primas impares; enumera256 ocupaciones y reconstruye bloque0 para primo2. Bloque actual no vacío da clave<16, mejor que cualquier otro bloque. Bloque vacío usa trie voraz de B−4=16 bits altos y respuesta baja del bloque elegido. Centinela255 nunca es clave interna válida. Consulta peor O(B), preparación O(U log log U) con LOW_BITS=4 fijo; tiempo total O(I+J+U log log U+T B). Pico O(U+I+T+J) incluye criba,copia impar,near,ocupación/trie,diccionario,split y join. Vacía ambos flujos antes de os._exit(0) real; evita limpieza tras escribir, no trabajo matemático.

Rust optimizado genera criba impar U/2 bits (65536 bytes) en u64. Claves crecientes con MISMO Kᵢ=answer+1, garantía Kᵢ≤U, máximo96 verificado aparte en dominio fijo. Tiempo O(I+J+U log log U+ΣKᵢ), cota general O(I+J+U log log U+T U), dominio fijo comprobado sustituye T U por96T. Espacio O(U) bits más256 bytes entrada/4096 salida y dígitos acotados, sin cadenas completas. CRT/POSIX,bucle de escritura parcial y comentarios SAFETY intactos. Se conservan seis didácticas y tres optimizadas distintas.

Pares Accepted intactos: Python optimizado#11328685 0.312s/13876KB frente a base#11328350 0.64s/16760KB; Rust optimizado#11328991 0.031s/128KB frente a base#11328351 0.046s/4172KB; C++ optimizado#11315846 0.031s/336KB. Observaciones no prueban aceleración causal portable; bytes y métricas no cambian.

## Notas por lenguaje

Todas familias usan [criterios compartidos](../../RATING_CRITERIA.md): top10 O top15% ordinario, empates y porcentaje arriba.1–10 rivales elegibles del compilador EXACTO sustituyen puestos con referencia primera/segunda/tercera,15% y al menos un tick temporal mostrado. Memoria propia<1024KB se omite; si no, AMBAS. Excluir autor propio y tiempos ajenos<0.015s antes de cohorte; suelo solo a nuestros tiempos menores. Sin primer puesto,mejora30% ni admisión sin rivales.

Go DOS exactos1.14, SEGUNDO#11080415 1.015s/6432KB, límites1.16725s/7396.80KB: base0.031s/3080KB cumple AMBAS. Java UN exacto1.8,#11035774 0.171s/7152KB, límites0.19665s/8224.80KB: base0.171s/4856KB cumple AMBAS, sin copias. Python DIEZ exactosCPython3.12 (otros ochoPyPy modernos), TERCERO#11122290 0.39s/25856KB, límites0.4485s/29734.40KB: base0.64s/16760KB FALLA tiempo pese a puesto ordinario9/19; optimizado0.312s/13876KB cumple AMBAS. Rust CUATRO exactos1.75, TERCERO#10819085 0.203s/376KB, límites0.23345s/432.40KB: base0.046s/4172KB FALLA memoria; optimizado0.031s/128KB solo tiempo cumple. Se quita afirmación de cuatro bases no-C++ admitidas. C++ empaquetado336KB tiempo2/77 cumple; base prefijos2268KB tiempo35/77 y memoria29/77 falla, escaneo1136KB tiempo39/77 y memoria15/77 falla. Bases quedan didácticas, estrellas y registro cualitativo intactos.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2167_bitmask_number_theory.cpp](2167_bitmask_number_theory.cpp) | G++ 13.2 x64 | bitmask, number_theory | O(I+J+U log log U+T B) | AC | 0.093 s | 2268 KB | 11328348 |
| [2167_bitmask_number_theory.go](2167_bitmask_number_theory.go) | Go 1.14 x64 | bitmask, number_theory | O(I+J+U log log U+T B) | AC | 0.031 s | 3080 KB | 11295059 |
| [2167_bitmask_number_theory.java](2167_bitmask_number_theory.java) | Java 1.8 | bitmask, number_theory | O(I+J+U log log U+T B) | AC | 0.171 s | 4856 KB | 11328349 |
| [2167_bitmask_number_theory.py](2167_bitmask_number_theory.py) | Python 3.12 x64 | bitmask, number_theory | O(I+J+U log log U+T B) | AC | 0.64 s | 16760 KB | 11328350 |
| [2167_bitmask_number_theory.rs](2167_bitmask_number_theory.rs) | Rust 1.75 x64 | bitmask, number_theory | O(I+J+U log log U+T B) | AC | 0.046 s | 4172 KB | 11328351 |
| [2167_number_theory.cpp](2167_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(I+J+U log log U+sum(K_i)) | AC | 0.109 s | 1136 KB | 11315938 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [2167_bitmask_number_theory_optimized.cpp](2167_bitmask_number_theory_optimized.cpp) | G++ 13.2 x64 | bitmask, number_theory | O(I+J+U log log U+T B) | AC | 0.031 s | 336 KB | 11315846 |
| [2167_bitmask_number_theory_optimized.py](2167_bitmask_number_theory_optimized.py) | Python 3.12 x64 | bitmask, number_theory | O(I+J+U log log U+T B) | AC | 0.312 s | 13876 KB | 11328685 |
| [2167_number_theory_optimized.rs](2167_number_theory_optimized.rs) | Rust 1.75 x64 | number_theory | O(I+J+U log log U+sum(K_i)) | AC | 0.031 s | 128 KB | 11328991 |

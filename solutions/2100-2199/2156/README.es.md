# 2156. Repartir las diferencias alrededor de un círculo en mitades iguales

[Timus 2156](https://acm.timus.ru/problem.aspx?space=1&num=2156) · dificultad 656 · math, constructive

Problema original de Semyon Trifochkin, del Concurso de Programación por Equipos de los Urales 2020.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

n amigos con interés a₁ … aₙ se sientan alrededor de una mesa, y la
conversación entre los vecinos i e i + 1 (n y 1 la última) tiene interés
|aᵢ − aᵢ₊₁|. Repartir las n conversaciones en dos conjuntos no vacíos con
el mismo interés total, o imprimir NO. Se acepta cualquier reparto
válido. Los límites son 1 segundo y 256 MB.

## Entrada

Dos líneas: entero n,3≤n≤100000, y luego n enteros a₁…aₙ,1≤aᵢ≤10⁹, en orden circular. Arista i une i con i+1; arista n cierra a1.

## Salida

YES en línea1; tamaño del primer conjunto en2 e índices de arista desde1 en3; segundo tamaño en4 e índices en5. Cada arista exactamente una vez, ambos conjuntos no vacíos. Orden interno libre, no se exigen arcos contiguos. El original permite NO solo si imposible; la prueba descarta ese caso en entrada válida.

## Evaluación

Checker local separa por blancos, exige YES sensible a mayúsculas, dos tamaños positivos y listas completas de enteros, sin salida adicional. Índices combinados exactamente1…n sin repetidos ni ausentes. Calcula diferencias circulares absolutas y compara sumas enteras exactamente. Exige también YES como primer token guardado/de referencia, pero no compara particiones; referencias necesitan validación independiente. Otro orden, agrupación o intercambio de grupos es válido. Tokens son más permisivos que las cinco líneas originales.

## Ejemplos

### Ejemplo 1

Entrada:

```
3
4 8 15
```

Salida:

```
YES
2
1 2
1
3
```

## Solución

La respuesta siempre es YES. Dando una vuelta a la mesa, las diferencias
con signo aᵢ − aᵢ₊₁ suman 0. Así que las conversaciones donde el valor
baja (aᵢ > aᵢ₊₁) tienen el mismo interés total que aquellas donde sube,
y las conversaciones entre vecinos iguales tienen interés 0 y pueden ir
a cualquier lado.

Si los valores no son todos iguales, hay al menos una bajada y una
subida, así que ambos conjuntos no están vacíos. Si son todos iguales,
cada conversación tiene interés 0, y vale una conversación contra las
otras n − 1. El trabajo es O(n).

I son bytes de entrada y J de salida. Tiempo completo O(I+J+n); con índices de hasta seis cifras, entrada/salida canónicas dan el O(n) habitual. Bases conservan n valores y grupos de índices, O(n) palabras. C++/Java acumulan salida completa, pico O(n+J); Python/Rust retienen entrada completa y temporales de salida, O(I+n+J). Go emite en flujo, O(n) más búferes acotados y dígitos temporales. Las cadenas de salida cuentan.

Ejemplo propio4,8,15: aristas1,2 pesan4,7, arista3 pesa11; reparto guardado válido aunque programas intercambien grupos. Círculo no constante tiene subida y bajada estrictas: ausencia de bajada fuerza igualdad por desigualdades cerradas. Caso sin bajadas equivale a todos iguales; una arista contra n−1 válido. No buscar suma de subconjuntos. Peso≤999999999, total≤99999999900000; checker que suma necesita64 bits, programas en flujo solo comparan valores acotados.

## Soluciones optimizadas

Optimizados conservan primer valor y anterior, marcan aristas estrictamente descendentes y cierran con primer valor. Iguales van a otra parte; todos iguales asigna arista1 al primer grupo, mientras base puede elegir última, también válido. Dos recorridos de marcas imprimen grupos sin valores ni listas completas de índices.

C++ asigna realmente bitset<100000> independiente de n actual, dos búferes4096 bytes fread/fwrite y16 dígitos: O(MAX_FRIENDS) bits más búferes, MAX_FRIENDS=100000, no n bits dinámicos. Go []bool longitud n y búferes32768 de entrada/salida; Java boolean[n], dos flujos32768 y diez dígitos temporales. Rust Vec<bool> son bytes booleanos ordinarios, no bitset empaquetado, con flujos bloqueados y búfer. Python bytearray(n), bloques16384 bytes y token numérico incompleto, lotes1024 cadenas de índices; listas split y lotes cuentan en pico. Números acotados limitan resto y lotes. Estas cuatro versiones O(n) bytes más búferes fijos; tiempo incluye J.

Par Java ACTUAL: base#11321928 0.171s/8996KB, optimizado#11317394 0.156s/656KB. Se elimina comparación0.140s/9008KB sin identificar historial, pues no describe base actual. Todos los pares ID/tiempo/memoria intactos, incluido C++ optimizado#11326979 0.015s/136KB. Observaciones no garantizan aceleración portable. Cinco bases preservadas.

## Notas por lenguaje

Cinco familias usan [criterios compartidos](../../RATING_CRITERIA.md): top10 O top15% ordinario, empates y porcentajes arriba.1–10 rivales elegibles del compilador exacto sustituyen puestos con referencia primera/segunda/tercera,15% y al menos un tick temporal mostrado. Memoria nuestra<1024KB se omite; si no, AMBAS. Antes de cohorte excluir autor propio y tiempos ajenos<0.015s; suelo solo a nuestros tiempos menores. Sin regla de mejora30% ni admisión sin rivales.

C++ optimizado136KB cumple tiempo1/33; base2652KB falla tiempo23/33 y memoria27/33. Go UN exacto1.14,#10539151 0.078s/8608KB, límites0.093s/9899.20KB: optimizado0.031s/1068KB cumple AMBAS, base0.109s/8676KB falla tiempo. Java CINCO exactos1.8, tercero#10538536 0.187s/6040KB, límites0.21505s/6946.00KB: base0.171s/8996KB falla memoria, optimizado656KB solo tiempo cumple. Python CINCO exactosCPython3.12 (familia moderna incluye seisPyPy), tercero#11140422 0.187s/22260KB, límites0.21505s/25599.00KB: base0.156s/21304KB y optimizado0.125s/1164KB cumplen AMBAS, base ya cubre familia. Rust no tiene rival actual1.75; dos antiguos1.45 dan fallback explícito de puestos ordinarios. Base tiempo/memoria3/3 y optimizado1/3 cumplen top10, memoria optimizado304KB omitida. Muestra no vacía del mismo lenguaje, no aprobación sin rivales. Sin cambios de estrellas ni registro cualitativo.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [2156_math_constructive.cpp](2156_math_constructive.cpp) | G++ 13.2 x64 | math, constructive | O(I+J+n) | AC | 0.093 s | 2652 KB | 11321927 |
| [2156_math_constructive.go](2156_math_constructive.go) | Go 1.14 x64 | math, constructive | O(I+J+n) | AC | 0.109 s | 8676 KB | 11322054 |
| [2156_math_constructive.java](2156_math_constructive.java) | Java 1.8 | math, constructive | O(I+J+n) | AC | 0.171 s | 8996 KB | 11321928 |
| [2156_math_constructive.py](2156_math_constructive.py) | Python 3.12 x64 | math, constructive | O(I+J+n) | AC | 0.156 s | 21304 KB | 11321930 |
| [2156_math_constructive.rs](2156_math_constructive.rs) | Rust 1.75 x64 | math, constructive | O(I+J+n) | AC | 0.078 s | 8860 KB | 11321931 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [2156_math_constructive_optimized.cpp](2156_math_constructive_optimized.cpp) | G++ 13.2 x64 | math, constructive | O(I+J+n) | AC | 0.015 s | 136 KB | 11326979 |
| [2156_math_constructive_optimized.go](2156_math_constructive_optimized.go) | Go 1.14 x64 | math, constructive | O(I+J+n) | AC | 0.031 s | 1068 KB | 11317380 |
| [2156_math_constructive_optimized.py](2156_math_constructive_optimized.py) | Python 3.12 x64 | math, constructive | O(I+J+n) | AC | 0.125 s | 1164 KB | 11317384 |
| [2156_math_constructive_optimized.rs](2156_math_constructive_optimized.rs) | Rust 1.75 x64 | math, constructive | O(I+J+n) | AC | 0.046 s | 304 KB | 11317388 |
| [2156_math_constructive_optimized.java](2156_math_constructive_optimized.java) | Java 1.8 | math, constructive | O(I+J+n) | AC | 0.156 s | 656 KB | 11317394 |

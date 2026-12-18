# 2182. Botellas que se multiplican según los unos del número de su caja

[Timus 2182](https://acm.timus.ru/problem.aspx?space=1&num=2182) · dificultad 663 · dp, combinatorics

Problema original de Artyom Kutuzov, del Concurso por Equipos de Programación de los Urales 2024.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Las botellas numeradas 1 … 2ⁿ − 1 van a las cajas con los mismos
números. Meter una botella en la caja k crea una botella nueva con número
popcount(k), la cantidad de unos de k en binario, salvo que sea el propio
k; la nueva botella va a su caja y hace lo mismo. Para q cajas, imprimir
cuántas botellas acaban en ellas. Los límites son 1 segundo y 256 MB.

## Entrada

Tres líneas: entero n (1≤n≤60), entero q (1≤q≤100000), luego q etiquetas enteras aᵢ∈[1,2ⁿ−1], posiblemente repetidas. Solo existen cajas de ese rango.

## Salida

Imprimir q recuentos en UNA línea, en el MISMO ORDEN de consultas, separados por espacios simples.

## Evaluación

Manifiesto exact: run_tests.py compara cadenas completas tras rstrip() en ambas. Ignora blancos finales, no iniciales, cambios de espacios/saltos internos, ceros iniciales ni números adicionales. Cada cuenta es única.

## Ejemplos

### Ejemplo 1

Entrada:

```
2
3
3 2 1
```

Salida:

```
1 2 3
```

## Solución

Sea M=2ⁿ−1, L=min(60,M). Definir c(k) SOLO para cajas existentes1≤k≤M y C(n,k)=0 si k>n. Una botella en j>1 genera popcount(j)<j, cadena termina en1 que no genera. Para k existente, c(k)=1+Σc(j), solo j existentes distintos de k con popcount(j)=k.

Para1≤k≤L separar original de cada fuente y extras: c(k)=1+C(n,k)−[k=1]+Σ(c(j)−1), corrección solo k<j≤L con popcount(j)=k. Cajas sobre L, si existen, tienen una. Más precisamente, sobre n no hay extras porque etiquetas originales tienen hasta n unos. Recorrer de L hacia1 usa cuentas terminadas. n=1 solo caja1; n=2 solo1,2,3, por tanto4…60 NO entran en suma. Bases ya limitan L y C(n,k)=0 resuelve k>n.

Cada cadena, incluyendo la botella original, visita una caja fija como máximo una vez, pues etiquetas bajan hasta1. Así1≤c(k)≤M<2⁶⁰ y c(1)=M, cabe64 bits con/sin signo. Producto binomial intermedio k*C(n,k)≤60*C(60,30)=7095874893891685440<2⁶³: multiplicar y después dividir exactamente, sin flotantes.

I bytes entrada,J salida. Tiempo completo conservador base O(I+J+n²+L²), operaciones64 bits/popcount acotadas constantes, n,L≤60, consultas O(q). C++/Go/Java/Rust construyen Pascal(n+1)² y O(L)cuentas; Python usa math.comb exacto y lista temporal de etiquetas pequeñas coincidentes, sin matriz Pascal. Pico base C++ O(n²+L+J), Go O(n²+L) más scanner/writer acotados, Java/Rust O(I+n²+L+J), Python O(I+L+q+J) más trabajo comb acotado. Entrada,tokens y formato cuentan; preparación fija no implica espacio total constante en q.

Ejemplo propio n=2 consulta3,2,1: original3 crea2 y1, original2 crea1, original1 para. Cuentas1,2,3 muestran por qué excluir caja4 inexistente.

## Soluciones optimizadas

Calcular C(n,k) por multiplicación/división exacta sucesiva, iniciar d(k)=1+C(n,k)−[k=1] para1≤k≤n, y recorrer k>1 descendente pasando SOLO d(k)−1 a d(popcount(k)). Originales de fuentes ya incluidos en base binomial; pasar todo duplica. n≤2ⁿ−1 garantiza1…n existentes incluso n=1. Sobre n queda una. C++ optimizado usa last=min(n,2ⁿ−1), igual a n aquí; otros cuatro usan n directamente.

Cachear textos decimales pequeños y emitir en flujo. C++ realmente61cuentas/61×21 caracteres y búferes32768 entrada/salida; Go61arreglos fijos,entrada4096 y salida con búfer; Rust61cuentas/textos fijos y flujos bloqueados con búfer. Java arreglos dinámicosn+1/flujos bytes; Python n+1cuentas/textos,bloques65536 con token pendiente y lotes4096 referencias de textos cacheados. Contar temporales split/join; etiquetas hasta19 cifras acotan volumen. Tiempo optimizado O(I+J+n), espacio dinámico O(n) más búferes fijos, capacidad real MAX_BITS=60 en C++/Go/Rust, sin entrada/salida completa proporcional a q. Cinco bases y comentarios preservados.

## Notas por lenguaje

[Criterios compartidos](../../RATING_CRITERIA.md): top10 O top15%, empates y porcentaje arriba.1–10 rivales del compilador EXACTO sustituyen puestos con referencia primera/segunda/tercera,15% y al menos un tick mostrado. Memoria propia<1024KB omitida; si no,AMBAS. Excluir autor propio y tiempos ajenos<0.015s antes de cohorte; suelo solo a nuestros tiempos menores. Sin primer puesto,mejora30% ni admisión sin rivales.

C++ optimizado160KB tiempo3/48 cumple,base668KB tiempo38/48 falla aun omitiendo memoria. Go UN exacto1.14,#11180413,límites0.17940s/6895.40KB: base0.031s/4308KB cumple AMBAS,optimizado0.046s/924KB solo tiempo. Java DOS exactos1.8,SEGUNDO#10983873,límites0.93380s/9609.40KB: base0.14s/24916KB falla memoria,optimizado0.14s/500KB solo tiempo cumple. Python NUEVE exactosCPython3.12,TERCERO#11065471,límites0.1610s/14467.00KB: base0.109s/12936KB y optimizado0.109s/1876KB cumplen AMBAS,base ya cubre familia. Rust UN exacto1.75,#10883351,límites0.062s/8960.80KB: base0.046s/6904KB cumple AMBAS,optimizado0.031s/212KB solo tiempo. Versiones distintas existentes preservadas,sin copias idénticas. Pares AcceptedID/tiempo/memoria/compilador intactos,incluidoGo/Rust optimizado#11322385/#11322386;sin cambios de estrellas/registro cualitativo. Observaciones de caché,no puestos vivos ni garantías portables.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [2182_dp_combinatorics.cpp](2182_dp_combinatorics.cpp) | G++ 13.2 x64 | dp, combinatorics | O(I+J+n^2+L^2) | AC | 0.125 s | 668 KB | 11321973 |
| [2182_dp_combinatorics.go](2182_dp_combinatorics.go) | Go 1.14 x64 | dp, combinatorics | O(I+J+n^2+L^2) | AC | 0.031 s | 4308 KB | 11321784 |
| [2182_dp_combinatorics.java](2182_dp_combinatorics.java) | Java 1.8 | dp, combinatorics | O(I+J+n^2+L^2) | AC | 0.14 s | 24916 KB | 11321975 |
| [2182_dp_combinatorics.py](2182_dp_combinatorics.py) | Python 3.12 x64 | dp, combinatorics | O(I+J+n^2+L^2) | AC | 0.109 s | 12936 KB | 11321977 |
| [2182_dp_combinatorics.rs](2182_dp_combinatorics.rs) | Rust 1.75 x64 | dp, combinatorics | O(I+J+n^2+L^2) | AC | 0.046 s | 6904 KB | 11321980 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [2182_dp_combinatorics_optimized.java](2182_dp_combinatorics_optimized.java) | Java 1.8 | dp, combinatorics | O(I+J+n) | AC | 0.14 s | 500 KB | 11317427 |
| [2182_dp_combinatorics_optimized.py](2182_dp_combinatorics_optimized.py) | Python 3.12 x64 | dp, combinatorics | O(I+J+n) | AC | 0.109 s | 1876 KB | 11317438 |
| [2182_dp_combinatorics_optimized.cpp](2182_dp_combinatorics_optimized.cpp) | G++ 13.2 x64 | dp, combinatorics | O(I+J+n) | AC | 0.031 s | 160 KB | 11320975 |
| [2182_dp_combinatorics_optimized.go](2182_dp_combinatorics_optimized.go) | Go 1.14 x64 | dp, combinatorics | O(I+J+n) | AC | 0.046 s | 924 KB | 11322385 |
| [2182_dp_combinatorics_optimized.rs](2182_dp_combinatorics_optimized.rs) | Rust 1.75 x64 | dp, combinatorics | O(I+J+n) | AC | 0.031 s | 212 KB | 11322386 |

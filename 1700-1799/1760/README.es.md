# 1760. Trabajo infernal

[Timus 1760](https://acm.timus.ru/problem.aspx?space=1&num=1760) · dificultad 681 · math

Problema original de Alexander Ipatov, del XI Concurso Individual Abierto de la Universidad Estatal de los Urales, 13 de marzo de 2010.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

n elementos se copian en el mismo orden en dos cuadernos, a por página
en el primero y b por página en el segundo. Contar los pares de
elementos que están en una misma página del primer cuaderno pero en
páginas distintas del segundo.

Límite de tiempo: 2.0 segundos. Memoria: 64 MB.

## Entrada

a, b y n (1 ≤ a, b ≤ n ≤ 25 000 000).

## Salida

El número de esos pares.

## Evaluación

Comparación exacta de tokens: imprimir un entero con el número de pares no ordenados. Se ignora espacio exterior; signos, ceros iniciales, fracciones, valor incorrecto o tokens extra/ausentes fallan al diferir del token esperado canónico. Sin tolerancia numérica.

## Ejemplos

### Ejemplo 1

Entrada:

```
5 3 12
```

Salida:

```
13
```

### Ejemplo 2

Entrada:

```
3 6 13
```

Salida:

```
0
```

## Solución

La respuesta son los pares en una misma página del primer cuaderno,
n div a páginas llenas de C(a, 2) pares más C(n mod a, 2), menos los
pares en una misma página de ambos. Los saltos de página de los dos
cuadernos cortan la fila en trozos, y los pares en una misma página de
ambos son la suma de C(len, 2) sobre los trozos.

Esa suma se toma página a página sobre el cuaderno de páginas más
grandes: cada una de esas páginas queda cortada por las pequeñas en un
comienzo, algunas páginas pequeñas enteras y una cola, lo que cuesta
O(1) por página grande. Los saltos de ambos cuadernos se repiten cada
L = lcm(a, b) elementos, así que cuando L ≤ n la suma de un periodo se
multiplica por n div L y se suma el resto. En cualquier caso se
recorren a lo sumo unas √n páginas grandes: si L ≤ n hay
L / max(a, b) = min(a, b) / gcd(a, b) por periodo, a lo sumo √L, y si
L > n entonces max(a, b) > √n. El trabajo es `O(√n)`.

Nuestro primer ejemplo tiene 21 pares en páginas del primero. Los trozos comunes miden 3,2,1,3,1,2 y aportan 8 pares: respuesta 13. En el segundo toda página del primero cabe dentro de una del segundo: respuesta cero.

Trampas:

- la respuesta llega a unos 3·10¹⁴, más de 32 bits;
- recorrer los n elementos es demasiado lento en algunos lenguajes, y
  recorrer cada página del tamaño menor también cuando es diminuto;
- lcm(a, b) puede llegar a 6·10¹⁴, así que se calcula como a / gcd · b
  en 64 bits.

Enumeración independiente de pares comprueba todo a,b≤n≤32. Un recuento por posición verifica los casos actuales y entradas grandes adicionales; la aritmética Rust extraída se prueba con control de desbordamiento. Todos los fuentes pasan la batería completa; se distingue del tiempo del juez.

## Soluciones optimizadas

Sean P(p)=floor(n/p)·C(p,2)+C(n mod p,2), s=min(a,b), L=max(a,b), g=gcd(L,s), c=s/g, T=L·c. Un corte a desplazamiento r de una página pequeña elimina r(s−r) pares; respuesta=P(a)−P(s)+loss. Como L≥s, cada página pequeña contiene a lo sumo un corte grande interior. Los desplazamientos no nulos de un período son g,2g,…,(c−1)g en algún orden: total g²·c(c−1)(c+1)/6. Java/Go multiplican por floor(n/T) y recorren cortes de n mod T. El último aporta r·min(s−r,registros restantes), truncando la última página. Si L es múltiplo de s no hay pérdida. La fórmula completa solo se evalúa con T≤n, guardia que también acota el producto de64bits. Restan O(√n) cortes por el mismo argumento de períodos/páginas grandes, más gcd logarítmico.

Rust elimina el recorrido residual. Sean K=floor((n−1)/L), t=L mod s y qᵢ=floor(t·i/s), 0≤i<K. Residuos rᵢ=t·i−s·qᵢ cubren los cortes salvo el último; i=0 aporta cero. Se necesitan tres momentos M(N,m,A,B)=(S,W,Q)=Σ(qᵢ, i·qᵢ, qᵢ²), qᵢ=floor((A·i+B)/m), i=0..N−1. Con I=N(N−1)/2 y J=N(N−1)(2N−1)/6: implantar las identidades siguientes.

I=K(K−1)/2; J=K(K−1)(2K−1)/6; M(K,s,t,0)=(S,W,Q).

R=t·I−s·S; R₂=t²·J−2·t·s·W+s²·Q.

δ=0 (K=0); δ=r·min(s−r,n−K·L), r=(K·L) mod s (K>0).

loss=s·R−R₂+δ.

answer = P(a) − P(s) + loss.

Para M extraer u=floor(A/m), v=floor(B/m), dejando α=A mod m, β=B mod m. La altura reducida es H=floor((α(N−1)+β)/m). N=0 da ceros; H=0 da momentos reducidos cero y evita dividir por α=0. Si no, el primer índice con cociente al menos j+1 es ceil((m(j+1)−β)/α), con momentos (X,Y,Z)=M(H,α,m,m+α−1−β). Contar capas horizontales da S=H·N−X, W=H·I−(Z−X)/2, Q=N·H²−2Y−X. Restaurar la parte lineal: S′=S+uI+vN, W′=W+uJ+vI, Q′=Q+2(uW+vS+uvI)+u²J+v²N; S,W derechos son reducidos. Cada denominador recursivo pasa a ser un resto no nulo: descenso euclídeo, tiempo/pila O(log min(a,b)), sin recorrer páginas/cortes. Rust usa intermediarios signed128 y convierte el resultado no negativo a u64.

## Notas por lenguaje

Todas las bases usan el mismo barrido de intersecciones grandes O(√n) más gcd. C++/Java/Rust base tienen pila logarítmica de gcd recursivo; Go gcd iterativo. Python lee una línea entera y Rust base toda entrada: añadir O(I) físico. Otro estado base O(1). Java compacto cambia Scanner por BufferedInputStream; Go tiene entrada64/salida24bytes y maneja interrupciones/escrituras parciales. Rust compacto entrada128/salida24bytes, entrada C e I/O directo CRT/POSIX, más recursión logarítmica de momentos. Salida máxima15dígitos+salto: C(25000000,2)=312499987500000. Bases/periódicos usan64bits, lcm≤625000000000000; numerador periódico solo si T≤n, donde g²c³≤s·n≤n²: productos caben en64bits. No calcular incondicionalmente la fórmula cúbica.

Pares Accepted: Java compacto #11318053 0.109s/404KB frente a base #11321939 0.156s/1572KB; Go #11321947 0.015s/288KB frente a #11322287 0.031s/1132KB; Rust #11323414 0.046s/60KB frente a #11321938 0.046s/212KB. Observaciones medidas, no aceleración universal.

[Criterios comunes](../../RATING_CRITERIA.md): top10 O top15%, solo tiempo bajo1024KB; referencia escasa con1–10rivales exactos y mayor límite relativo/de un tick, excluyendo tiempos ajenos menores de0.015s. Caché: C++28rivales,base112KB pasa tiempo1/29. Java6exactos,tercero#6874479(0.265s/832KB) da0.30475s/956.80KB:base pasa tiempo, falla memoria; compacto404KB solo tiempo pasa. CPython0exactos pero4PyPy actuales: clasificación familiar normal,base552KB tiempo1/5 pasa. Rust0actuales amplía a1Rust1.45,ambos tiempo1/2 pasan. Go0ajenos incluso ampliando: revisión cualitativa individual del compacto exacto contra C++ Accepted prueba identidad periódica, productos protegidos y barrido/almacenamiento acotados. Sin puesto Go inventado; se retira estrella obsoleta. Bases conservadas; las aptas no requieren duplicado rápido.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1760_math.cpp](1760_math.cpp) | G++ 13.2 x64 | math | O(sqrt(n)) | AC | 0.015 s | 112 KB | 11321937 |
| [1760_math.go](1760_math.go) | Go 1.14 x64 | math | O(sqrt(n)) | AC | 0.031 s | 1132 KB | 11322287 |
| [1760_math.java](1760_math.java) | Java 1.8 | math | O(sqrt(n)) | AC | 0.156 s | 1572 KB | 11321939 |
| [1760_math.py](1760_math.py) | Python 3.12 x64 | math | O(sqrt(n)) | AC | 0.093 s | 552 KB | 11321885 |
| [1760_math.rs](1760_math.rs) | Rust 1.75 x64 | math | O(sqrt(n)) | AC | 0.046 s | 212 KB | 11321938 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1760_math_optimized.java](1760_math_optimized.java) | Java 1.8 | math | O(sqrt(n)) | AC | 0.109 s | 404 KB | 11318053 |
| [1760_math_optimized.go](1760_math_optimized.go) | Go 1.14 x64 | math | O(sqrt(n)) | AC | 0.015 s | 288 KB | 11321947 |
| [1760_number_theory_math.rs](1760_number_theory_math.rs) | Rust 1.75 x64 | number_theory, math | O(log n) | AC | 0.046 s | 60 KB | 11323414 |

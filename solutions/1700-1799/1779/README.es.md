# 1779. El gran equipo

[Timus 1779](https://acm.timus.ru/problem.aspx?space=1&num=1779) · dificultad 344 · constructive

Problema original de Ivan Burmistrov, del XV Campeonato Abierto por Equipos de Programación de la Universidad Estatal de los Urales.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Construir un grafo de amistades entre n estudiantes en el que no haya
tres estudiantes con el mismo número de amigos, o informar de que no
existe.

Límite de tiempo: 0.5 segundos. Memoria: 64 MB.

## Entrada

n (3 ≤ n ≤ 200).

## Salida

Imprimir k amistades en primera línea y exactamente k líneas de extremos, estudiantes1..n. Grafo no dirigido, sin bucles ni pares no ordenados repetidos; cada grado, incluido cero, aparece como mucho dos veces. Se admite cualquier grafo válido. Para imposibilidad se prescribe solo -1; nuestra construcción demuestra existencia para todo n legal.

## Evaluación

El checker constructivo usa tokens, no texto exacto ni saltos del ejemplo. Normalmente exige enteros no negativos de solo dígitos: k y2k extremos exactos. Verifica rangos, extremos distintos, unicidad no ordenada y multiplicidades de grado en TODOS los n vértices, incluidos aislados. Permite orden/orientación de pares, espacio y ceros iniciales; rechaza signos, fracciones, tokens extra/ausentes y grafos inválidos. Ignora grafo esperado. Solo si el esperado contiene exactamente -1 confía en esa bandera y exige -1; no prueba imposibilidad por sí mismo. Todo n legal tiene testigo aquí, así que los casos válidos actuales rechazan -1. Sin tolerancia numérica.

## Ejemplos

### Ejemplo 1

Entrada:

```
8
```

Salida:

```
12
1 2
1 3
1 4
1 5
1 6
1 7
2 3
2 4
2 5
2 6
3 4
3 5
```

## Solución

Unir i<j si i+j>n. Vértice i tiene i candidatos n−i+1..n, excluyéndose solo si2i>n: grado dᵢ=i−[2i>n]. Grados1..n−1 aparecen una vez salvo floor(n/2),dos veces. Ningún grado triple; todo n es factible sin rama -1. Sumar grados da k=floor(n/2)·ceil(n/2)=floor(n²/4)≤10000: n=2h produce h² y n=2h+1,h(h+1).

Bases examinan≤n(n−1)/2≤19900pares: O(n²)tiempo y O(n²)pares/salida retenidos. C++/Go guardan arrays de pares, Java StringBuilder, Python pares/líneas/unión, Rust Vec y salida formateada. Añadir O(I) físico para lectores de línea/String completo. Compactos transmiten, explicado abajo. Incluye salida real: extremos≤tres cifras, cuenta construida≤cinco.

Ejemplo propio n=8 lista complemento i+j≤8:12amistades,grados6,5,4,3,3,2,1,0, válido con estudiante aislado. Nuestros fuentes imprimen otro grafo válido de16aristas; checker acepta ambos. Se verifican multiconjuntos de grados,cuentas y aceptación semántica en todo n3..200,aparte de tiempos Accepted históricos.

## Soluciones optimizadas

Go/Rust imprimen k=floor(n/2)·ceil(n/2), luego j=max(i+1,n−i+1)..n para cada i. Omiten pares rechazados y emiten mismo grafo base. Tiempo O(n²), estado auxiliar de grafo/salida constante, sin lista ni respuesta entera; búferes de biblioteca fijos reutilizados. Rust aún lee línea entera: añadir O(I) físico.

Go usa24bytes temporales: cabecera≤10000más salto ocupa6bytes,par≤3+1+3+1=8bytes. Reutiliza prefijo i,añade j después y bufio.Writer consume/copia antes de reutilizar scratch. Sin slice oculto creciente de toda salida. Rust escribe pares con writeln! a BufWriter y vacía normalmente. Aritmética native≤n²≤40000.

Accepted emparejados intactos: Go compacto0.031s/912KB frente base0.015s/2140KB;Rust compacto0.015s/216KB frente base0.015s/644KB. Go reduce memoria medida,aumenta tiempo;Rust empata tiempo. Bases aptas cubren requisitos rápidos sin duplicados idénticos;se conservan todas simples.

## Notas por lenguaje

[Criterios comunes](../../RATING_CRITERIA.md): top10 O top15%,solo tiempo bajo1024KB;1–10rivales exactos usan referencia escasa en vez de puesto,mayor límite temporal relativo/de un tick. Excluir tiempos ajenos menores0.015s;sin meta primer puesto ni regla30%mejora.

Caché C++24,base268KB pasa solo tiempo1/25. Java20,base2568KB pasa AMBAS tiempo4/21 memoria9/21,quitar estrella. CPython TRES exactos(no los ochoPython/PyPy),tercero#10601023(0.125s/17172KB),límites0.14375s/19747.80KB:base1952KB pasa AMBAS,quitar estrella. Rust0actuales amplía a unRust1.45:base644KB/compacto216KB pasan solo tiempo1/2,sin revisión cualitativa necesaria.

Go sin rivales ni ampliando al lenguaje. Revisión individual de base y Go distinto en flujo contra C++ Accepted exacto: mismo grafo válido,≤19900comprobaciones/10000aristas emitidas,formato entero acotado,O(n²)base frente estado constante de grafo/salida compacto. Admisión cualitativa,no puesto inventado ni métricas mezcladas. Revisión antigua de modelo base conservada bajo nueva individual;Go en flujo recibe nueva revisión individual y se quita estrella por evidencia. IDs/pares de tablas intactos.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1779_constructive.cpp](1779_constructive.cpp) | G++ 13.2 x64 | constructive | O(n^2) | AC | 0.015 s | 268 KB | 11328303 |
| [1779_constructive.go](1779_constructive.go) | Go 1.14 x64 | constructive | O(n^2) | AC | 0.015 s | 2140 KB | 11289749 |
| [1779_constructive.java](1779_constructive.java) | Java 1.8 | constructive | O(n^2) | AC | 0.109 s | 2568 KB | 11289754 |
| [1779_constructive.py](1779_constructive.py) | Python 3.12 x64 | constructive | O(n^2) | AC | 0.093 s | 1952 KB | 11289751 |
| [1779_constructive.rs](1779_constructive.rs) | Rust 1.75 x64 | constructive | O(n^2) | AC | 0.015 s | 644 KB | 11289755 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1779_constructive_optimized.go](1779_constructive_optimized.go) | Go 1.14 x64 | constructive | O(n²) | AC | 0.031 s | 912 KB | 11311102 |
| [1779_constructive_optimized.rs](1779_constructive_optimized.rs) | Rust 1.75 x64 | constructive | O(n²) | AC | 0.015 s | 216 KB | 11310555 |

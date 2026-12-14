# 1272. Conectar componentes de túneles con el mínimo de puentes

[Timus 1272](https://acm.timus.ru/problem.aspx?space=1&num=1272) · dificultad 144 · dsu

Problema original de Magaz Asanov (preparado por Igor Goldberg), del Campeonato de la Universidad Estatal de los Urales, 25 de octubre de 2003.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Una ciudad tiene 1 ≤ N ≤ 10000 islas, 0 ≤ K ≤ 12000 túneles y 0 ≤ M ≤ 12000 puentes. Todos los enlaces juntos conectan las islas. Construye un metro conectado con el mínimo número total de cruces y, entre esas redes, minimiza los puentes. Imprime cuántos puentes necesita.

Límite de tiempo: 1 segundo. Memoria: 64 MB.

## Entrada

N, K y M, luego K túneles y M puentes, cada uno como dos números de
isla entre 1 y N.

## Salida

El menor número de puentes.

## Evaluación

Las pruebas del repositorio comparan exactamente los tokens de salida; los espacios entre tokens no son significativos.

## Ejemplos

### Ejemplo 1

Entrada:

```
7 4 4
1 2
2 3
4 5
6 7
1 3
2 4
5 6
6 7
```

Salida:

```
2
```

## Solución

Una red conexa de N vértices necesita al menos N−1 cruces, alcanzables con un árbol generador. Unimos los extremos de todos los túneles y obtenemos C componentes. Para construir el árbol conservamos solo las uniones exitosas: forman un bosque de N−C aristas. Conectar C componentes exige al menos C−1 puentes. La conectividad total garantiza un árbol de puentes tras contraerlas, así que existen. Obtenemos N−1 cruces y el mínimo C−1 puentes. Los túneles repetidos, bucles y puentes internos a una componente no alteran el argumento.

Las bases nativas enlazan raíces sin rango con reducción de caminos por mitades. La cota amortizada es O((N+K)log(N+1)), no inversa de Ackermann; un find puede ser lineal ([Tarjan–van Leeuwen, lemas 7–8](https://doi.org/10.1145/62.2160)). Añadimos O(Iᶜ) por bytes consumidos y prelectura acotada. C++/Go/Java básicos paran tras los túneles; Python/Rust básicos leen todo. Guardan N+1 padres más búferes acotados o O(I) texto/tokens. No hace falta lista de puentes. Con N=1 o una componente de túneles la respuesta es cero.

## Soluciones optimizadas

C++ analiza con un búfer de 4096 bytes y reserva 10001 padres globales en vez de vector; Go analiza bytes con bufio.Reader y guarda padres uint16, suficientes para IDs≤10000. Ambos conservan enlace sin rango y reducción por mitades, consumiendo puentes sin almacenarlos. Tiempo O((N+K)log(N+1)+Iᶜ), espacio fijo O(W+B) en C++ para W=10000, o O(N+B) en Go.

Python combina unión por tamaño y división de caminos: guarda el padre antiguo, conecta al abuelo y avanza al padre antiguo, no al nuevo como la reducción por mitades. Las raíces negativas guardan tamaños. Analiza tokens necesarios en bloques de 1024 bytes y termina al quedar una componente; N=1 o K=0 retorna sin DSU. Tiempo amortizado O(N+K·α(N)+Iᶜ), espacio O(N+B). Se conservan las bases DSU legibles.

Las parejas de las tablas muestran igual tiempo y menos memoria en C++/Go, y menos tiempo y memoria en Python. El adaptador Java igualaba tiempo con más memoria; Rust de entrada en flujo era más lento que su base admisible. Los candidatos redundantes se preservan en privado con comentarios.

## Notas por lenguaje

La auditoría numérica admite las alternativas C++/Go conservadas y Java/Rust básicos. Python se cubre con DSU compacto por tamaño; su base legible permanece sin exigir clasificación rápida. Las tablas actuales contienen parejas Accepted de fuentes exactas, sin recibos pendientes. Se aplican los [criterios compartidos](../../RATING_CRITERIA.md), solo tiempo con memoria estrictamente menor que 1024 KB.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1272_dsu.cpp](1272_dsu.cpp) | G++ 13.2 x64 | dsu | O((N+K)log(N+1)+Iᶜ) amortized | AC | 0.015 s | 216 KB | 11331137 |
| [1272_dsu.go](1272_dsu.go) | Go 1.14 x64 | dsu | O((N+K)log(N+1)+Iᶜ) amortized | AC | 0.031 s | 1396 KB | 11331005 |
| [1272_dsu.java](1272_dsu.java) | Java 1.8 | dsu | O((N+K)log(N+1)+Iᶜ) amortized | AC | 0.109 s | 472 KB | 11331044 |
| [1272_dsu.py](1272_dsu.py) | Python 3.12 x64 | dsu | O((N+K)log(N+1)+Iᶜ) amortized | AC | 0.125 s | 3220 KB | 11331064 |
| [1272_dsu.rs](1272_dsu.rs) | Rust 1.75 x64 | dsu | O((N+K)log(N+1)+Iᶜ) amortized | AC | 0.015 s | 724 KB | 11331101 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1272_dsu_optimized.cpp](1272_dsu_optimized.cpp) | G++ 13.2 x64 | dsu | O((N+K)log(N+1)+Iᶜ) amortized | AC | 0.015 s | 128 KB | 11331138 |
| [1272_dsu_optimized.go](1272_dsu_optimized.go) | Go 1.14 x64 | dsu | O((N+K)log(N+1)+Iᶜ) amortized | AC | 0.031 s | 924 KB | 11331006 |
| [1272_dsu_optimized.py](1272_dsu_optimized.py) | Python 3.12 x64 | dsu | O(N+K·α(N)+Iᶜ) amortized | AC | 0.078 s | 828 KB | 11341130 |

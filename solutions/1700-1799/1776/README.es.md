# 1776. Fuegos artificiales del aniversario

[Timus 1776](https://acm.timus.ru/problem.aspx?space=1&num=1776) · dificultad 465 · dp

Problema original de Alex Samsonov, del XV Campeonato Abierto por Equipos de Programación de la Universidad Estatal de los Urales.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

n cohetes están en fila. La primera salva lanza los dos cohetes de los
extremos. Antes de cada salva siguiente, en cada tramo no vacío de
cohetes entre dos vecinos ya lanzados se elige un cohete al azar, con
igual probabilidad, y todos los elegidos salen en esa salva. Las salvas
van cada diez segundos, y el espectáculo acaba con la salva que lanza
el último cohete. Hallar la duración esperada del espectáculo en
segundos.

Límite de tiempo: 1.0 segundo. Memoria: 64 MB.

## Entrada

n (3 ≤ n ≤ 400).

## Salida

La duración esperada con un error absoluto o relativo de a lo sumo
10⁻⁶.

## Evaluación

El comparador float:1e-6 exige un único token numérico finito x. Para esperado y acepta |x−y|≤10⁻⁶·max(1,|y|), tolerancia absoluta o relativa. Admite espacio y formas decimales/exponenciales equivalentes; falla NaN, infinito, tokens extra/ausentes y error excesivo. Se imprime esperanza, no horario ni simulación aleatoria.

## Ejemplos

### Ejemplo 1

Entrada:

```
12
```

Salida:

```
56.41093474427
```

## Solución

Tras la primera salva en tiempo cero quedan m=n−2 cohetes interiores. Hᵢ cuenta salvas adicionales para i cohetes, pⱼ(i)=Pr(Hᵢ≤j). Vacíos terminan inmediatamente: pⱼ(0)=1, p₀(i)=0 para i>0. Un tramo no vacío lanza un cohete uniforme y deja tamaños independientes l e i−1−l: pⱼ(i)=Σₗ₌₀ⁱ⁻¹ pⱼ₋₁(l)·pⱼ₋₁(i−1−l)/i. Si i≤j la probabilidad es exactamente1, pues cada ronda no vacía lanza al menos uno.

Duración10·E[Hₘ]=10·Σⱼ₌₀ᵐ⁻¹(1−pⱼ(m)); la primera salva no añade demora. Las bases guardan dos filas y paran cuando la cola calculada baja de10⁻¹⁵. Para R≤m rondas: O(R·m²), peor caso O(m³), espacio DP vivo O(m). Copias de filas y cortes temporales Python añaden espacio lineal, no tabla completa. Pocas decenas de rondas son observación bajo estos límites, no garantía asintótica.

En aritmética exacta las colas no crecen y se anulan en m: omitir después de cola δ cuesta como mucho10·m·δ, menos3.98·10⁻¹² al umbral. La suma float añade redondeo propio; se verifican los398 n legales contra cotas de probabilidades por conteos enteros de permutaciones. La altura asintótica de árbol aleatorio sola no prueba exactitud. Ejemplo propio n=12, diez interiores: esperanza exacta31985/567segundos, salida56.41093474427.

## Soluciones optimizadas

Go/Rust compactos usan dos filas fijas de399elementos y calculan todas las rondas1..m, sumando colas finitas0..m−1. Para tamaño i son iguales los términos l e i−1−l: sumar2·p(l)·p(i−1−l) para l<i/2 y añadir p(i/2)² si i impar. Tamaño≤ronda se fija exactamente1, índice cero sigue1; intercambiar filas evita nuevas asignaciones. Tiempo O(m³), DP vivo O(m); puede ejecutar más rondas que la base temprana, no aceleración universal.

Go usa entrada cruda32bytes, salida64 y dos arrays globales; Rust getchar/putchar C, C main y dos arrays de pila (6384bytes de probabilidades). Segundos≤10m≤3980, escalado10⁹≤3.98·10¹² cabe en int64/u64 y es menor2⁵³. Nueve decimales dan error de formato≤0.5·10⁻⁹. Máximo cuatro cifras enteras, punto, nueve fraccionarias y salto:15bytes; temporal20dígitos y salidaGo64 bastan. Retorno por C main vacía stdout C en Rust.

Pares Accepted intactos: Go compacto0.015s/308KB frente a base0.031s/1228KB; Rust compacto0.046s/52KB frente a base0.015s/240KB. Rust aumenta tiempo medido y reduce memoria. Bases conservadas; C++/Java/Python reutilizan bases aptas sin duplicados idénticos.

## Notas por lenguaje

C++ asigna vector previo reutilizando capacidad; bases Go copian con append y Java/Rust clonan cada ronda. Python referencia fila vieja, crea nueva y dos cortes temporales por convolución: máximo vivo O(m). Python lee línea entera, Rust base todo String: añadir O(I) bytes físicos; otros búferes de entrada/runtime acotados aquí. Formato base11decimales añade≤0.5·10⁻¹¹ error.

[Criterios comunes](../../RATING_CRITERIA.md): top10 O top15%, solo tiempo bajo1024KB;1–10resultados ajenos exactos sustituyen puesto por referencia escasa y mayor límite relativo/de un tick. Excluir tiempos ajenos menores0.015s. C++44rivales:base192KB pasa solo TIEMPO1/45,memoria2/45 no exigida. Java12:base1932KB pasa tiempo5/13 memoria4/13. CPython sin rival exacto pero ocho PyPy actuales:ranking familiar normal,base1296KB pasa AMBAS tiempo5/9 memoria4/9; quitar estrella antigua. No son ocho pares exactos CPython para referencia escasa.

Go/Rust sin resultados ajenos tras ampliar al lenguaje. Revisiones cualitativas individuales comparan Go compacto,Rust base,Rust compacto intactos con C++ Accepted exacto, verificando recurrencias,trabajo/memoria acotados,formato sin inventar puestos. Se conserva procedencia previa de modelo paraRustbase/Gocompacto;Rustcompacto es revisión individual nueva. Se retiran estrellas por esa evidencia cualitativa. Probabilidades comprobadas en398entradas legales,permutaciones pequeñas exactas y cotas enteras rigurosas de colas; pruebas native completas se cuentan aparte.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1776_dp.cpp](1776_dp.cpp) | G++ 13.2 x64 | dp | O(R*m^2), worst O(m^3) | AC | 0.015 s | 192 KB | 11328299 |
| [1776_dp.go](1776_dp.go) | Go 1.14 x64 | dp | O(R*m^2), worst O(m^3) | AC | 0.031 s | 1228 KB | 11289721 |
| [1776_dp.java](1776_dp.java) | Java 1.8 | dp | O(R*m^2), worst O(m^3) | AC | 0.14 s | 1932 KB | 11328301 |
| [1776_dp.py](1776_dp.py) | Python 3.12 x64 | dp | O(R*m^2), worst O(m^3) | AC | 0.265 s | 1296 KB | 11328302 |
| [1776_dp.rs](1776_dp.rs) | Rust 1.75 x64 | dp | O(R*m^2), worst O(m^3) | AC | 0.015 s | 240 KB | 11289726 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1776_dp_optimized.go](1776_dp_optimized.go) | Go 1.14 x64 | dp | O(m³) | AC | 0.015 s | 308 KB | 11315269 |
| [1776_dp_optimized.rs](1776_dp_optimized.rs) | Rust 1.75 x64 | dp | O(m³) | AC | 0.046 s | 52 KB | 11315900 |

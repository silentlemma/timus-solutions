# 2220. Media de 1 / mcd sobre todos los pares hasta N

[Timus 2220](https://acm.timus.ru/problem.aspx?space=1&num=2220) · dificultad 685 · number_theory

Problema original de Vadim Barinov, de la clasificatoria del Campeonato Regional de los Urales ICPC 2025.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Hallar la media de 1 / gcd(i, j) sobre todos los pares 1 ≤ i ≤ j ≤ N,
módulo 10⁹ + 7. Los límites son 1.5 segundos y 512 MB.

## Entrada

Una línea enteroN,1≤N≤10000000;P=1000000007 primo. Cada par NO ORDENADO con repetición1≤i≤j≤N una vez,incluida diagonal;Q=N(N+1)/2 pares.

## Salida

Media racional reducidaa/b:imprimir único entero0≤x<P conb·x≡a(mod P),no aproximación decimal ni texto de fracción. Todo gcd<P;Q no es cero móduloP puesN,N+1<P y2invertible. Todo denominador necesario es invertible.

## Evaluación

Manifiesto exact:run_tests.py compara cadenas completas tras rstrip() en ambas. Solo blancos finales ignorados,no iniciales,ceros iniciales,signo más,fracciones/decimales ni tokens extra. Salida un residuo canónico entero.

## Ejemplos

### Ejemplo 1

Entrada:

```
6
```

Salida:

```
927777785
```

### Ejemplo 2

Entrada:

```
11
```

Salida:

```
86320457
```

### Ejemplo 3

Entrada:

```
13
```

Salida:

```
629314982
```

## Solución

Se agrupan los pares por su mcd d. Escribiendo i = da y j = db, los
pares con mcd d son los pares coprimos a ≤ b ≤ ⌊N / d⌋, y hay
Φ(⌊N / d⌋) de ellos, donde Φ(m) = φ(1) + … + φ(m). Así la suma es

Σ sobre d de Φ(⌊N / d⌋) / d,

que al final se divide entre los N(N + 1) / 2 pares.

⌊N / d⌋ toma O(√N) valores distintos, y en cada bloque de d con el mismo
cociente la suma necesita Φ de ese cociente por la diferencia de números
armónicos H(right) − H(left − 1) módulo el primo.

- Φ en todos los cocientes sale de una criba de φ hasta una cota y, por
  encima, de la identidad Φ(x) = x(x + 1) / 2 − Σ sobre d ≥ 2 de
  Φ(⌊x / d⌋), de nuevo agrupada por cocientes, empezando por los
  argumentos menores.
- Los números armónicos necesitarían un inverso para cada d hasta 10⁷.
  La solución guarda en cambio F = d! y W = d! · H(d), actualizados con
  W ← W · d + F y F ← F · d, y toma un inverso de F por bloque. La
  versión en Python junta ocho pasos consecutivos en uno usando el
  producto de los ocho factores y su derivada.

Corte REAL de todas fuentesL=min(N,100000),C=floor(N/(L+1)). Arreglo pequeñoL+1,grandeC+1,índicedrepresentax=floor(N/d)>L;d decreciente producexcreciente. Cociente anidadofloor(floor(N/d)/k)=floor(N/(d·k))es cociente deN;si>L,menor quex y ya disponible. Como máximo99argumentos grandes,no caché recursivo de todoN.

CribaO(L log log(L+2)),prefijosO(L). Cadax=floor(N/d)tieneO(√x)bloques;sumando1≤d≤C daO(√N·√C)=O(N/√(L+1))siC>0,cero trabajo grande siC=0. Armónicos recorrenNfactores;O(√N)bloques,cada potenciaO(log P),más inversa final. Tiempo completo de aritmética unitariaO(I+N+L log log(L+2)+N/√(L+1)+√N log P),Ibytes entrada. Corte fijo no justifica antiguoO(N^(3/4))aislado. ArreglosO(L+C+1)palabras;Python/Rust retienen entradaO(I+L+C+1),C++/Go/Java lectores acotados. Cinco bases preservadas.

Bases guardan prefijosφexactos en64bits con signo/enterosPython,Φ(x)≤x(x+1)/2≤50000005000000. Go/Rust optimizados pequeñosuint32/u32 RESIDUOSmodP,grandes64con signo normalizados. Recurrencia grande calculada en64con signo y luego reducida a residuo canónico;resta total≤(x-1)(P-1)<10^16,segura. Aquí cada residuo guardado no superaΦexacto no negativo,por lo que restas parciales no hacen negativo el triangular inicial;normalización positiva adicional es defensiva. Productos de residuos y suma de dos<2(P-1)^2<2^63. No prefijos exactos en32con signo.

Ejemplos propiosN=6,11,13,derivados sumando literalmenteFraction(1,gcd(i,j))parai≤j/dividiendoQ,distintos a originales.

## Soluciones optimizadas

Go/Rust optimizados agrupan CUATRO actualizaciones,bases una. R(t)=∏(t+j),R′/R=Σ1/(t+j),así(F,W)→(F·R,W·R+F·R′)modP,conF VIEJO paraW. Restos cortos individuales/grupo nunca cruza bloque de cociente. También prefijos pequeños64exactos→32residuos. AúnNfactores.

AMBOSPython ya agrupan OCHO y comparten totient_sums/arreglos/orden de grandes. x=i(i+7),paresx,x+6,x+10,x+12,derivada multiplicadx/di=2i+7;es común,no diferencia optimizada. Base forma productos grado8sin módulo intermedio,creando enteros grandes. Optimizado reducex,outer,inner,product y etapasderivative móduloPantes de multiplicar. Derivar algebraicamente antes de evaluar modularmente,no derivar operación discontinua del resto. Más módulos a cambio de enteros menores enPyPy. xcrudo≤N(N+7),dos términos de derivada antes de módulo≤(4P+24)(P-1)<2^63;sumas posteriores<2(P-1)^2. Base puede cientos de bits en dominio acotado;tiempo trata aritmética acotada como unitaria,no teorema de complejidad de bits paraNmayor.

Ocho fuentes/comentarios/pares intactos:Go base#11322081 0.078s/1908KB frente#11317204 0.046s/1504KB;PyPy base#11322169 1.328s/5096KB frente#11317253 0.343s/4016KB;Rust base#11321807 0.062s/1000KB frente#11322387 0.046s/612KB. Observación no razón portable de aceleración;ambosPython conservan intérprete aceptado realPyPy3.10.

## Notas por lenguaje

[Criterios comunes](../../RATING_CRITERIA.md):top10 O top15%,empates/porcentaje arriba;1–10rivales compiladorEXACTO sustituyen puestos con primera/segunda/tercera referencia,15% y mínimo un tick mostrado. Memoria nuestra<1024KBomitida,si no AMBAS. Excluir autor propio/tiempos ajenos<0.015s antes de cohorte;suelo solo nuestros menores. Sin primer puesto/ganancia30%/admisión sin rivales.

C++1196KB AMBAS tiempo1/41/memoria1/41. Java DOSexactos1.8,SEGUNDO#11171998límites1.70660s/184924.60KB,base0.421s/1252KB AMBAS. PyPy UNexacto3.10,#11206387límites0.96945s/139881.40KB,base1.328s/5096KB falla tiempo,opt0.343s/4016KB AMBAS. Rust UNexacto1.75,#11247180límite0.53820s,base1000KB/opt612KB soloTIEMPO. Base apta no necesita copia.

Go CEROajenos en todas versiones del caché familiar completo,numéricoDESCONOCIDO. Gooptimizado#11317204intacto tiene revalidación cualitativa individual independiente frente aC++#11321803intacto bajo contrato actual completo. Registro anterior asistido por modelo preservado literalmente como evidencia histórica. EstrellaGo retenida comoDESCONOCIDO,no fallo conocido/puesto inventado. C++/Java lectores acotados(JavaBufferedInputStream8192bytes predeterminados),Go bufio.Reader/fmt.Fscan;Rust/Python toda entrada. Nativos potencia binaria iterativa,Pythonpow(...,P-2,P).

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [2220_number_theory.cpp](2220_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(I+N+L log log(L+2)+N/√(L+1)+√N log P) | AC | 0.046 s | 1196 KB | 11321803 |
| [2220_number_theory.go](2220_number_theory.go) | Go 1.14 x64 | number_theory | O(I+N+L log log(L+2)+N/√(L+1)+√N log P) | AC | 0.078 s | 1908 KB | 11322081 |
| [2220_number_theory.java](2220_number_theory.java) | Java 1.8 | number_theory | O(I+N+L log log(L+2)+N/√(L+1)+√N log P) | AC | 0.421 s | 1252 KB | 11318205 |
| [2220_number_theory.py](2220_number_theory.py) | PyPy 3.10 x64 | number_theory | O(I+N+L log log(L+2)+N/√(L+1)+√N log P) | AC | 1.328 s | 5096 KB | 11322169 |
| [2220_number_theory.rs](2220_number_theory.rs) | Rust 1.75 x64 | number_theory | O(I+N+L log log(L+2)+N/√(L+1)+√N log P) | AC | 0.062 s | 1000 KB | 11321807 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [2220_number_theory_optimized.go](2220_number_theory_optimized.go) \* | Go 1.14 x64 | number_theory | O(I+N+L log log(L+2)+N/√(L+1)+√N log P) | AC | 0.046 s | 1504 KB | 11317204 |
| [2220_number_theory_optimized.py](2220_number_theory_optimized.py) | PyPy 3.10 x64 | number_theory | O(I+N+L log log(L+2)+N/√(L+1)+√N log P) | AC | 0.343 s | 4016 KB | 11317253 |
| [2220_number_theory_optimized.rs](2220_number_theory_optimized.rs) | Rust 1.75 x64 | number_theory | O(I+N+L log log(L+2)+N/√(L+1)+√N log P) | AC | 0.046 s | 612 KB | 11322387 |

\* El corte de clasificación no contiene envíos comparables en Go de otros autores.

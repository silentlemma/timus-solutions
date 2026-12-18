# 1223. El menor número de lanzamientos de huevos que halla el piso crítico

[Timus 1223](https://acm.timus.ru/problem.aspx?space=1&num=1223) · dificultad 292 · dp

Problema original del folclore, propuesto por Alexander Klepinin, del séptimo concurso universitario de programación de la Universidad Estatal de los Urales.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Hay `f` pisos, numerados del 1 al `f`, y `e` huevos iguales,
con `1 ≤ e, f ≤ 1000`. El valor desconocido `E` pertenece a `0..f`:
un huevo resiste desde cualquier piso no superior a `E` y se rompe por encima.
Si se rompe desde el primer piso, `E = 0`; si resiste desde el piso `f`, `E = f`.

Halla el mínimo número de lanzamientos que determina `E` en el peor caso.
Se pueden reutilizar los huevos intactos. Hay como máximo 1000 consultas;
el par `0 0` termina la entrada y no cuenta como consulta.

Límite de tiempo: 1 segundo. Límite de memoria: 64 MB.

## Entrada

Una consulta por línea: el número de huevos y el número de pisos.

## Salida

Para cada consulta, el menor número de lanzamientos en el peor caso.

## Comprobación

`tests/tests.json` usa `tokens`: compara el texto exacto de cada respuesta decimal en orden, ignorando blancos/saltos de línea entre tokens. Es igualdad léxica, no de enteros interpretados: `03` difiere de `3`. Fallan tokens extra o ausentes; no se responde al `0 0`. El ejemplo propio cruza el límite de capacidad 6/7 con dos huevos. La validación histórica ligada al fuente también comprobó 21000 consultas del PyPy didáctico en lotes de hasta 1000: pisos 1..1000 con huevos 1..20 más 1000 aleatorias. Es un recuento histórico de consultas Python, no 21000 ejecuciones de cada fuente nativo; su oráculo usa `Σ C(d,i)` y búsqueda binaria, independiente de ambos DP.

## Ejemplos

### Ejemplo 1

Entrada:

```
2 6
2 7
3 7
1 1
1000 1000
0 0
```

Salida:

```
3
4
3
1
10
```

## Solución

Las nuevas fuentes didácticas usan el minimax literal. Sea D(e,f)
el mínimo peor caso con e huevos y f pisos. Cero pisos necesita cero
intentos, D(1,f)=f. Un primer lanzamiento desde x deja x−1 pisos y un
huevo menos si se rompe; si resiste, f−x pisos con los mismos huevos.
Así `D(e,f)=1+min₁≤ₓ≤f max(D(e−1,x−1),D(e,f−x))`. Toda estrategia debe
elegir un primer piso y afrontar ambos resultados, dando la cota inferior;
elegir el mejor y continuar óptimamente alcanza la cota.

Recorrer huevos y pisos crecientes deja disponibles la fila anterior y
los pisos menores. Hay F+1 umbrales y dos resultados por intento: hacen
falta al menos `ceil(log₂(F+1))` lanzamientos. Diez huevos alcanzan esa
cota por búsqueda binaria para F≤1000, con hasta diez intentos y una
pérdida por intento; más huevos no ayudan. El límite de diez filas está
demostrado. Con E=10,F=1000: `O(EF²)` preparación, `O(EF)` celdas, `O(1)`
por consulta. Las cinco fuentes nuevas tienen Accepted propio y son las
bases didácticas; Python usa PyPy3.10. Las cinco antiguas conservan todos
sus bytes; no se crean copias optimized idénticas.

## Notas por lenguaje

Rigen los [criterios compartidos](../../RATING_CRITERIA.md) y caché exacta. Cumplen ambos C++, ambos Java, CPython de DP inverso y ambos Rust. PyPy didáctico #11308219 de 0.265 s / 2916 KB falla su comparación numérica y queda sencillo significativo sin estrella. Todas las filas que cumplen numéricamente están bajo 1024 KB, solo exigen tiempo; Python/Rust usan referencias exactas aplicables. Go no tiene rivales en ninguna versión ni puesto numérico. Su fuente optimizado tiene comparación asistida por modelo guardada con adjudicación manual de excepciones del lote, no prueba individual independiente. Bytes candidato/referencia no cambian, pero corregir Checking cambia el vínculo del enunciado: habrá que revisarlo/renovarlo con evidencia real al final. Se conserva neutralmente la marca Go, sin inferir éxito/fallo de datos vacíos.

## Soluciones optimizadas

La aprobación cualitativa anterior de `1223_dp_optimized.go` se ha revalidado individualmente frente a `1223_bruteforce_dp.cpp` con las restricciones y la regla de comprobación actuales. Ambos hashes de fuentes Accepted siguen iguales y candidato y referencia superaron las pruebas actuales del repositorio. El registro privado guarda el vínculo actualizado al enunciado. Esta evidencia corresponde a ese fuente; no asigna un puesto numérico ni aprueba todas las implementaciones distintas.

`1223_dp_optimized.go`. Conserva la DP inversa de lanzamientos, resolviendo cada consulta sin guardar best[11][1001] para todos los pisos. reach[k] cuenta los pisos distinguibles con los lanzamientos actuales; actualiza k en descenso con reach[k]+=reach[k-1]+1 para usar la fila anterior in situ. Para al alcanzar reach[min(e,10)]>=f. Diez huevos bastan para f<=1000: diez decisiones binarias distinguen 1024 resultados. Para consulta i, Kᵢ=min(eᵢ,10) y respuesta Dᵢ, el trabajo total es O(Σ Kᵢ·Dᵢ), no O(1) por consulta. La DP ocupa once int64 más búferes fijos. EOF o 0 0 finaliza sin respuesta adicional. os.Stdin.Read/os.Stdout.Write portables y conversión entera directa usan búferes fijos de entrada y salida de 4096 bytes. Se atienden escrituras parciales antes de reutilizar el búfer de salida. Se conserva la fuente sencilla original con Accepted.

Frente a `1223_dp.go`: tiempo 0.031 s → 0.015 s; memoria 1216 KB → 804 KB.

El antiguo `dp` invierte la pregunta: R(d,e) pisos resolubles con
d intentos y e huevos. El primer intento divide en rama rota, su piso y
rama superviviente: `R(d,e)=R(d−1,e−1)+1+R(d−1,e)`, con bordes cero.
La división es necesaria y alcanzable, por lo que el primer d con
R(d,e)≥f es D(e,f). Incrementar d y escribir cada respuesta cuando se
cubre por primera vez. Saturar capacidades en F es seguro por monotonía;
valores mayores son indistinguibles para consultas legales. Hay hasta F
rondas, pues un huevo mide d pisos con d intentos, y se escribe una vez
cada celda: `O(EF)` preparación/memoria, `O(1)` por consulta. Cada suma
es como máximo `2F+1=2001`, segura en los enteros nativos.

Los archivos de DP inverso son alternativas algorítmicas distintas, no excluidas por regla del 30%. C++, Java y Rust cumplen política común; CPython cubre Python rápido y se conserva PyPy didáctico más sencillo. Los pares históricos Python 0.265 s / 2916 KB y 0.078 s / 812 KB dan 70.6% menos tiempo y 72.2% menos memoria; Java inverso registra 28.4% menos tiempo y más memoria que minimax. Estas diferencias e intérpretes no sustituyen la admisión actual. No se crean copias idénticas.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1223_bruteforce_dp.cpp](1223_bruteforce_dp.cpp) | G++ 13.2 x64 | bruteforce, dp | O(EF^2 + Q) | AC | 0.015 s | 152 KB | 11308226 |
| [1223_bruteforce_dp.go](1223_bruteforce_dp.go) | Go 1.14 x64 | bruteforce, dp | O(EF^2 + Q) | AC | 0.031 s | 1208 KB | 11308230 |
| [1223_bruteforce_dp.java](1223_bruteforce_dp.java) | Java 1.8 | bruteforce, dp | O(EF^2 + Q) | AC | 0.109 s | 584 KB | 11308235 |
| [1223_bruteforce_dp.py](1223_bruteforce_dp.py) | PyPy 3.10 x64 | bruteforce, dp | O(EF^2 + Q) | AC | 0.265 s | 2916 KB | 11308219 |
| [1223_bruteforce_dp.rs](1223_bruteforce_dp.rs) | Rust 1.75 x64 | bruteforce, dp | O(EF^2 + Q) | AC | 0.015 s | 344 KB | 11308239 |

### Otros algoritmos conservados

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1223_dp.cpp](1223_dp.cpp) | G++ 13.2 x64 | dp | O(EF + Q) | AC | 0.015 s | 172 KB | 11283700 |
| [1223_dp.go](1223_dp.go) | Go 1.14 x64 | dp | O(EF + Q) | AC | 0.031 s | 1216 KB | 11283701 |
| [1223_dp.java](1223_dp.java) | Java 1.8 | dp | O(EF + Q) | AC | 0.078 s | 668 KB | 11283703 |
| [1223_dp.rs](1223_dp.rs) | Rust 1.75 x64 | dp | O(EF + Q) | AC | 0.015 s | 376 KB | 11283704 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1223_dp.py](1223_dp.py) | Python 3.12 x64 | dp | O(EF + Q) | AC | 0.078 s | 812 KB | 11283702 |
| [1223_dp_optimized.go](1223_dp_optimized.go) \* | Go 1.14 x64 | dp | O(Σ Kᵢ·Dᵢ) | AC | 0.015 s | 804 KB | 11328268 |

\* Se conserva marca histórica Go optimizado mientras el puesto numérico sea desconocido. La revisión cualitativa separada ligada a fuente/enunciado requiere renovar el vínculo indicado arriba; no tener rivales no prueba incumplimiento.

# 1800. La ley de Murphy

[Timus 1800](https://acm.timus.ru/problem.aspx?space=1&num=1800) · dificultad 169 · math

Problema original de Alex Samsonov, de la subregión oriental del NEERC 2010.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Una tostada, un segmento delgado de longitud l, cae desde la altura h
con la mantequilla hacia abajo, sostenida horizontal. Cae libremente
(g = 9,81 m/s²) y gira alrededor de su centro a ω revoluciones por
minuto en un plano vertical. ¿Qué lado toca primero el suelo? Se
garantiza que no lo toca estando vertical.

Tiempo límite:0.5 segundos. Memoria límite:64MB.

## Entrada

l y h en centímetros y ω en revoluciones por minuto, enteros de 1 a
1000.

## Salida

"butter" o "bread".

## Evaluación

Las pruebas del repositorio comparan exactamente los tokens de salida; los espacios entre tokens no son significativos.

## Ejemplos

### Ejemplo 1

Entrada:

```
20 200 10
```

Salida:

```
butter
```

### Ejemplo 2

Entrada:

```
20 200 30
```

Salida:

```
bread
```

## Solución

Sean H=h/100 metros, semilongitud a=l/200 y velocidad angular w=2πr/60, donde r es rpm de entrada. El centro está a H−gt²/2 y el extremo inferior a f(t)=H−gt²/2−a|sin(wt)|, inicialmente positivo. Primer contacto es el primer valor no positivo; cuarto de vuelta k con k mod4 igual0 o3 da butter, otros bread. Una frontera horizontal comparte cara entre sus dos cuartos; el primer contacto vertical está excluido.

q=π/(2w)=15/r, recorrer[kq,(k+1)q]. En pares |sin| crece, f decrece estrictamente y basta el final. En impares θ=wt−floor(k/2)π∈[π/2,π], f′=−gt−aw cosθ, f″=−g+aw²sinθ, f‴=aw³cosθ≤0. La pendiente es cóncava, comienza negativa y tiene a lo sumo un máximo interior. Bases bisecan f″100 veces para el máximo; si la pendiente allí es positiva, otras100 bisecciones hallan primer cero de f′, mínimo local de f. Comparar mínimo y final con cero: solo el final puede perder contacto interior. Cuartos anteriores descartados, el primero con contacto da la cara correcta.

El centro cae antes de sqrt(20/9.81)<1.428 segundos; con r≤1000 bastan96 cuartos. Barrido completo O(Q·100), Q≤96, escrito O(r) con pasos fijos, estado geométrico O(1). Python y Rust base guardan entrada física O(I) en memoria/tiempo; C++ y compactos Java/Go/Rust usan búfer de flujo/recarga acotado; Java docente conserva Scanner, cuyo almacenamiento interno es distinto del estado geométrico constante. No se relaja precisión ni se calcula solo caída del centro.

Ejemplos propios con20cm y200cm:10rpm toca en cuarto0(butter),30rpm en cuarto1(bread). Pruebas cubren segmento largo bajo, vecinos verticales, contacto horizontal exacto y mínimo interior impar con final positivo. En centímetros enteros, primer contacto vertical equivale a(2h−l)r²=981·15²·n² para n impar positivo: antes de ese instante el centro es más alto y desplazamiento≤a, así todos los huecos previos son positivos. Generadores excluyen igualdad exactamente;19,500,15 no está definido, alturas499/501 son vecinos válidos de caras opuestas.

Pruebas independientes subdividen tiempo acotando por separado centro y desplazamiento, sin resolver raíces de f′/f″. Cotas inferiores positivas descartan intervalos, muestras negativas prueban contacto y aritmética racional entera evalúa extremos, incluida igualdad horizontal válida. Hay margen numérico conservador; es validación dirigida, no exhaustividad de1000³ entradas.

## Soluciones optimizadas

Se conservan los diez fuentes byte por byte. C++ compacto cambia solo scanf/puts, cálculo100pasos igual a base. Rust compacto conserva barrido completo,60pasos en ambas bisecciones, getchar/putchar y entrada C sin String/vector de entrada. Los intervalos impares positivos tienen razón de extremos≤2,60 divisiones por dos alcanzan precisión double; se conserva mínimo interior y paridad absoluta.

Python compacto empieza en max(0,floor(t₀/q)−1), t₀=sqrt(2max(0,H−a)/g). Antes no hay contacto porque desplazamiento≤a; cuarto previo protege redondeo y contacto llega antes del siguiente extremo vertical desde t₀, quedando como máximo cuatro cuartos próximos. Conserva AMBAS bisecciones de curvatura y pendiente con60pasos. Entrada física sigue completa O(I), solo geometría constante; print,stdout.flush,os._exit completan salida antes de omitir cierre del intérprete. Un fuente seleccionado CPython, sin copia PyPy.

Java tiene DOS ramas. Con A=aw²≤g, pendiente impar≤(−gπ/2+A)/w<0 y par negativa: hueco siempre decrece. Raíces estiman primeros índices vertical/horizontal no positivos; evaluar alturas corrige índices. Elegir j=min(vertical,horizontal), el extremo más temprano, y después k=j−1 para el cuarto QUE LO CONTIENE. No significa tomar el cuarto anterior al del primer contacto. Trabajo constante salvo correcciones acotadas.

Con A>g Java también empieza cerca de t₀ con cuarto de seguridad. Calcula una vez peakOffset=asin(g/A)/w; máximo de pendiente impar en b−peakOffset. Solo conserva60bisecciones del cero de pendiente, NO bisección base de curvatura ni barrido desde cero. Mínimos interiores y extremos siguen necesarios. Búfer64bytes con recarga, salida completa/flush antes de Runtime.halt(0). Go compacto recorre desde0, usa mismo pico analítico y conserva100bisecciones del cero; lector256bytes recargable y conversión especializada sin fmt, tres tokens de hasta cuatro cifras.

Pares separados: Java actual#11327885,0.093s/512KB, docente#11304238,0.109s/1576KB; optimizado anterior#11307242,0.125s/376KB es otro histórico. CPython actual#11327037,0.078s/1008KB frente a docente#11289938,0.093s/592KB:16.13% menos tiempo mostrado,70.27% MÁS memoria; afirmación global30% falsa. PyPy anterior#11325886,0.125s/412KB es otro intérprete/ejecución, no prestar memoria a fila CPython. C++#11307243,0.015s/100KB frente0.015s/372KB; Rust#11325533,0.031s/60KB frente0.046s/236KB; Go#11329344,0.015s/836KB frente0.031s/1084KB. Son observaciones, no regla separada de mejora ni garantía de repetir un tick. Ningún fuente o medida Accepted cambia.

## Notas por lenguaje

Aplicar [criterios comunes](../../RATING_CRITERIA.md): primeros10 O15% todas las familias, solo tiempo bajo1024KB;1–10 rivales exactos usan referencia prescrita y mayor límite relativo/de un tick. Excluir tiempos ajenos inferiores0.015s, sin redondearlos hacia arriba. Sin regla separada de primer puesto o mejora30%; comparaciones en caché.

C++49 rivales actuales, ambos tiempo1/50 pasan. Go UN exacto#9074586,0.015s/1020KB, límites0.031s/1173.00KB: base0.031s/1084KB pasa AMBAS, compacto0.015s/836KB solo tiempo pasa. Java31 rivales: base tiempo11/32,memoria21/32 falla; compacto tiempo5/32 pasa solo con512KB.

Python254 rivales actuales de familia(239CPython,15PyPy), puestos ordinarios: docente96/255 falla, CPython compacto2/255 pasa.1008KB está bajo1024, memoria252/255 ignorada, sin estrella pendiente ni meta propia de primer puesto. Rust no tiene actual, ampliación UN Rust1.58: ambos tiempo2/2 pasan primeros10 ordinarios solo tiempo bajo1024KB; no admisión cualitativa/mejora ni referencia escasa EXACTA. Todos los compactos sin estrellas concuerdan con regla actual; bases y sus propios pares Accepted intactos.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1800_math.cpp](1800_math.cpp) | G++ 13.2 x64 | math | O(omega) | AC | 0.015 s | 372 KB | 11304236 |
| [1800_math.go](1800_math.go) | Go 1.14 x64 | math | O(omega) | AC | 0.031 s | 1084 KB | 11289935 |
| [1800_math.java](1800_math.java) | Java 1.8 | math | O(omega) | AC | 0.109 s | 1576 KB | 11304238 |
| [1800_math.py](1800_math.py) | Python 3.12 x64 | math | O(omega) | AC | 0.093 s | 592 KB | 11289938 |
| [1800_math.rs](1800_math.rs) | Rust 1.75 x64 | math | O(omega) | AC | 0.046 s | 236 KB | 11304241 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1800_math_optimized.cpp](1800_math_optimized.cpp) | G++ 13.2 x64 | math | O(omega) | AC | 0.015 s | 100 KB | 11307243 |
| [1800_math_optimized.java](1800_math_optimized.java) | Java 1.8 | math | O(Q·60) fallback; O(1) state | AC | 0.093 s | 512 KB | 11327885 |
| [1800_math_optimized.rs](1800_math_optimized.rs) | Rust 1.75 x64 | math | O(Q·60) time; O(1) space | AC | 0.031 s | 60 KB | 11325533 |
| [1800_math_optimized.py](1800_math_optimized.py) | Python 3.12 x64 | math | O(Q·60) time; O(1) auxiliary state | AC | 0.078 s | 1008 KB | 11327037 |
| [1800_math_parsing_optimized.go](1800_math_parsing_optimized.go) | Go 1.14 x64 | math, parsing | O(omega) | AC | 0.015 s | 836 KB | 11329344 |

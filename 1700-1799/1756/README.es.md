# 1756. Excavador y medio

[Timus 1756](https://acm.timus.ru/problem.aspx?space=1&num=1756) · dificultad 179 · math

Problema original de Magaz Asanov, del XI Concurso Individual Abierto de la Universidad Estatal de los Urales, 13 de marzo de 2010.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

m excavadores cavan una zanja en exactamente d₁ días, trabajando todos
cada día. Planificar cuántos excavadores trabajan cada uno de d₂ días
para cavar la misma zanja en exactamente d₂ días contratando el menor
número posible. Se permiten días sin nadie trabajando.

Límite de tiempo: 0.5 segundos. Memoria: 64 MB.

## Entrada

m, d₁ y d₂ (1 ≤ m, d₁, d₂ ≤ 10000).

## Salida

d₂ números: los excavadores que trabajan cada día. Se acepta cualquier
plan óptimo.

Imprimir los d₂ valores en una línea; el último día también puede quedar libre.

## Evaluación

El checker constructivo no usa el archivo de salida esperada. Exige exactamente d₂ tokens enteros no negativos de solo dígitos, suma m·d₁ y máximo como mucho ceil(m·d₁/d₂); el total positivo fuerza el pico óptimo. Admite cualquier reparto óptimo, reordenado o desigual, incluso último día libre. Acepta espacios y ceros iniciales; rechaza signos, fracciones, total/pico incorrectos y tokens extra/ausentes. Sin tolerancia numérica.

## Ejemplos

### Ejemplo 1

Entrada:

```
2 3 8
```

Salida:

```
0 0 1 1 1 1 1 1
```

## Solución

La zanja requiere W = m·d₁ días-excavador. Hay que contratar tantos
excavadores como trabajan el día de más carga, y d₂ días con a lo sumo
k excavadores cada uno dan a lo sumo k·d₂ días-excavador, así que hacen
falta al menos ⌈W / d₂⌉. Esa cantidad basta: con W = q·d₂ + r, se ponen
q excavadores en d₂ − r días y q + 1 en los otros r. `O(d₂)`.

Nuestro ejemplo tiene W=2·3=6 en ocho días: dos libres y seis con un trabajador. Contratar uno es óptimo; los días libres también pueden ir al final.

Trampas:

- m·d₁ llega a 10⁸, que cabe en 32 bits pero conviene tenerlo en
  cuenta;
- cuando W < d₂ algunos días no trabaja nadie;
- los números diarios deben sumar exactamente W, no solo alcanzarlo.

Para totales pequeños, DP independiente de capacidad busca el menor máximo diario factible. Se comprueban legalidad de entradas fijas/generadas y optimalidad de planes; todos los fuentes pasan la batería completa. Se distingue del tiempo Accepted.

## Soluciones optimizadas

`1756_math_optimized.java`. Java conserva el plan diario equilibrado: total=m*d1, low=total/d2 y extra=total%d2. Emite d2-extra días con low trabajadores y extra días con low+1, alcanzando el pico mínimo ceil(total/d2). Los días sin trabajadores siguen siendo válidos. Convierte cada uno de los dos números a bytes una vez y reutiliza un bloque de hasta 16384 bytes con grupos espacio-número, sin construir toda la línea ni escribir cada día por separado. Omite tramos vacíos sin alterar el estado del primer número. Tiempo O(d2) con cifras acotadas, espacio auxiliar fijo. Conserva la construcción didáctica.

Accepted exacto Java 1.8 #11327526: 0.093 s / 444 KB. Comparación guardada del 2026-11-20 y caché actual: tiempo 4/54, memoria 1/54. Bajo 1024 KB solo cuenta tiempo y cumple top 10, sin meta separada de primer puesto ni asterisco. Optimizado previo #11307303 (0.171 s / 456 KB) es otro par histórico. Java didáctico conserva 0.125 s / 2020 KB.

- `1756_math_optimized.java`: 0.093 s / 444 KB; base didáctica conservada `1756_math.java`: 0.125 s / 2020 KB.

La solución optimizada en Python formatea una sola vez los dos números
diarios posibles y construye la línea repitiendo las dos cadenas, en
lugar de crear una lista de hasta 10000 enteros y convertir cada uno en
cadena: [1756_math_optimized.py](1756_math_optimized.py).

La solución optimizada en Rust formatea una sola vez los dos números
diarios posibles y los escribe directamente en un `BufWriter`, en lugar
de crear hasta 10000 cadenas y unirlas en otra más:
[1756_math_optimized.rs](1756_math_optimized.rs).

### Mejora medida

Las reducciones emparejadas siguientes son observaciones medidas, no otra regla de admisión. Un valor negativo indica aumento. Se conservan bases; un tick no garantiza aceleración portable.

- `1756_math_optimized.py`: reducción de tiempo +37.60%; reducción de
  memoria +59.93%; base: `1756_math.py`.

- `1756_math_optimized.rs`: reducción de tiempo +51.61%; reducción de
  memoria +68.39%; base: `1756_math.rs`.

## Notas por lenguaje

W=m·d₁≤10⁸ y las cuentas caben en signed32; bastan native64 y enteros Python. Con anchura decimal acotada, escribir d₂ valores necesita O(d₂) tiempo. C++/Go emiten en flujo con estado y búferes constantes. Java base construye StringBuilder completo; Python guarda lista diaria y cadenas unidas; Rust d₂ cadenas y su unión: espacio de salida O(d₂). Python compacto formatea dos cuentas pero aún construye/recorta toda la respuesta, O(d₂). Rust compacto guarda dos cadenas acotadas y transmite a BufWriter, estado de salida constante. Ambos Rust y Python compacto retienen I bytes físicos; Python sencillo lee una línea completa: añadir máximo O(I). Java compacto usa reader fijo de 4096 bytes; cada tramo no vacío formatea una cuenta, emite la primera sin espacio y repite un bloque propio de hasta 16384 bytes. El tramo vacío vuelve antes de alterar el estado inicial. Sobrecostes de bibliotecas/asignador van aparte.

Se aplican los [criterios comunes](../../RATING_CRITERIA.md): top 10 O top 15% para toda familia, solo tiempo bajo 1024 KB y referencia escasa con 1–10 rivales exactos. Se excluyen tiempos ajenos menores de 0.015 s y se toma el mayor límite relativo/de un tick; sin meta separada de primer puesto o mejora del 30%.

Caché: C++ tiene 71 rivales y base de 124 KB pasa tiempo 1/72. Go tiene un rival exacto #9247940 (0.046 s/1136 KB), límites 0.062 s/1306.40 KB; base 0.031 s/1060 KB pasa ambos. Java tiene 53: base falla tiempo/memoria 24/54, compacto de 444 KB pasa solo tiempo 4/54. CPython tiene cuatro exactos, no las 15 entradas Python/PyPy: tercero #10938442 (0.078 s/1280 KB) da límites 0.093 s/1472 KB; base 0.125 s/1148 KB falla tiempo, compacto 0.078 s/460 KB pasa solo tiempo. Rust no tiene rival actual, pero amplía a dos Rust 1.58: base de 620 KB pasa tiempo 3/3 y compacto de 196 KB tiempo 1/3. Las bases aptas no necesitan copias; se conservan compactos distintos. No hace falta revisión cualitativa sin rivales.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1756_math.cpp](1756_math.cpp) | G++ 13.2 x64 | math | O(d2) | AC | 0.015 s | 124 KB | 11304258 |
| [1756_math.go](1756_math.go) | Go 1.14 x64 | math | O(d2) | AC | 0.031 s | 1060 KB | 11289576 |
| [1756_math.java](1756_math.java) | Java 1.8 | math | O(d2) | AC | 0.125 s | 2020 KB | 11304259 |
| [1756_math.py](1756_math.py) | Python 3.12 x64 | math | O(d2) | AC | 0.125 s | 1148 KB | 11289577 |
| [1756_math.rs](1756_math.rs) | Rust 1.75 x64 | math | O(d2) | AC | 0.031 s | 620 KB | 11304260 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1756_math_optimized.java](1756_math_optimized.java) | Java 1.8 | math | O(d2) time; O(1) auxiliary space | AC | 0.093 s | 444 KB | 11327526 |
| [1756_math_optimized.py](1756_math_optimized.py) | Python 3.12 x64 | math | O(d2) | AC | 0.078 s | 460 KB | 11307291 |
| [1756_math_optimized.rs](1756_math_optimized.rs) | Rust 1.75 x64 | math | O(d2) | AC | 0.015 s | 196 KB | 11307300 |

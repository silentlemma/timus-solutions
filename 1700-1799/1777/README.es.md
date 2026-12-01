# 1777. Anindilyakwa

[Timus 1777](https://acm.timus.ru/problem.aspx?space=1&num=1777) · dificultad 128 · simulation

Problema original de Ivan Burmistrov, del XV Campeonato Abierto por Equipos de Programación de la Universidad Estatal de los Urales.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

En un claro hay tres montones de piedras de tamaños distintos. Cada
persona, por turno, encuentra los dos montones cuyos tamaños difieren
menos y trae un montón nuevo de exactamente esa diferencia; todos los
montones se quedan. Las preguntas terminan con la persona que encuentra
dos montones iguales. ¿A cuántas personas se pregunta?

Límite de tiempo: 0.5 segundos. Memoria: 64 MB.

## Entrada

Los tres tamaños distintos x₁, x₂, x₃ (1 ≤ xᵢ ≤ 10¹⁸).

## Salida

El número de personas preguntadas.

## Evaluación

Comparación exacta de tokens: un entero positivo canónico, contando quien finalmente detecta igualdad. Ignora espacio; ceros iniciales, signos, fracciones, valores erróneos y tokens extra/ausentes fallan si difieren del esperado. Sin tolerancia numérica.

## Ejemplos

### Ejemplo 1

Entrada:

```
21 8 13
```

Salida:

```
6
```

## Solución

Conservar todos los montones, ordenar y tomar menor diferencia vecina: una pareja más cercana es adyacente en orden. Contar persona antes de comprobar cero; si no, añadir diferencia positiva. También cuenta la persona posterior a añadir un tamaño ya existente.

Hay cota de peor caso sin experimentos aleatorios. Sea gⱼ el mínimo de persona j. Montones viejos permanecen, así que mínimos no crecen. Al añadir positivos gⱼ y gⱼ₊₁, luego existen ambos: gⱼ₊₂≤|gⱼ−gⱼ₊₁|. Si gⱼ₊₁≤gⱼ/2, monotonicidad da gⱼ₊₂≤gⱼ/2; en otro caso su diferencia es menor de gⱼ/2. Cada dos turnos adicionales el mínimo al menos se divide por dos hasta terminar. Para A=max(xᵢ)≤10¹⁸, g₁≤A−1<2⁶⁰: llega cero como tarde en persona121. Cota demostrada conservadora; no se declara máximo global exacto al caso Fibonacci observado de85personas.

Para s personas se retienen≤s+2≤123montones. Reordenar/escanear cuesta O(s² log s) y O(s) espacio auxiliar de montones/ordenación; s=O(log A). Bases C++/Go/Java/Rust ordenan cada ronda, Python añade corte temporal O(s) para vecinos. Rust base guarda String físico y Python lee línea entera: añadir O(I) cuando corresponde. Valores/diferencias≤10¹⁸ caben en signed64.

Ejemplo propio21,8,13 da mínimos5,3,2,1,1,0: añade cinco montones y sexta persona detecta igualdad. Simulación independiente de todos los pares verifica conteo/desigualdad de dos turnos, caso85personas y permutaciones; pruebas completas de fuentes se distinguen de tiempos históricos.

## Soluciones optimizadas

[1777_simulation_optimized.cpp](1777_simulation_optimized.cpp) guarda solo menores a≤b y mínimo actual g. Como g≤b−a<b, insertar no altera vecinos fuera de a/b; demás montones no importan para actualizar el mínimo. Nuevo=min(g,|g−a|,b−g), conservar dos menores de a,b,g. Turno O(1), total O(s)=O(log A) tiempo/O(1) estado. Si g=a el siguiente mínimo es cero, contando también el detector final.

Java simplifica misma fórmula: g<a implica b−g≥a−g y next=min(g,a−g); si no, g−a≤g y next=min(g−a,b−g). Parser entero evita Scanner; salida fija1024bytes/temporal10dígitos bastan para respuesta≤121. No supone turnos constantes.

Rust compacto mantiene vector dinámico ordenado, escanea diferencias vecinas e inserta con binary_search. Si g ya existe, cuenta siguiente persona y devuelve sin añadir físicamente duplicado. Escaneos/movimientos O(s²) tiempo/O(s) espacio; s≤121 ahora demostrado, no supuesto de observación85. C getchar/putchar y retorno normal por C main evitan String decodificado/formateado; temporal20dígitos suficiente.

Pares Accepted conservados: C++ compacto0.015s/100KB frente base0.015s/192KB,memoria47.92%menor; Java exacto#11327759 es0.109s/404KB frente base0.14s/1704KB. Optimizado anterior#11304426 0.14s/440KB es par histórico distinto. Rust compacto0.031s/76KB frente base0.046s/252KB. Reducciones medidas no son regla separada30%,meta primer puesto ni aceleración universal. Bases simples conservadas.

## Notas por lenguaje

Aplicar [criterios comunes](../../RATING_CRITERIA.md): top10 O top15% todas familias, solo tiempo bajo1024KB. Con1–10resultados ajenos exactos usar referencia escasa en vez de puesto y mayor límite relativo/de un tick. Excluir tiempos ajenos menores0.015s, no subirlos al mínimo. Instantáneas18noviembre históricas; sin meta separada primer puesto ni admisión30%mejora.

Caché C++79rivales:base192KB y compacto100KB pasan solo tiempo1/80. Go tres exactos,tercero#9176121(0.031s/992KB),límites0.046s/1140.80KB:base0.031s/1124KB pasa AMBAS; límite temporal de un tick completo mostrado. Java76:base tiempo38/77 memoria37/77 falla,compacto404KB solo tiempo8/77 pasa,sin estrella separada de primer puesto. CPython14exactos,ranking familiar normal entre22Python/PyPy,base436KB solo tiempo9/23 pasa.

Rust sin rivales actuales amplía al mismo lenguaje: DOS resultados ajenosRust1.25. Base252KB y compacto76KB pasan solo TIEMPO3/3 por top10. Admisión Rust compacto tiene evidencia numérica de ampliación, no muestra vacía,30%reducción ni revisión manual sin rivales. Almacenamiento dinámico/cota demostrada garantizan corrección aparte del ranking. Se conservan IDs Accepted y pares tiempo/memoria de tablas.

## Soluciones

### Sencillas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1777_simulation.cpp](1777_simulation.cpp) | G++ 13.2 x64 | simulation | O(s^2 log s) for s steps | AC | 0.015 s | 192 KB | 11304057 |
| [1777_simulation.go](1777_simulation.go) | Go 1.14 x64 | simulation | O(s^2 log s) for s steps | AC | 0.031 s | 1124 KB | 11289732 |
| [1777_simulation.java](1777_simulation.java) | Java 1.8 | simulation | O(s^2 log s) for s steps | AC | 0.140 s | 1704 KB | 11304058 |
| [1777_simulation.py](1777_simulation.py) | Python 3.12 x64 | simulation | O(s^2 log s) for s steps | AC | 0.093 s | 436 KB | 11289733 |
| [1777_simulation.rs](1777_simulation.rs) | Rust 1.75 x64 | simulation | O(s^2 log s) for s steps | AC | 0.046 s | 252 KB | 11304059 |

### Optimizadas

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1777_simulation_optimized.cpp](1777_simulation_optimized.cpp) | G++ 13.2 x64 | simulation | O(s) for s steps | AC | 0.015 s | 100 KB | 11304425 |
| [1777_simulation_optimized.java](1777_simulation_optimized.java) | Java 1.8 | simulation | O(s) for s simulation steps; O(1) auxiliary state | AC | 0.109 s | 404 KB | 11327759 |
| [1777_simulation_optimized.rs](1777_simulation_optimized.rs) | Rust 1.75 x64 | simulation | O(s²) for s steps | AC | 0.031 s | 76 KB | 11324872 |

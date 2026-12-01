# 1793. Bandeja 2

[Timus 1793](https://acm.timus.ru/problem.aspx?space=1&num=1793) · dificultad 403 · geometry

Problema original de Sofia Tekhazheva, del Concurso Regional por Equipos de Programación de los Urales 2010.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Una bandeja tiene un fondo de a × b y bordes verticales de altura d. Dos
platos son troncos de cono de la misma altura h, cada uno con un radio
de base y un radio superior mayor. ¿Pueden ponerse ambos platos con la
base entera apoyada en la bandeja?

Límite de tiempo: 1.0 segundo. Memoria: 64 MB.

## Entrada

Exactamente ocho enteros positivos≤1000: primera línea a, b, d; luego r₁, R₁; luego r₂, R₂; última altura común h. Ambos platos cumplen rᵢ<Rᵢ. Las bases deben apoyarse completamente sobre el fondo y los platos permanecen verticales.

## Salida

"YES" si los platos caben; si no, "NO".

## Evaluación

Exactamente un token mayúsculo YES o NO. Comparación exacta ignora espacios; minúsculas, otra escritura y tokens extra/ausentes fallan. La decisión usa enteros exactos y no hay tolerancia de salida flotante. Se permite tangencia.

## Ejemplos

### Ejemplo 1

Entrada:

```
32 36 15
3 8
7 12
10
```

Salida:

```
YES
```

### Ejemplo 2

Entrada:

```
31 36 15
3 8
7 12
10
```

Salida:

```
NO
```

## Solución

A altura z el radio es r+(R−r)z/h. Solo hasta min(d, h) hay paredes, así que la separación lateral necesaria es w=r+(R−r)min(d, h)/h. El centro está en [w, a−w]×[w, b−w], rectángulo no vacío si caben ambos diámetros. Como w≥r, la base también queda dentro. Por encima del borde se permite sobresalir.

La suma de radios de secciones crece con z, máxima arriba en R₁+R₂; la distancia de centros debe ser al menos esa suma. Entre rectángulos permitidos, diferencias máximas horizontal a−w₁−w₂ y vertical b−w₁−w₂ se alcanzan simultáneamente en esquinas opuestas. Prueba necesidad y suficiencia, no solo una colocación candidata. Comparaciones inclusivas admiten tangencia.

Escalar por h: Wᵢ=rᵢh+(Rᵢ−rᵢ)min(d, h). Comprobar 2 max(W₁, W₂)≤min(a, b)h y luego (ah−W₁−W₂)²+(bh−W₁−W₂)²≥((R₁+R₂)h)². Sin división, raíces oepsilon. Wᵢ≤Rᵢh≤10⁶, diámetros≤2·10⁶. Incluso evaluando cuadrados antes del rechazo individual, |dx|, |dy|≤2·10⁶, suma≤8·10¹² y cuadrado requerido≤4·10¹². Productos finales con 64 bits con signo; C++ optimizado puede calcular términos lineales acotados en int y usar long long antes de elevar al cuadrado.

Ocho campos dan O(1) trabajo/estado geométrico. Python y ambos Rust retienen entrada física completa, O(L) tiempo/espacio en longitudL; analizadores incrementales conservan almacenamiento acotado pero leen O(L) bytes. En ejemplos propios, suma de radios de pared 20 y diferencias 12, 16 dan distancia exacta 20 yYES; estrechar una unidad produce 11²+16²=377<400 yNO. Un oráculo racional independiente enumera las 16 parejas de esquinas permitidas sin repetir el atajo escalado.

## Soluciones optimizadas

Se conservan las cinco bases. C++ optimizado rechaza platos individuales antes de productos finales y usa scanf/puts: #11310893, 0.015 s /104 KB, frente a #11325581, 0.015 s /368 KB. Go usa prueba exacta con búfer recargable 64 bytes, enteros positivos, descriptores y gestión EINTR/escrituras parciales: #11311212, 0.015 s /312 KB, frente a #11289865, 0.031 s /1076 KB. No retienen toda entrada, salida YES/NO corta.

Java optimizado usa FastInput con 1024 bytes; main llama nextLong directamente en ocho campos, sin token cached ni String UTF-8 en esta ruta. Exacto #11324814, 0.109 s /504 KB, frente a docente #11289867, 0.156 s /1592 KB. Java docente se conserva por claridad pero falla criterio rápido actual; lo cubre Java optimizado.

Python #11289866, 0.078 s /432 KB, ya cumple criterio temporal escaso. Rust base #11325607, 0.046 s /216 KB, también cumple su límite escaso. Rust distinto con entrada C #11328965, 0.031 s /172 KB, mantiene geometría y String/vector de entrada completa; llama directamente al solucionador y vacía stdout Rust antes de volver a C. Cambia coste de entrada/retorno/salida, no complejidad geométrica o almacenamiento completo. No hacen falta copias idénticas ni mezclar pares medidos.

## Notas por lenguaje

[Criterios comunes](../../RATING_CRITERIA.md): diez primeros O15% para toda familia, solo tiempo bajo1024 KB, referencia escasa prevista con1–10 rivales exactos y mayor límite relativo/de un tick. Excluir tiempos ajenos bajo0.015 s; sin regla separada de primer puesto o mejora30%.

Caché C++26 rivales, ambas tiempo 1/27 pasan. Java 30: base docente tiempo 25/31 y memoria 17/31 FALLA; optimizada 8/31 pasa diez primeros, ignorando 504 KB. Era falso afirmar que todas bases Java/Python/Rust pasan ambas métricas. CPython tiene DOS exactos, no los siete de familia: segundo #10577270, 0.093 s /824 KB, límite 0.109 s; base 0.078 s /432 KB pasa solo tiempo. Rust tiene UN exacto #11109513, 0.031 s /456 KB, límite 0.046 s; base 0.046 s /216 KB y entradaC 0.031 s /172 KB pasan solo tiempo. No sustituir pruebas escasas por puestos familiares ni duplicar archivos.

Go carece de rivales incluso ampliando al lenguaje. Su fuente compacta intacta se revisa individualmente contra C++ compacto Accepted exacto: geometría de pared, máximo en esquinas, tangencia exacta, enteros con signo y E/S acotada. La admisión cualitativa cubre rapidez sin inventar puesto o fallo numérico. Se preserva literal la revisión anterior de modelo; la nueva prueba individual permite retirar estrella y nota obsoletas. Son grupos en caché, no puestos en vivo.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1793_geometry.cpp](1793_geometry.cpp) | G++ 13.2 x64 | geometry | O(1) | AC | 0.015 s | 368 KB | 11325581 |
| [1793_geometry.go](1793_geometry.go) | Go 1.14 x64 | geometry | O(1) | AC | 0.031 s | 1076 KB | 11289865 |
| [1793_geometry.java](1793_geometry.java) | Java 1.8 | geometry | O(1) | AC | 0.156 s | 1592 KB | 11289867 |
| [1793_geometry.py](1793_geometry.py) | Python 3.12 x64 | geometry | O(1) geometric work; O(L) input time/storage | AC | 0.078 s | 432 KB | 11289866 |
| [1793_geometry.rs](1793_geometry.rs) | Rust 1.75 x64 | geometry | O(1) geometric work; O(L) input time/storage | AC | 0.046 s | 216 KB | 11325607 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|---|---|---|---|---|---|---|---|
| [1793_geometry_optimized.cpp](1793_geometry_optimized.cpp) | G++ 13.2 x64 | geometry | O(1) | AC | 0.015 s | 104 KB | 11310893 |
| [1793_geometry_optimized.go](1793_geometry_optimized.go) | Go 1.14 x64 | geometry | O(1) | AC | 0.015 s | 312 KB | 11311212 |
| [1793_geometry_optimized.java](1793_geometry_optimized.java) | Java 1.8 | geometry | O(1) | AC | 0.109 s | 504 KB | 11324814 |
| [1793_geometry_implementation_optimized.rs](1793_geometry_implementation_optimized.rs) | Rust 1.75 x64 | geometry, implementation | O(1) geometric work; O(L) input time/storage | AC | 0.031 s | 172 KB | 11328965 |

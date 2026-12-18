# 1754. Explosión en una pirámide

[Timus 1754](https://acm.timus.ru/problem.aspx?space=1&num=1754) · dificultad 644 · geometry

Problema original de Alexander Ipatov, del XI Concurso Individual Abierto de la Universidad Estatal de los Urales, 13 de marzo de 2010.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un tetraedro tiene vértices de base (x₁,y₁,0), (x₂,y₂,0), (x₃,y₃,0) y ápice (x₄,y₄,H). P=(x₀,y₀,h) está estrictamente dentro. Del presupuesto total m se pagan primero h; cada unidad restante compra una unidad de radio para una esfera centrada en P. Decidir si puede alcanzar cualquier cara, incluida la base.

Límite de tiempo: 0.5 segundos. Memoria: 64 MB.

## Entrada

m, h y H (1 ≤ m, h, H ≤ 1000) y luego los cinco puntos xᵢ, yᵢ
(−1000 ≤ xᵢ, yᵢ ≤ 1000). El punto (x₀, y₀, h) está estrictamente dentro
de la pirámide.

Los 13 valores de entrada son enteros.

## Salida

`YES` o `NO`.

## Evaluación

Se exige exactamente un token YES o NO en mayúsculas. Se ignoran espacios/saltos, pero importan caso y tokens extra/ausentes. Sin tolerancia numérica ni testigo geométrico.

## Ejemplos

### Ejemplo 1

Entrada:

```
13 8 40
5 5
0 0
0 40
40 0
0 0
```

Salida:

```
YES
```

### Ejemplo 2

Entrada:

```
12 8 40
5 5
0 0
0 40
40 0
0 0
```

Salida:

```
NO
```

## Solución

Tras subir quedan m − h de maná, y el campo debe alcanzar el punto más
cercano de la superficie de la pirámide. Desde un punto dentro de un
cuerpo convexo, esa es la distancia al más cercano de los planos de sus
caras: h al suelo y |n·(P − A)| / |n| a una pared por las esquinas A, B
y el vértice, donde n es el producto vectorial de B − A y
(vértice − A). La respuesta es `YES` cuando m − h ≥ 0 y alguna de esas
distancias es a lo sumo m − h.

Una distancia puede ser exactamente m − h, como con una pared vertical,
así que se compara sin redondeo: |n·(P − A)| ≤ k·|n| pasa a ser
(n·(P − A))² ≤ k²·|n|², con k = m − h. El lado izquierdo llega a unos
1,6·10¹⁹, más de 64 bits con signo, así que los productos se hacen en 128 bits, o
con números grandes donde el lenguaje no ofrece otra cosa. `O(1)`.

En nuestros ejemplos P=(5,5,8): distancia 8 a la base, 5 a cada pared vertical y 22/√3 a x+y+z=40. El coste total mínimo es 8+5=13; presupuesto 13 alcanza contacto exacto, 12 deja radio 4 y falla.

Trampas:

- con m < h no se puede pagar el coste inicial de altura;
- la coma flotante con tolerancia puede equivocarse con una distancia
  que se queda justo por encima de m − h;
- las esquinas de la base pueden venir en cualquier sentido.

Un oráculo racional independiente invierte la matriz de coordenadas de vértices para obtener las cuatro desigualdades de caras y compara distancias al cuadrado exactas. Verifica interior estricto, pruebas actuales y reordenaciones de base, aparte de las fórmulas de producto vectorial. Todos los fuentes pasan la batería completa; no se afirma nueva comparación con Accepted ajeno.

## Soluciones optimizadas

Bases y compactos usan la misma prueba geométrica exacta. En el tetraedro convexo la esfera permanece en todos los semiespacios de apoyo hasta tocar un plano de cara; el más cercano determina la frontera. Todos ya comparan productos al cuadrado, sin sqrt, división ni epsilon. Go/Java/Python/Rust compactos retornan NO con k=m−h≤0 (interior estricto), YES con k≥h (base alcanzada) y, en otro caso, paran en la primera cara lateral alcanzable. C++ ya cumple ambos papeles, sin copia.

Python base crea tuplas 3D, listas de diferencias y tuplas normales; compacto usa 13 argumentos escalares y fórmulas directas de tres aristas, con menos objetos temporales. Ambos leen/split toda la entrada y usan enteros exactos. Compacto #11318516: 0.109 s/508 KB frente a base #11321956: 0.078 s/592 KB; ahorra memoria medida pero tarda más, sin garantía de aceleración.

Go base ya usa math/bits.Mul64 para los dos productos completos de 128 bits. Compacto conserva esa aritmética, cambiando fmt por entrada syscall rellenable de 256 bytes y bucle de escritura directa corta, con tres puntos fijos. Java base usa Scanner y productos BigInteger por cara; compacto usa BufferedInputStream y camino long con comprobación: deben caber tanto numerador² como radio²·norma², o mantiene BigInteger. La salida temprana con radio positivo hace segura la división por radio² en el control de desbordamiento. Rust base ya usa i128; compacto conserva i128 y sustituye String/Vec completo y formato por C main, parser rellenable de 128 bytes para 13 enteros con signo y YES/NO estáticos.

Cuatro caras y 13 enteros acotados dan tiempo/estado aritmético O(1). Diferencias≤2000 implican |nx|,|ny|≤2000000, |nz|≤8000000, |reach|≤16000000000 y norma²≤72000000000000: intermediarios previos caben en signed64. Productos finales pueden excederlo: ampliar o usar Mul64/BigInteger antes de multiplicar. Las cotas conservadoras caben en 128 bits. Python completo y Rust sencillo añaden máximo O(I) para I bytes físicos. Búferes fijos y BigInteger acotados no predicen RSS. Parejas de tabla conservadas.

## Notas por lenguaje

Los [criterios comunes](../../RATING_CRITERIA.md) se aplican a todas las familias: top 10 O top 15%, solo tiempo bajo 1024 KB y referencia escasa con 1–10 rivales exactos. Se excluyen tiempos ajenos menores de 0.015 s y se toma el mayor límite relativo/de un tick. Una base apta cubre su lenguaje sin copiarla.

Caché: C++ tiene 31 rivales; base de 108 KB pasa tiempo 1/32. Go amplía de cero actuales a un Go 1.3: base pasa tiempo 1/2 y memoria 2/2; compacto de 276 KB solo tiempo 1/2. Java tiene nueve exactos: tercero #6581151 (0.109 s/412 KB) limita a 0.12535 s/473.80 KB; base 0.14 s/1664 KB falla ambos, compacto 0.125 s/376 KB pasa solo tiempo. CPython tiene seis exactos, no las 11 entradas Python/PyPy: tercero #10935936 (0.078 s/960 KB) da límite 0.093 s. Base 0.078 s/592 KB pasa y cubre Python; compacto 0.109 s/508 KB falla tiempo, por lo que conserva su asterisco como brecha numérica conocida. Rust usa un rival Rust 1.45 tras ampliar: base de 224 KB pasa tiempo 1/2 y compacto de 48 KB tiempo 2/2. No se usan aprobaciones cualitativas por falta de rivales; se conservan bases y variantes distintas.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1754_geometry.cpp](1754_geometry.cpp) | G++ 13.2 x64 | geometry | O(1) | AC | 0.015 s | 108 KB | 11321958 |
| [1754_geometry.go](1754_geometry.go) | Go 1.14 x64 | geometry | O(1) | AC | 0.015 s | 1092 KB | 11322211 |
| [1754_geometry.java](1754_geometry.java) | Java 1.8 | geometry | O(1) | AC | 0.14 s | 1664 KB | 11321955 |
| [1754_geometry.py](1754_geometry.py) | Python 3.12 x64 | geometry | O(1) | AC | 0.078 s | 592 KB | 11321956 |
| [1754_geometry.rs](1754_geometry.rs) | Rust 1.75 x64 | geometry | O(1) | AC | 0.031 s | 224 KB | 11321957 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [1754_geometry_optimized.py](1754_geometry_optimized.py) \* | Python 3.12 x64 | geometry | O(1) | AC | 0.109 s | 508 KB | 11318516 |
| [1754_geometry_optimized.go](1754_geometry_optimized.go) | Go 1.14 x64 | geometry | O(1) | AC | 0.015 s | 276 KB | 11322932 |
| [1754_geometry_optimized.java](1754_geometry_optimized.java) | Java 1.8 | geometry | O(1) | AC | 0.125 s | 376 KB | 11321993 |
| [1754_geometry_optimized.rs](1754_geometry_optimized.rs) | Rust 1.75 x64 | geometry | O(1) | AC | 0.046 s | 48 KB | 11323317 |

\* Las versiones marcadas aún pueden mejorar su clasificación.

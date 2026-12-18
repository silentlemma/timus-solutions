# 2216. Menos ascensores vigilados que toda ruta de abajo arriba debe usar

[Timus 2216](https://acm.timus.ru/problem.aspx?space=1&num=2216) · dificultad 662 · prefix_sums

Problema original de Matvey Dmitriev, de la clasificatoria del Campeonato Regional de los Urales ICPC 2025.

[English](README.md) · [Русский](README.ru.md) · [中文](README.zh.md) · **Español**

## Tarea

Un edificio tiene los pisos 1 … N y K ascensores, y el ascensor i se
mueve entre cualesquiera pisos de [lᵢ, rᵢ]. Poner cámaras en el menor
número de ascensores para que todo el que va del piso 1 al piso N use
al menos un ascensor vigilado, o imprimir −1. Solo se puede ir de un piso
a otro en ascensor, y se garantiza que cualquier piso es accesible desde
cualquier otro. Los límites son 1 segundo y 256 MB.

## Entrada

Primera línea N,K,1≤N,K≤100000; siguientesK líneas lᵢ,rᵢ,1≤lᵢ≤rᵢ≤N. Ascensores distintos aunque coincidan intervalos; se permite lᵢ=rᵢ. Todos los pisos son mutuamente accesibles con los ascensores dados. Un piso común,incluso extremo,permite transbordo; no hace falta hueco compartido. No se garantiza orden.

## Salida

El menor número de cámaras, o −1.

## Evaluación

Manifiesto exact:run_tests.py compara cadenas completas tras rstrip() en ambas. Solo blancos finales ignorados,no iniciales,ceros iniciales,signo más,decimales ni tokens extra. Salida único mínimo de cámaras,o-1 paraN=1.

## Ejemplos

### Ejemplo 1

Entrada:

```
7 3
1 3
3 5
5 7
```

Salida:

```
1
```

### Ejemplo 2

Entrada:

```
4 4
1 2
1 2
2 4
2 4
```

Salida:

```
2
```

## Solución

Para rutas que evitan toda cámara,un ascensor vigilado equivale a eliminado. Si cada hueco aún tiene ascensor sin cámara,todo piso es accesible:desde prefijo alcanzable hasta t,un ascensor que cruce(t,t+1)parte de piso accesible y extiende prefijo;repetir hastaN. Por tanto todo conjunto que bloquee rutas sin cámara elimina todos los ascensores de algún hueco;recíprocamente eliminarlos sí desconecta extremos. Prueba mínimo,no solo cota superior. Un extremo común permite transbordo. N=1 admite ruta vacía sin ascensor,imposible vigilar. Intervalo estacionario suma/resta en mismo índice y se cancela.

En la base, difference[f] corresponde a (f,f+1), con +1 en l y -1 en r. La indexación compacta usa +1 en l-1 y -1 en r-1: entrada i representa (i+1,i+2). La última queda fuera del último hueco; Python la elimina con pop() y Go/Rust recorren N-1 entradas. El comentario describe esa correspondencia exacta.

Diferencias/prefijos/respuesta en magnitud≤K≤100000,32bits con signo seguros;sin signo no apropiado. I bytes entrada,tiempo completoO(I+N+K),arregloO(N),noO(1). Go base conserva ReadAll/arregloint de máquina64bits en x64 aceptado;Python conserva lista de tokens read().split() incluso vía map más lista de diferencias;Rust String completo+i32:O(I+N). C++ flujo/vectorint y Java FastInput real65536bytes/arregloint:O(N)+lectores acotados.

Ejemplo propio1 cadena[1,3],[3,5],[5,7],una cámara en enlace basta,respuesta1. Ejemplo2 dos copias cada[1,2] y[2,4],cada hueco dos ascensores,una cámara deja ruta,respuesta2. Entradas distintas al original,salidas conservadas.

## Soluciones optimizadas

Nueve archivos mismo algoritmo diferencias/mínimo prefijo;optimizaciones cambian lectura,representación y cierre,no prueba del corte. Go cambia ReadAll/intmáquina por bufio.Reader predeterminado4096bytes/ReadByte/N int32,strconv salida. Rust cambia read_to_string completo por locked BufRead fill_buf/consume/N i32. AmbosO(N)+búferes acotados;salida tempranaN=1 segura pues resto no cambia-1.

El Python optimizado anterior renovado lee bloques de 4096 bytes y conserva el token partido, guarda N entradas signed array("i"), elimina la última que no es hueco y calcula min(accumulate(...)) perezoso sin lista de prefijos. Vacía ambas salidas antes de os._exit(0), reduciendo el pico de entrada y omitiendo limpieza tras escribir la respuesta completa. El parsing-optimized separado conserva os.read, N+1 entradas y bucle prefijo explícito. Ambos usan O(N) más bloque/token acotados.

Pares históricos intactos:Python anterior#11317733 0.156s/1560KB frente base#11322090 0.14s/14948KB;Go#11317737 0.031s/1312KB frente#11322089 0.015s/5784KB;Rust#11317747 0.015s/596KB frente#11322092 0.062s/3156KB. Python parsing actual intacto#11328766 0.14s/972KB. Ahorrar memoria/un tick no prueba aceleración portable. El Python renovado tiene Accepted propio #11334131: 0.14 s / 908 KB. Los pares anteriores son observaciones históricas y no describen los nuevos bytes. Se conservan las cinco bases y comentarios sustanciales.

## Notas por lenguaje

[Criterios comunes](../../RATING_CRITERIA.md):top10 O top15%,empates/porcentaje arriba;1–10 rivales compiladorEXACTO sustituyen puestos por primera/segunda/tercera referencia,15% y mínimo un tick mostrado. Memoria nuestra<1024KB omitida,si no AMBAS. Excluir autor propio/tiempos ajenos<0.015s antes de cohorte;suelo solo nuestros menores. Sin primer puesto/ganancia30%/admisión sin rivales.

C++800KB soloTIEMPO9/37. Java DOS exactos1.8,SEGUNDO#11173536 límite0.32315s,nuestro0.125s/960KB soloTIEMPO. Go UN exacto1.14,#11235396 límites0.062s/3468.40KB:base0.015s/5784KB falla memoria,opt0.031s/1312KB AMBAS. Rust DOS exactos1.75,SEGUNDO#11247051 límites0.062s/717.60KB:base0.062s/3156KB falla memoria,opt0.015s/596KB soloTIEMPO. La referencia guardada del compilador Python exacto da 0.35880 s / 1398.40KB. La fuente renovada usa 908KB, por lo que se omite memoria y 0.14 s cumple por tiempo. El parsing-optimized intacto también cumple con 0.14 s / 972KB. El asterisco anterior ya no corresponde a la revisión renovada; se conservan alternativas Accepted distintas y bases.

## Soluciones

### Sencillas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [2216_prefix_sums.cpp](2216_prefix_sums.cpp) | G++ 13.2 x64 | prefix_sums | O(I+N+K) | AC | 0.046 s | 800 KB | 11321723 |
| [2216_prefix_sums.go](2216_prefix_sums.go) | Go 1.14 x64 | prefix_sums | O(I+N+K) | AC | 0.015 s | 5784 KB | 11322089 |
| [2216_prefix_sums.java](2216_prefix_sums.java) | Java 1.8 | prefix_sums | O(I+N+K) | AC | 0.125 s | 960 KB | 11321729 |
| [2216_prefix_sums.py](2216_prefix_sums.py) | Python 3.12 x64 | prefix_sums | O(I+N+K) | AC | 0.14 s | 14948 KB | 11322090 |
| [2216_prefix_sums.rs](2216_prefix_sums.rs) | Rust 1.75 x64 | prefix_sums | O(I+N+K) | AC | 0.062 s | 3156 KB | 11322092 |

### Optimizadas

| Solución | Lenguaje | Enfoque | Complejidad | Veredicto | Tiempo | Memoria | Envío |
|----------|----------|---------|-------------|-----------|--------|---------|---|
| [2216_prefix_sums_optimized.py](2216_prefix_sums_optimized.py) | Python 3.12 x64 | prefix_sums | O(I+N+K) | AC | 0.14 s | 908 KB | 11334131 |
| [2216_prefix_sums_optimized.go](2216_prefix_sums_optimized.go) | Go 1.14 x64 | prefix_sums | O(I+N+K) | AC | 0.031 s | 1312 KB | 11317737 |
| [2216_prefix_sums_optimized.rs](2216_prefix_sums_optimized.rs) | Rust 1.75 x64 | prefix_sums | O(I+N+K) | AC | 0.015 s | 596 KB | 11317747 |
| [2216_prefix_sums_parsing_optimized.py](2216_prefix_sums_parsing_optimized.py) | Python 3.12 x64 | prefix_sums, parsing | O(I+N+K) | AC | 0.14 s | 972 KB | 11328766 |

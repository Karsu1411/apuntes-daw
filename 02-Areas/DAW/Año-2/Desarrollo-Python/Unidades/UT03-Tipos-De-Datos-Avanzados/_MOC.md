---
tipo: moc
ambito: daw/año-2/desarrollo-python/unidades/ut03-tipos-de-datos-avanzados
estado: activo
fecha: 2026-10-27
resumen: "RA4 (15 %): índice de la UT03, cadenas, listas, tuplas y diccionarios en Python, con una nota por concepto, ejercicios que los mezclan y sus variantes para la cola"
autoria: ia
revisado_ia: 
tags: []
cssclasses: [karsu, karsu-tipo-moc]
---

> [!info]- Guía: MOC
> Índice de un proyecto, área o subárea. Siempre **_MOC.md** en la raíz de su carpeta.
> Lista a mano los enlaces principales: son los que cuentan para el grafo.
> Las consultas de abajo se rellenan solas.
> **resumen:** qué es este ámbito, en una línea.
> Un MOC principal (raíz de un proyecto o área) sale sin línea Parte de.

# UT03 — Tipos de datos avanzados

**Parte de:** [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/_MOC|Unidades]]

## Descripción

La UD3 cubre el **RA4** (15 % del módulo): escribir programas que manipulen información con **cadenas, listas, tuplas y diccionarios**, combinados con el `if` y el `for` de la [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/_MOC|UT02]]. Sesiones del 5, 12 y 19 de noviembre.

- **Actividad 3.1, práctica integradora** (10 % del RA4).
- **Prueba individual** (90 % del RA4): en Thonny, sin apuntes, internet ni IA.

Fuentes: la teoría interactiva y los 24 ejemplos guiados del profesor. Cada concepto tiene su nota, pensada como documentación para consultar al programar: qué es, sintaxis, ejemplo mínimo ejecutable (comprobado con `python3`), errores, cuándo usarlo y 1–2 tarjetas (`flashcards/python`).

## Estado actual

Convertida al formato por concepto el 2026-11-21 (antes, un esqueleto con las fechas del plan): 14 notas de concepto. En el plan de estudio entra en el tramo 1 (desde el 1-12), después de la UT01 y la UT02.

## Enlaces clave

**Entregas y prueba**
- Enunciado de la Actividad 3.1 — colecciones

**Colecciones**
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/Elegir-Estructura-De-Datos|Elegir la estructura de datos]]
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/Mutable-E-Inmutable|Mutable e inmutable]]
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/Operador-In|Operador in]]

**Cadenas**
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/Cadenas|Cadenas]]
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/Indices-Y-Slicing|Índices y slicing]]
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/Metodos-De-Cadenas|Métodos de cadenas]]

**Listas y tuplas**
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/Listas|Listas]]
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/Modificar-Listas|Modificar listas]]
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/Recorrer-Colecciones|Recorrer colecciones con for]]
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/Tuplas|Tuplas]]

**Diccionarios**
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/Diccionarios|Diccionarios]]
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/Metodo-Get|Método get()]]
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/Recorrer-Diccionarios|Recorrer diccionarios]]
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/Lista-De-Diccionarios|Lista de diccionarios]]

## En mi entorno

- En clase y en el portátil: **Thonny** (`~/.local/bin/thonny`). Fuera de Thonny: `python3 archivo.py`.
- Carpeta de trabajo: `~/dev/daw/python/ejercicios/ut03/`.
- Para ver qué hay dentro de una colección mientras se depura: el panel **Variables** de Thonny (Ver → Variables), o `print(type(x), x)`.

## Ejercicios

Cada ejercicio mezcla varios conceptos. Ejercicios propios: no son los de la actividad 3.1 ni los de la prueba. Al menos 10 minutos de intento antes de abrir la solución; se ejecutan y se comprueba la salida.

**1. Nombres de archivo (fácil).** *Mezcla: [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/Metodos-De-Cadenas|métodos de cadenas]], [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/Indices-Y-Slicing|slicing]], [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/Operador-In|in]].* Pide el nombre de un archivo. Quita los espacios de los lados; si no tiene punto, di "Sin extensión". Si lo tiene, muestra el nombre y la extensión por separado, la extensión en minúsculas, y di si es una imagen (`jpg`, `png` o `webp`). Prueba con `  Foto.PNG `, `informe.final.pdf` (la extensión es lo que va tras el **último** punto) y `README`.

> [!success]- Solución
> ```python
> archivo = input("Archivo: ").strip()
> if "." not in archivo:
>     print("Sin extensión")
> else:
>     punto = archivo.rindex(".")          # el ÚLTIMO punto
>     nombre = archivo[:punto]
>     extension = archivo[punto + 1:].lower()
>     print("Nombre:", nombre, "· extensión:", extension)
>     if extension in ("jpg", "png", "webp"):
>         print("Es una imagen")
> ```
> Comprobación: `  Foto.PNG ` da `Foto` y `png` (imagen); `informe.final.pdf` da `informe.final` y `pdf`; `README`, "Sin extensión". `rindex` busca desde el final; con `index` saldría `informe` y `final.pdf`.

**2. Inventario con menú (medio).** *Mezcla: [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/Diccionarios|diccionarios]], [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/Metodo-Get|get()]], [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/Recorrer-Diccionarios|items()]], bucle `while` y `try/except` de la UT02.* Un diccionario `stock` (producto → unidades) empieza con `{"teclado": 4, "raton": 0}`. Menú en bucle: `1` añadir unidades (pide producto y cantidad; si el producto no existe, lo crea), `2` consultar un producto (si no existe, "No está en el catálogo"), `3` listar los productos sin stock, `4` salir. Las cantidades que no sean enteros positivos se rechazan con un aviso.

> [!success]- Solución
> ```python
> stock = {"teclado": 4, "raton": 0}
> while True:
>     opcion = input("1 añadir · 2 consultar · 3 sin stock · 4 salir: ").strip()
>     if opcion == "1":
>         producto = input("Producto: ").strip().lower()
>         try:
>             cantidad = int(input("Unidades: "))
>         except ValueError:
>             print("No es un número entero")
>             continue
>         if cantidad <= 0:
>             print("Tiene que ser positivo")
>             continue
>         stock[producto] = stock.get(producto, 0) + cantidad
>     elif opcion == "2":
>         producto = input("Producto: ").strip().lower()
>         print(stock.get(producto, "No está en el catálogo"))
>     elif opcion == "3":
>         for producto, unidades in stock.items():
>             if unidades == 0:
>                 print("-", producto)
>     elif opcion == "4":
>         break
>     else:
>         print("Opción no válida")
> ```
> Comprobación: añadir 3 a `monitor` lo crea con 3; añadir 2 a `raton` lo deja en 2 y deja de salir en "sin stock"; `abc` y `-1` como cantidad se rechazan.

**3. Informe de incidencias (medio-alto, el que mezcla toda la unidad).** *Mezcla: [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/Lista-De-Diccionarios|lista de diccionarios]], [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/Metodos-De-Cadenas|split()]], [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/Tuplas|tuplas]], [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/Recorrer-Colecciones|recorrer y filtrar]], [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/Recorrer-Diccionarios|items()]].* Las incidencias llegan como líneas de texto `"id;equipo;prioridad;minutos"`:

```python
lineas = ["1;PC-01;alta;30", "2;PC-07;baja;10", "3;PC-01;media;45", "4;IMP-2;alta;15"]
PRIORIDADES = ("baja", "media", "alta")
```

Convierte cada línea en un diccionario (con `minutos` como entero) y guárdalas en una lista. Después muestra: las incidencias de prioridad alta, el total de minutos, cuántas incidencias tiene cada equipo (en un diccionario equipo → número) y el equipo con más. Si una línea trae una prioridad que no está en `PRIORIDADES`, se ignora con un aviso.

> [!success]- Solución
> ```python
> lineas = ["1;PC-01;alta;30", "2;PC-07;baja;10", "3;PC-01;media;45", "4;IMP-2;alta;15"]
> PRIORIDADES = ("baja", "media", "alta")
>
> incidencias = []
> for linea in lineas:
>     ident, equipo, prioridad, minutos = linea.split(";")
>     if prioridad not in PRIORIDADES:
>         print("Prioridad desconocida en la incidencia", ident)
>         continue
>     incidencias.append({"id": int(ident), "equipo": equipo,
>                         "prioridad": prioridad, "minutos": int(minutos)})
>
> total = 0
> por_equipo = {}
> for inc in incidencias:
>     if inc["prioridad"] == "alta":
>         print("Alta:", inc["id"], inc["equipo"])
>     total = total + inc["minutos"]
>     por_equipo[inc["equipo"]] = por_equipo.get(inc["equipo"], 0) + 1
>
> print("Minutos totales:", total)
> print("Por equipo:", por_equipo)
> peor, maximo = "", 0
> for equipo, numero in por_equipo.items():
>     if numero > maximo:
>         peor, maximo = equipo, numero
> print("Más incidencias:", peor, "(", maximo, ")")
> ```
> Salida: `Alta: 1 PC-01`, `Alta: 4 IMP-2`, `Minutos totales: 100`, `Por equipo: {'PC-01': 2, 'PC-07': 1, 'IMP-2': 1}` y `Más incidencias: PC-01 ( 2 )`. Comprobado con `python3`.

### Variantes para la cola de ejercicios

El ejercicio 3 es el que mezcla toda la unidad. Cuando la unidad se cierre (vía desde cero, fase 4), entra en la cola del plan de estudio y cada repetición rehace sin mirar la variante siguiente (Método de código, fase 5).

1. **+1 día:** el ejercicio 3 tal cual.
2. **+3 días:** las líneas se piden por teclado hasta escribir `fin`; las mal formadas (sin cuatro campos o con minutos no numéricos) se ignoran con un aviso.
3. **+7 días:** además, la media de minutos por prioridad (diccionario prioridad → lista de minutos) y la lista de incidencias ordenada por minutos de mayor a menor.
4. **+21 días:** todo en funciones (`leer_incidencias()`, `resumen_por_equipo(incidencias)`...), lo que obliga a repasar la UD4.
5. **Cada 21 días después:** la variante 4 con otros datos (pedidos de una tienda, reservas de aulas) desde un archivo vacío.

## Dudas / por aclarar

- Ninguna abierta.

## Material de clase

- Teoría (copia en Markdown): UD3 · RA4 · Tipos de datos avanzados.
- Ejemplos: 24 ejemplos guiados paso a paso (dos por apartado, con temática de sistemas: puertos, latencias, servidores).
- Enunciados: actividad 3.1 y prueba individual (un examen real: no se usa ni se resuelve para estudiar, según el Método de exámenes).
- Talleres interactivos del aula (SCORM de autoevaluación; se abren con la sesión de EducaMadrid): [UD3_Taller1_Cadenas_Listas](https://aulavirtual33.educa.madrid.org/ies.juandelacierva.madrid/mod/scorm/view.php?id=160120) y [UD3_Taller2_Tuplas_Diccionarios](https://aulavirtual33.educa.madrid.org/ies.juandelacierva.madrid/mod/scorm/view.php?id=160121).

## Contenido de la unidad
```dataview
TABLE WITHOUT ID file.link AS "Nota", resumen
WHERE file.folder = this.file.folder AND file.path != this.file.path
SORT file.name ASC
```

## Relacionado
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/_MOC|UT02 — Control de flujo y depuración]]: el `if`, el `for` y los acumuladores que se usan aquí
- UT04 — Funciones y programación modular
- Desarrollo en Python

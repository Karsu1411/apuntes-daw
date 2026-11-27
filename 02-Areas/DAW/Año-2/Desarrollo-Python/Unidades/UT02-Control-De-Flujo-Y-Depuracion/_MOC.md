---
tipo: moc
ambito: daw/año-2/desarrollo-python/unidades/ut02-control-de-flujo-y-depuracion
estado: activo
fecha: 2026-10-27
resumen: "RA2 (20 %): índice de la UT02, control de flujo y depuración en Python, con una nota por concepto, ejercicios que los mezclan y errores de examen"
autoria: ia
revisado_ia:
tags: [flujo/revisar]
cssclasses: [karsu, karsu-tipo-moc]
---

> [!info]- Guía: MOC
> Índice de un proyecto, área o subárea. Siempre **_MOC.md** en la raíz de su carpeta.
> Lista a mano los enlaces principales: son los que cuentan para el grafo.
> Las consultas de abajo se rellenan solas.
> **resumen:** qué es este ámbito, en una línea.
> Un MOC principal (raíz de un proyecto o área) sale sin línea Parte de.

# UT02 — Control de flujo y depuración

**Parte de:** [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/_MOC|Unidades]]

## Descripción

UD2 corresponde al **RA2** y pesa un **20 %** del módulo. Se imparte del 1 al 29 de octubre (sesiones 1, 8, 15, 22 y 29). La actividad evaluable (10 % del RA) es el **29-10**: programa sencillo con decisiones y repetición, y corrección de errores con Thonny. La prueba individual práctica (90 %) es el **05-11**. Las fechas, como casillas, están en el MOC del módulo. Las actividades de los talleres y de la teoría no son evaluables: son práctica.

Las **estructuras de control** cambian el orden normal (de arriba abajo) en que se ejecutan las instrucciones: deciden, repiten o saltan. Así el programa reacciona a los datos en lugar de hacer siempre lo mismo. Cada concepto tiene su nota, pensada como documentación para consultar al programar: qué es, sintaxis, ejemplo mínimo, errores, cuándo usarlo y tarjetas (`flashcards/python`).

## Estado actual

Primera unidad con el formato por concepto (Método §6, oficial desde el 2026-10-29): una nota `apunte` + `formato/concepto` por concepto. Las tarjetas de la unidad están repartidas entre los conceptos. Lo próximo: la actividad evaluable del 29-10 y la prueba del 05-11.

## Enlaces clave

**Prueba del 05-11**
- Preparación de la prueba UD2-RA2: temario por concepto, chuleta y trampas
- Práctica de la prueba UD2-RA2: ejercicios y test con soluciones

**Condiciones**
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Valores-Booleanos-Y-Comparacion|Valores booleanos y comparación]]
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Operadores-Logicos|Operadores lógicos]]
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Indentacion-Y-Bloques|Indentación y bloques]]

**Decisiones**
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Sentencia-If-Else|if y else]]
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Elif|elif]]
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Decisiones-Anidadas|Decisiones anidadas]]

**Bucles**
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Bucle-While|Bucle while]]
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Bucle-For|Bucle for]]
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Funcion-Range|range()]]
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Acumuladores-Y-Contadores|Acumuladores y contadores]]

**Saltos**
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Sentencia-Break|break]]
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Sentencia-Continue|continue]]

**Errores y depuración**
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Try-Except|try / except]]
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Validar-Entrada|Validar entrada]]
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Tipos-De-Error|Tipos de error]]
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Depuracion-En-Thonny|Depuración en Thonny]]

## En mi entorno
- En clase y en el portátil: **Thonny** (instalado con pipx, `~/.local/bin/thonny`), que trae su propio intérprete. Para probar fuera de Thonny, Python 3.14 del sistema: `python3 archivo.py`.
- Carpeta de trabajo según la convención `~/dev/daw/<asignatura>/<práctica>`: `~/dev/daw/python/ejercicios/ut02/`.
- Depuración: botón del insecto en Thonny (paso a paso con F7 para entrar y F6 para avanzar línea a línea).

## Ejercicios

Cada ejercicio mezcla varios conceptos. En `~/dev/daw/python/ejercicios/ut02/`, en Thonny. Prueba siempre los valores límite (el número justo en la frontera de cada condición). Al menos 10 minutos de intento antes de abrir la solución. Son distintos de la práctica guiada A–E de la teoría, que también conviene hacer.

**1. Precio de la entrada de cine (fácil).** *Mezcla: [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Validar-Entrada|Validar entrada]], [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Try-Except|try / except]], [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Elif|elif]].* Pide la edad hasta que sea un entero mayor o igual que 0 (si escriben texto o un negativo, avisa y vuelve a pedir). Después calcula el precio: menores de 12, 4 €; 65 o más, 4,50 €; el resto, 7 €. Muestra el precio con dos decimales. Prueba con `abc`, `-3`, `11`, `12`, `64` y `65`.

> [!success]- Solución
> ```python
> edad = -1                                    # Valor imposible para entrar en el bucle.
> while edad < 0:                              # Repetimos hasta tener una edad válida.
>     try:
>         edad = int(input("Edad: "))          # Puede lanzar ValueError.
>         if edad < 0:
>             print("La edad no puede ser negativa")
>     except ValueError:
>         print("Escribe un número entero")
>
> if edad < 12:
>     precio = 4.0
> elif edad >= 65:
>     precio = 4.5
> else:
>     precio = 7.0
> print(f"Entrada: {precio:.2f} €")
> ```
> `precio` recibe valor en los tres caminos, por eso se puede mostrar después. Con 12 sale 7 € y con 65, 4,50 €: comprueba que tus condiciones dan lo mismo en las fronteras.

**2. Adivina el número (medio).** *Mezcla: [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Bucle-For|Bucle for]], [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Funcion-Range|range()]], [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Try-Except|try / except]], [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Sentencia-Continue|continue]], [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Sentencia-Break|break]], [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Elif|elif]].* El número secreto es 37 (fijo, para poder probarlo). El usuario tiene 5 intentos; en cada uno se le dice si el secreto es mayor o menor. Si escribe algo que no es un número, pierde ese intento. Al acertar, el programa deja de preguntar y dice en cuántos intentos lo consiguió; si se acaban, muestra el número.

> [!success]- Solución
> ```python
> SECRETO = 37                                 # Fijo para poder probarlo.
> MAX_INTENTOS = 5
> acertado = False
>
> for intento in range(1, MAX_INTENTOS + 1):
>     try:
>         numero = int(input(f"Intento {intento}/{MAX_INTENTOS}: "))
>     except ValueError:
>         print("Eso no es un número; pierdes el intento")
>         continue                             # Pasamos al siguiente intento.
>     if numero == SECRETO:
>         acertado = True
>         break                                # No hace falta seguir preguntando.
>     elif numero < SECRETO:
>         print("Es mayor")
>     else:
>         print("Es menor")
>
> if acertado:
>     print(f"¡Acertaste en {intento} intentos!")
> else:
>     print(f"Sin intentos. Era el {SECRETO}")
> ```
> `for` porque el máximo de vueltas se conoce; `break` para salir antes; `continue` para saltar el resto de la vuelta si la entrada no vale. La variable `acertado` (una *bandera*) distingue al terminar si se salió por acierto o por agotar los intentos. Prueba `10, 50, x, 37` y cinco fallos seguidos.

**3. Estadística de notas (medio-alto).** *Mezcla: [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Bucle-While|Bucle while]], [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Sentencia-Break|break]], [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Sentencia-Continue|continue]], [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Try-Except|try / except]], [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Operadores-Logicos|Operadores lógicos]], [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Acumuladores-Y-Contadores|Acumuladores y contadores]].* Pide notas una a una hasta que se escriba `fin`. Ignora, con un aviso, lo que no sea un número y las notas fuera de 0–10. Al terminar, muestra cuántas notas válidas hubo, la media con dos decimales, cuántos aprobados (5 o más) y la nota máxima. Si no se introdujo ninguna, dilo en lugar de dividir entre cero. Sin listas: solo contadores y acumuladores.

> [!success]- Solución
> ```python
> cantidad = 0                                 # Cuántas notas válidas.
> suma = 0                                     # Acumulador para la media.
> aprobados = 0
> maxima = -1                                  # Menor que cualquier nota válida.
>
> while True:
>     texto = input("Nota (o 'fin'): ")
>     if texto == "fin":
>         break
>     try:
>         nota = float(texto)
>     except ValueError:
>         print("No es un número, se ignora")
>         continue
>     if nota < 0 or nota > 10:
>         print("Fuera de rango, se ignora")
>         continue
>     cantidad += 1
>     suma += nota
>     if nota >= 5:
>         aprobados += 1
>     if nota > maxima:
>         maxima = nota
>
> if cantidad == 0:
>     print("No se ha introducido ninguna nota")
> else:
>     print(f"Notas: {cantidad} · Media: {suma / cantidad:.2f} · Aprobados: {aprobados} · Máxima: {maxima}")
> ```
> Con `7, hola, 11, 4.5, 9, fin` sale: 3 notas, media 6.83, 2 aprobados, máxima 9.0. `while True` con `break` es la forma de "repetir hasta que aparezca un valor de salida". Depura en Thonny cómo cambian `suma` y `maxima` en cada vuelta.

## Errores encontrados
- Sin ejercicios hechos todavía en esta unidad. Cada error de los ejercicios de abajo, de los talleres o de la actividad del 29-10 se apunta aquí y se convierte en tarjeta.
- Errores típicos que señala el material: `=` en lugar de `==`; olvidar `:`; bloque sin indentar; comparar con `>=` el texto que devuelve `input()` sin convertirlo; bucle `while` sin cambio en la variable de la condición.

## Dudas / por aclarar
- El aula titula la sección "Fundamentos del lenguaje de programación Python" y el plan de evaluación llama a la UD2 "Control de flujo y depuración". Es la misma unidad; la nota usa el título del plan, que describe mejor el contenido.
- ¿La actividad evaluable del 29-10 se hace y se entrega en clase? → Preguntas para el profesor

## Material de clase

- Adjuntos: teoría de la UD2, Taller 1 (if, elif y else) y Taller 2 (bucles, saltos y excepciones).
- Fuente: aula virtual de Python (Giacomo Lepore), UD2-RA2 Fundamentos del lenguaje de programación Python, y plan de evaluación del módulo.

### Apuntes originales de clase

Texto de la sección del aula virtual (2026-10-27) y fila de la UD2 en el plan de evaluación, tal cual. No hay volcado propio de clase.

```text
UD2-RA2 Fundamentos del lenguaje de programación Python
UD2-RA2 Teoría
Taller de práctica
Taller práctico UD2 · Decisiones con if, elif y else
En este taller vamos a practicar cómo hacer que un programa tome decisiones utilizando if, elif y else.
Trabajaremos con ejemplos sencillos y progresivos que podrás copiar, ejecutar y modificar en Thonny para observar cómo cambia el resultado según los datos introducidos.
El objetivo es comprender bien las estructuras de selección antes de avanzar hacia ejercicios más complejos. Durante el taller utilizaremos únicamente conceptos ya vistos en la UD1: variables, input(), conversiones, operadores, cálculos y print().
Taller de Práctica 2
Taller práctico UD2 · Repetición, saltos y control de errores
En este taller continuaremos trabajando las estructuras de control de Python. Practicaremos el uso de while, for y range() para repetir instrucciones, además de break y continue para modificar el comportamiento de los bucles.
También veremos cómo controlar errores previsibles mediante try / except y cómo utilizar Thonny para probar y depurar programas paso a paso.

Plan de evaluación — UD2 · RA2 Control de flujo y depuración
Sesiones y fechas: 1, 8, 15, 22 y 29 oct. 5 nov. ≈ 12-13 h + evaluación
Qué se impartirá: Condiciones if/elif/else. Bucles for, range y while. break/continue. Operadores lógicos. Excepciones. Pruebas y depuración paso a paso. Se inicia el 1 oct. si el ritmo de la Actividad 0 lo permite.
Actividad evaluable 10%: 29 oct. Programa sencillo con decisiones y repetición; corrección de errores mediante Thonny.
Prueba individual 90%: 5 nov. Prueba individual práctica con estructuras de control y depuración.
Peso RA: 20 %
```

## Contenido del ámbito
```dataview
TABLE WITHOUT ID file.link AS "Nota", estado, fecha
WHERE startswith(file.folder, this.file.folder) AND file.path != this.file.path AND !contains(file.tags, "#formato/fuente")
SORT file.name ASC
```

## Tareas abiertas
```dataview
TASK
WHERE startswith(file.folder, this.file.folder) AND !completed
```

## Relacionado
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT01-Introduccion-Y-Fundamentos/_MOC|UT01 — Introducción y fundamentos]]: variables, `input()`, conversiones y operadores que esta unidad da por sabidos
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/_MOC|UT03 — Tipos de datos avanzados]]: recorrer cadenas, listas y diccionarios con estos bucles
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/_MOC|UT02 de DWEC]]: las mismas estructuras en JavaScript

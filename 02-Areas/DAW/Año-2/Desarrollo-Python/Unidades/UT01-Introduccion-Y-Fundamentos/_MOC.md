---
tipo: moc
ambito: daw/año-2/desarrollo-python/unidades/ut01-introduccion-y-fundamentos
estado: activo
fecha: 2026-10-27
resumen: "RA1 (5 %): índice de la UT01, estructura de un programa Python en Thonny, variables, tipos, constantes, operadores, entrada, conversiones, salida, comentarios y diagramas de flujo, con una nota por concepto, ejercicios y errores de la prueba"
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

# UT01 — Introducción y fundamentos

**Parte de:** [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/_MOC|Unidades]]

## Descripción

La UD1 corresponde al **RA1** y pesa un **5 %** del módulo. Se evaluó el 08-10 con una micropráctica (10 %) y una prueba individual (90 %). El módulo (código CMO-316, optativo, 3 h los jueves hasta el 11-02) se evalúa por RA: cada uno tiene que aprobarse con un 5 por separado, y faltar más del 20 % de las horas quita la evaluación continua.

Cada concepto tiene su nota, pensada como documentación para consultar al programar: qué es, sintaxis, ejemplo mínimo ejecutable (comprobado con `python3`), errores, cuándo usarlo y 1–2 tarjetas (`flashcards/python`).

## Estado actual

Convertida al formato por concepto el 2026-11-21 (antes, una sola nota `formato/clase` del 2026-10-27): 10 notas de concepto. Es la primera unidad del tramo 1 del plan de estudio (desde el 1-12): empieza con el diagnóstico, y si el ejercicio 3 sale sin mirar en menos de 10 minutos, pasa directamente a la cola.

## Enlaces clave

**El programa**
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT01-Introduccion-Y-Fundamentos/Estructura-De-Un-Programa|Estructura de un programa]]
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT01-Introduccion-Y-Fundamentos/Diagramas-De-Flujo|Diagramas de flujo]]
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT01-Introduccion-Y-Fundamentos/Comentarios|Comentarios]]

**Datos**
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT01-Introduccion-Y-Fundamentos/Variables-Y-Literales|Variables y literales]]
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT01-Introduccion-Y-Fundamentos/Tipos-De-Datos|Tipos de datos básicos]]
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT01-Introduccion-Y-Fundamentos/Constantes|Constantes]]
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT01-Introduccion-Y-Fundamentos/Operadores-Aritmeticos|Operadores aritméticos]]

**Entrada y salida**
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT01-Introduccion-Y-Fundamentos/Entrada-Con-Input|Entrada con input()]]
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT01-Introduccion-Y-Fundamentos/Conversion-De-Tipos|Conversión de tipos]]
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT01-Introduccion-Y-Fundamentos/Salida-Con-Print|Salida con print() y f-strings]]

## En mi entorno

- **Thonny** instalado con pipx (`~/.local/bin/thonny`), con su propio intérprete. La presentación menciona VS Code como editor de aula, pero en la práctica se usa Thonny.
- Python 3.14 del sistema para probar fuera de Thonny: `python3 archivo.py`.
- Carpeta de trabajo según la convención `~/dev/daw/<asignatura>/<práctica>`: `~/dev/daw/python/ejercicios/ut01/`.

| Parte | Para qué |
|---|---|
| Editor (arriba) | Escribir y guardar programas `.py` |
| Shell (abajo) | Ver resultados y probar órdenes sueltas (`>>> 5 + 3`) |
| ▶ Ejecutar (F5) | Ejecutar el archivo |
| Parar (rojo) | Cortar un programa que no termina |
| Depurar | Ejecutar paso a paso viendo las variables |

No llamar a los archivos `python.py`, `random.py` ni como otra librería: Python importaría tu archivo en lugar de la librería.

## Ejercicios

En `~/dev/daw/python/ejercicios/ut01/`, en Thonny, con las secciones `# Entrada`, `# Proceso` y `# Salida` comentadas. Cada ejercicio mezcla varios conceptos. Al menos 10 minutos de intento antes de abrir la solución.

**1. Conversor de temperatura (fácil).** *Mezcla: [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT01-Introduccion-Y-Fundamentos/Entrada-Con-Input|input()]], [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT01-Introduccion-Y-Fundamentos/Conversion-De-Tipos|float()]], [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT01-Introduccion-Y-Fundamentos/Operadores-Aritmeticos|operadores]], [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT01-Introduccion-Y-Fundamentos/Salida-Con-Print|f-strings]].* Pide una temperatura en grados Celsius (puede tener decimales) y muestra su equivalente en Fahrenheit (°F = °C × 9/5 + 32) con un decimal y en Kelvin (K = °C + 273,15) con dos, todo en una línea. Prueba con 36.6 y con -40.

> [!success]- Solución
> ```python
> # Entrada
> temperatura_c = float(input("Temperatura en °C: "))
> # Proceso: °F = °C × 9/5 + 32 ; K = °C + 273.15
> temperatura_f = temperatura_c * 9 / 5 + 32
> temperatura_k = temperatura_c + 273.15
> # Salida
> print(f"{temperatura_c:.1f} °C = {temperatura_f:.1f} °F = {temperatura_k:.2f} K")
> ```
> 36.6 °C = 97.9 °F = 309.75 K; -40 °C = -40.0 °F = 233.15 K. `float()` y no `int()`, porque la temperatura admite decimales.

**2. Segundos a horas, minutos y segundos (medio).** *Mezcla: [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT01-Introduccion-Y-Fundamentos/Constantes|constantes]], [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT01-Introduccion-Y-Fundamentos/Operadores-Aritmeticos|// y %]], [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT01-Introduccion-Y-Fundamentos/Conversion-De-Tipos|int()]].* Pide un número entero de segundos y muéstralo como "3725 s = 1 h 2 min 5 s". Usa dos constantes, `SEGUNDOS_POR_HORA` y `SEGUNDOS_POR_MINUTO`, y solo `//` y `%`. Prueba con 3725 y con 86399.

> [!success]- Solución
> ```python
> SEGUNDOS_POR_HORA = 3600
> SEGUNDOS_POR_MINUTO = 60
>
> total = int(input("Segundos: "))
>
> horas = total // SEGUNDOS_POR_HORA           # Horas completas.
> resto = total % SEGUNDOS_POR_HORA            # Lo que sobra tras quitar las horas.
> minutos = resto // SEGUNDOS_POR_MINUTO
> segundos = resto % SEGUNDOS_POR_MINUTO
>
> print(f"{total} s = {horas} h {minutos} min {segundos} s")
> ```
> 86399 s = 23 h 59 min 59 s. La pareja `//` y `%` saca la parte entera y lo que sobra: es el mismo patrón para cambio de monedas o para pasar días a semanas.

**3. Ticket con descuento e IVA (medio-alto, el que mezcla toda la unidad).** *Mezcla: [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT01-Introduccion-Y-Fundamentos/Estructura-De-Un-Programa|entrada, proceso y salida]], [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT01-Introduccion-Y-Fundamentos/Constantes|constantes]], [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT01-Introduccion-Y-Fundamentos/Conversion-De-Tipos|conversiones]], [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT01-Introduccion-Y-Fundamentos/Salida-Con-Print|formato]], [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT01-Introduccion-Y-Fundamentos/Comentarios|comentarios]].* Pide nombre del producto, precio por unidad y cantidad. Con las constantes `IVA = 0.21` y `DESCUENTO = 0.15`, calcula subtotal, importe del descuento, base imponible (subtotal menos descuento), importe del IVA sobre la base y total. Muestra cada línea con su etiqueta, importes con dos decimales y los porcentajes leídos de las constantes (que al cambiar `DESCUENTO = 0.10` cambie también el texto "15 %"). Prueba con Ratón, 12.50 y 4.

> [!success]- Solución
> ```python
> # Constantes: se cambian en una sola línea
> IVA = 0.21
> DESCUENTO = 0.15
>
> # Entrada
> producto = input("Producto: ")
> precio = float(input("Precio por unidad: "))
> cantidad = int(input("Cantidad: "))
>
> # Proceso
> subtotal = precio * cantidad
> importe_descuento = subtotal * DESCUENTO
> base_imponible = subtotal - importe_descuento
> importe_iva = base_imponible * IVA
> total = base_imponible + importe_iva
>
> # Salida
> print()
> print(f"Producto: {producto} x {cantidad}")
> print(f"Subtotal: {subtotal:.2f} €")
> print(f"Descuento ({DESCUENTO * 100:.0f} %): -{importe_descuento:.2f} €")
> print(f"Base imponible: {base_imponible:.2f} €")
> print(f"IVA ({IVA * 100:.0f} %): {importe_iva:.2f} €")
> print(f"Total: {total:.2f} €")
> ```
> Con Ratón, 12.50 y 4: subtotal 50.00, descuento 7.50, base 42.50, IVA 8.92 y total 51.42. El IVA exacto es 8.925: `:.2f` solo cambia cómo se muestra, el valor guardado sigue teniendo todos sus decimales.

### Variantes para la cola de ejercicios

El ejercicio 3 es el que mezcla toda la unidad. Cuando la unidad se cierre (vía desde cero, fase 4), entra en la cola del plan de estudio y cada repetición rehace sin mirar la variante siguiente (Método de código, fase 5).

1. **+1 día:** el ejercicio 3 tal cual.
2. **+3 días:** dibuja antes su diagrama de flujo y añade una constante `GASTOS_ENVIO = 4.95` que se suma después del IVA.
3. **+7 días:** el descuento depende de la cantidad (UT02): 5 % desde 5 unidades y 15 % desde 10; la cantidad tiene que ser un entero positivo o se vuelve a pedir.
4. **+21 días:** varios productos en una lista de diccionarios (UT03) y un ticket con una línea por producto y los totales al final.
5. **Cada 21 días después:** la variante 4 con funciones (`calcular_linea()`, `imprimir_ticket()`), lo que obliga a repasar la UD4.

## Dudas / por aclarar

- El plan dice que la Actividad 0 del 01-10 "no es evaluable" y sitúa el 10 % en la micropráctica del 08-10, pero la tarea del aula dice "Valor de la tarea 10% de la UD1-RA1" y tu Actividad 0 está calificada con un 7,50. ¿Cuál cuenta para el RA1? → Preguntas para el profesor
- La presentación numera las unidades UT1–UT6 y el plan y el aula, UD1–UD6; algunos títulos cambian (UD4: "Funciones y recursividad" en la presentación, "Funciones y programación modular" en el plan). Las notas siguen el plan. No hace falta preguntarlo.

## Material de clase

- presentación del módulo, manual de Thonny, manual de diagramas de flujo, Python Helper, Actividad 0 y tu entrega, cierre de la UD1, guía de errores de la prueba

### Apuntes originales de clase

Texto de la sección del aula virtual y del plan de evaluación (2026-10-27), tal cual y en extracto. No hay volcado propio de clase.

```text
0 · PRESENTACIÓN Y ORGANIZACIÓN DEL MÓDULO + UD1
Plan de evaluación propuesto
PROGRAMACIÓN EN PYTHON · DAW2V
Plan de impartición y evaluación por Resultados de Aprendizaje
Grupo DAW2V · Jueves, bloque de 3 horas · 24 de septiembre de 2026 a 11 de febrero de 2027 · FFE desde el 18 de febrero
Situación de partida de RA1
La sesión del 24 de septiembre se dedicó a la presentación del módulo y al primer contacto con Python y Thonny. El 1 de octubre el alumnado realiza y entrega la Actividad 0, de carácter no evaluable. Esta actividad permite practicar gran parte de los fundamentos de UD1; en el tramo final de la sesión se cierran los contenidos esenciales que falten y se inicia UD2 con una primera introducción a las decisiones. El 8 de octubre se realiza la actividad evaluable breve del 10 % y la prueba individual de RA1 del 90 %.
UD1 · RA1 Introducción y fundamentos | 1 oct. 8 oct.: evaluación ≈ 3 h + evaluación | Uso básico de Thonny. Estructura de un programa. Variables, tipos, literales, constantes, operadores, conversiones, comentarios, entrada y salida. El 1 oct. se completan los contenidos no cubiertos suficientemente por la Actividad 0. | 8 oct. Micropráctica: entrada → proceso → salida y ejecución correcta en Thonny. | 8 oct. Prueba individual breve: conceptos básicos, lectura de código y pequeño ejercicio. | 5 %
Criterio común de evaluación: 10 % actividad/práctica integradora + 90 % prueba individual en cada UD/RA. Todos los RA deben superarse individualmente con una calificación mínima de 5. El 11 de febrero se reserva para recuperación de RA pendientes antes de la FFE.

Tarea
Apertura: jueves, 1 de octubre de 2026, 00:00
Cierre: jueves, 1 de octubre de 2026, 23:59
Suban aquí la solución de la "tarea". Valor de la tarea 10% de la UD1-RA1

Prueba individual UD1 · RA1 – Introducción a Python
Apertura: jueves, 8 de octubre de 2026, 16:30
Cierre: jueves, 8 de octubre de 2026, 17:45
PRUEBA INDIVIDUAL UD1 · RA1 · 8 de octubre · 60 minutos · Thonny permitido · Entrega: documento Word · Sin apuntes, Internet ni IA · 90 % del RA1
```

## Contenido de la unidad
```dataview
TABLE WITHOUT ID file.link AS "Nota", resumen
WHERE file.folder = this.file.folder AND file.path != this.file.path
SORT file.name ASC
```

## Relacionado
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/_MOC|UT02 — Control de flujo y depuración]]: los programas empiezan a decidir y repetir
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/_MOC|UT02 de DWEC]]: variables, tipos y operadores en JavaScript

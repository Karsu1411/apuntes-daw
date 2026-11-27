---
tipo: apunte
ambito: daw/año-2/desarrollo-python/unidades/ut02-control-de-flujo-y-depuracion
estado: activo
fecha: 2026-10-29
resumen: "Patrón pedir hasta que sea válido: while para repetir, try/except para que sea número e if para que esté en rango"
fuente: "Aula virtual de Python (Giacomo Lepore), UD2: teoría \"UD2 · Fundamentos del lenguaje de programación Python\" (§12, práctica guiada E) y Taller 2 (repetir, saltar y controlar errores)"
aliases: ["Validar entrada (Python)"]
autoria: ia
revisado_ia: 
tags: [formato/concepto, tema/python, tema/programacion, flashcards/python]
cssclasses: [karsu, karsu-tipo-apunte, karsu-formato-concepto, karsu-naturaleza-codigo]
---

> [!info]- Guía: Apunte
> Conocimiento que viene de una **fuente externa**: clase, libro, vídeo, curso...
> **formato/:** se elige al crear. `clase` añade *Apuntes originales de clase* y el aviso *Ampliado*.
> En DAW se añaden las secciones de la naturaleza del módulo (código, infra, visual...).
> **fuente:** autor, título o enlace.
> **resumen:** la idea principal en una línea.
> Secciones opcionales: comando **Insertar bloque**.

# Validar entrada

**Parte de:** [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/_MOC|UT02 — Control de flujo y depuración]]

## Concepto

Patrón para pedir un dato **hasta que sea válido**: `while` repite la pregunta, `try / except` comprueba que se pueda convertir y un `if` comprueba que esté en rango. Es el patrón que más se repite en la unidad: nunca fiarse de lo que escribe el usuario.

## Sintaxis

Con valor imposible inicial:

```python
valor = valor_imposible
while valor no es válido:
    try:
        valor = conversión(input(...))
        if fuera de rango:
            aviso
    except ValueError:
        aviso
```

Con `while True`, cuando no hay un valor imposible:

```python
while True:
    try:
        valor = conversión(input(...))
    except ValueError:
        aviso
        continue
    if en rango:
        break
    aviso
```

## Ejemplo mínimo

```python
edad = -1                              # 1
while edad < 0:                        # 2
    try:                               # 3
        edad = int(input("Edad: "))    # 4
        if edad < 0:                   # 5
            print("No puede ser negativa")
    except ValueError:                 # 6
        print("Escribe un número entero")
print("Edad válida:", edad)
```

Explicado línea a línea:

1. Doy a `edad` un valor imposible para que el bucle se ejecute al menos una vez.
2. Mientras la edad no sea válida, repito.
3. Aviso a Python de que la línea siguiente puede fallar.
4. `input()` devuelve texto; `int()` lo convierte y, si es "hola", lanza `ValueError` y `edad` no cambia.
5. Un entero negativo no da error de conversión, pero tampoco vale: lo compruebo aparte.
6. Si la conversión falló, aviso y el `while` vuelve a preguntar.

## Errores encontrados

- No inicializar la variable antes del `while` → `NameError`.
- Valor inicial que ya es válido (`edad = 0`): el bucle no entra y no se pregunta nunca.
- Poner el `input()` fuera del bucle: si el primer valor no vale, bucle infinito.
- Olvidar la comprobación de rango: `-3` se convierte sin error y pasa.

## Cuándo usarlo frente a alternativas

- **Valor imposible + condición:** cuando existe un valor que nunca es válido (-1 para una edad).
- **`while True` + [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Sentencia-Break|break]]:** cuando cualquier valor podría ser válido, o la comprobación es larga.
- La misma idea en DWES (validar lo que llega de un formulario) y en DWEC: en el servidor, siempre, aunque el cliente ya valide.

## Preguntas de repaso
¿Por qué se pone `edad = -1` antes del `while edad < 0`?;;Es un valor imposible que obliga a entrar en el bucle al menos una vez.
¿Qué tres estructuras combina el patrón de validar una entrada?;;`while` para repetir, `try / except` para que sea un número e `if` para que esté en rango.
Pide un entero mayor que 0 con `while True`
?
```python
while True:
    try:
        n = int(input("Número: "))
    except ValueError:
        print("Escribe un número entero")
        continue
    if n > 0:
        break
    print("Tiene que ser mayor que 0")
```

## Relacionado
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Bucle-While|Bucle while]], [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Try-Except|try / except]] y [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Sentencia-If-Else|if y else]]: las piezas del patrón
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Sentencia-Break|break]] y [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Sentencia-Continue|continue]]: la variante con `while True`

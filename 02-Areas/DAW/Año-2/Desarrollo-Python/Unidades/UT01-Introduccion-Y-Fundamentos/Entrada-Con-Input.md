---
tipo: apunte
ambito: daw/año-2/desarrollo-python/unidades/ut01-introduccion-y-fundamentos
estado: activo
fecha: 2026-11-21
resumen: "input(\"mensaje\") muestra el mensaje, espera a que el usuario escriba y devuelve SIEMPRE texto, aunque escriba un número; para mostrar resultados se usa print()"
fuente: "Aula virtual de Python (Giacomo Lepore), UD1 · RA1: cierre de la UD1, Actividad 0 y guía «Aprender de los errores del examen UD1»"
aliases: ["input() (Python)"]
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

# Entrada con input()

**Parte de:** [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT01-Introduccion-Y-Fundamentos/_MOC|UT01 — Introducción y fundamentos]]

## Concepto

`input("mensaje")` muestra el mensaje, **se queda esperando** a que el usuario escriba y pulse Intro, y **devuelve siempre una cadena** (`str`), aunque se escriba un número. Para calcular hay que [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT01-Introduccion-Y-Fundamentos/Conversion-De-Tipos|convertirla]] antes.

## Sintaxis

```python
nombre = input("Nombre: ")            # str
edad = int(input("Edad: "))           # convertida a int
precio = float(input("Precio: "))     # convertida a float
```

## Ejemplo mínimo

```python
dato = input("Escribe un número: ")
print(type(dato), dato * 2)
```
Con 21, la salida es `<class 'str'> 2121`: es texto y se repite.

## Errores encontrados

- **Sumar a la edad el texto de `input()` sin `int()`** → `TypeError` (error repetido en la prueba).
- **Usar `input()` para mostrar un resultado** (`input("Tendrás 30 años")`): muestra el mensaje pero se queda esperando respuesta. Para mostrar, [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT01-Introduccion-Y-Fundamentos/Salida-Con-Print|print()]].

## Cuándo usarlo frente a alternativas

- `input()` para pedir; `print()` para mostrar. Si el usuario puede escribir algo no válido, se valida ([[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Validar-Entrada|validar entrada]], UT02).

## Preguntas de repaso
¿Qué devuelve siempre `input()`?;;Una cadena de texto (`str`), aunque se escriba un número.

## Relacionado
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT01-Introduccion-Y-Fundamentos/Conversion-De-Tipos|Conversión de tipos]]
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT01-Introduccion-Y-Fundamentos/Salida-Con-Print|Salida con print()]]

---
tipo: apunte
ambito: daw/año-2/desarrollo-python/unidades/ut03-tipos-de-datos-avanzados
estado: activo
fecha: 2026-11-21
resumen: "Una cadena (str) es una secuencia ordenada e inmutable de caracteres: len() da su longitud y for la recorre carácter a carácter"
fuente: "Aula virtual de Python (Giacomo Lepore), UD3 · RA4: teoría «UD3 · RA4 · Tipos de datos avanzados» (§2) y «Ejemplos guiados · UD3 · RA4» (§2)"
aliases: ["Cadenas (Python)"]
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

# Cadenas

**Parte de:** [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/_MOC|UT03 — Tipos de datos avanzados]]

## Concepto

Una **cadena** (`str`) es una **secuencia** ordenada de caracteres. Como toda secuencia, tiene longitud (`len()`), se recorre con `for` carácter a carácter, se pregunta con `in` si contiene algo y se accede por [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/Indices-Y-Slicing|índices]]. Es **inmutable**: los métodos no la cambian, devuelven otra.

## Sintaxis

```python
nombre = "Python"
len(nombre)            # 6
for letra in nombre:   # P, y, t, h, o, n
    print(letra)
"th" in nombre         # True
```

## Ejemplo mínimo

```python
frase = "Estoy aprendiendo Python"
vocales = 0
for letra in frase.lower():
    if letra in "aeiou":
        vocales = vocales + 1
print(len(frase), "caracteres y", vocales, "vocales")
```
Salida: `24 caracteres y 8 vocales`.

## Errores encontrados

- `nombre[0] = "J"` → `TypeError: 'str' object does not support item assignment`: las cadenas son inmutables; se crea otra (`"J" + nombre[1:]`).
- Contar vocales sin pasar a minúsculas: las mayúsculas no cuentan.

## Cuándo usarlo frente a alternativas

- Cadena para texto; si hay que trocearlo en partes, [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/Metodos-De-Cadenas|split()]] la convierte en lista.

## Preguntas de repaso
¿Qué error da `texto[0] = "J"` y por qué?;;`TypeError`: las cadenas son inmutables; hay que crear una nueva.

## Relacionado
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/Indices-Y-Slicing|Índices y slicing]]
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/Metodos-De-Cadenas|Métodos de cadenas]]
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/Operador-In|Operador in]]
- Fuente: teoría de la UD3, §2; ejemplos guiados, §2

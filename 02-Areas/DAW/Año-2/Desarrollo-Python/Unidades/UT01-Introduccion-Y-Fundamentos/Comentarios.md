---
tipo: apunte
ambito: daw/año-2/desarrollo-python/unidades/ut01-introduccion-y-fundamentos
estado: activo
fecha: 2026-11-21
resumen: "Con # empieza un comentario hasta el final de la línea; explican el porqué y las partes del programa, y si el enunciado los pide puntúan"
fuente: "Aula virtual de Python (Giacomo Lepore), UD1 · RA1: cierre de la UD1 y guía «Aprender de los errores del examen UD1»"
aliases: ["Comentarios (Python)"]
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

# Comentarios

**Parte de:** [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT01-Introduccion-Y-Fundamentos/_MOC|UT01 — Introducción y fundamentos]]

## Concepto

Un **comentario** empieza con `#` y llega hasta el final de la línea: Python lo ignora. Sirven para marcar las partes del programa (`# Entrada`, `# Proceso`, `# Salida`) y explicar **por qué** se hace algo (una fórmula, una decisión). No hace falta comentar lo evidente línea a línea.

## Sintaxis

```python
# Comentario de una línea
total = base * (1 + IVA)   # comentario al final de una línea
```

## Ejemplo mínimo

```python
# Proceso: área del triángulo = base × altura / 2
base = 6
altura = 4
area = base * altura / 2
print(area)
```
Salida: `12.0`.

## Errores encontrados

- **Fórmula correcta pero sin el comentario que pedía el enunciado** (prueba de la UD1): se pierde la puntuación de ese apartado.
- Comentar lo obvio (`x = 5  # asigno 5 a x`): ruido.

## Cuándo usarlo frente a alternativas

- Siempre que el enunciado los pida y para explicar decisiones; para desactivar una línea al depurar, también (Ctrl + 3 en Thonny).

## Preguntas de repaso
¿Cómo se escribe un comentario en Python y qué debe explicar?;;Con `#` hasta el final de la línea; el porqué o la parte del programa, no lo evidente.

## Relacionado
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT01-Introduccion-Y-Fundamentos/Estructura-De-Un-Programa|Estructura de un programa]]

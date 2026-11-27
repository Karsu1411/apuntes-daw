---
tipo: apunte
ambito: daw/año-2/desarrollo-python/unidades/ut01-introduccion-y-fundamentos
estado: activo
fecha: 2026-11-21
resumen: "Una constante es un valor fijo con nombre en MAYÚSCULAS (IVA = 0.21); Python no impide cambiarla, es convención, y solo sirve si el cálculo la usa"
fuente: "Aula virtual de Python (Giacomo Lepore), UD1 · RA1: cierre de la UD1 y guía «Aprender de los errores del examen UD1»"
aliases: ["Constantes (Python)"]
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

# Constantes

**Parte de:** [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT01-Introduccion-Y-Fundamentos/_MOC|UT01 — Introducción y fundamentos]]

## Concepto

Una **constante** es un valor fijo con nombre, escrito en **MAYÚSCULAS** por convención (`IVA = 0.21`). Python no impide cambiarla: el nombre en mayúsculas avisa a quien lee. Su ventaja es que un cambio (el IVA pasa al 10 %) se hace **en una sola línea**, pero solo si el cálculo **usa la constante** y no el número escrito a mano.

## Sintaxis

```python
IVA = 0.21                     # porcentaje
total = base * (1 + IVA)       # se usa la constante, no 1.21
```

## Ejemplo mínimo

```python
SEGUNDOS_POR_HORA = 3600
horas = 2
print(horas * SEGUNDOS_POR_HORA, "segundos")
```
Salida: `7200 segundos`.

## Errores encontrados

- **Declarar `IVA = 0.21` y luego escribir `1.21` en el cálculo:** la constante no se usa y cambiarla no cambia nada (error repetido en la prueba).
- Confundir el porcentaje (`0.21`) con el factor "precio + IVA" (`1.21`).

## Cuándo usarlo frente a alternativas

- Constante para todo número con significado (impuestos, límites, conversiones); variable para lo que cambia durante el programa.

## Preguntas de repaso
¿Qué tiene que pasar para que una constante `IVA` sirva de algo?;;Que el cálculo use `IVA` y no el número escrito a mano, para cambiarlo en una sola línea.

## Relacionado
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT01-Introduccion-Y-Fundamentos/Variables-Y-Literales|Variables y literales]]
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT01-Introduccion-Y-Fundamentos/Operadores-Aritmeticos|Operadores aritméticos]]

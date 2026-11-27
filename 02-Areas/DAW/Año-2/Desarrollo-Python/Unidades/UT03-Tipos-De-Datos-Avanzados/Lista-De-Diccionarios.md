---
tipo: apunte
ambito: daw/año-2/desarrollo-python/unidades/ut03-tipos-de-datos-avanzados
estado: activo
fecha: 2026-11-21
resumen: "Patrón para varios registros con los mismos campos: cada elemento de la lista es un diccionario; se recorre con for y se accede a cada campo con su clave"
fuente: "Aula virtual de Python (Giacomo Lepore), UD3 · RA4: teoría «UD3 · RA4 · Tipos de datos avanzados» (§12) y «Ejemplos guiados · UD3 · RA4» (§12)"
aliases: ["Lista de diccionarios (Python)"]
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

# Lista de diccionarios

**Parte de:** [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/_MOC|UT03 — Tipos de datos avanzados]]

## Concepto

Una **lista de diccionarios** representa **varios registros con los mismos campos**: cada elemento de la lista es un diccionario (un producto, un alumno, una incidencia). Se recorre con `for` y en cada vuelta se accede a los campos por su clave. Es la forma en que llegan los datos de una base de datos o de una API.

## Sintaxis

```python
productos = [
    {"nombre": "Teclado", "precio": 25.0, "stock": 4},
    {"nombre": "Ratón", "precio": 15.0, "stock": 0},
]
for p in productos:
    print(p["nombre"], p["precio"])
```

## Ejemplo mínimo

```python
servidores = [
    {"nombre": "web-1", "cpu": 45, "activo": True},
    {"nombre": "web-2", "cpu": 92, "activo": True},
    {"nombre": "bd-1", "cpu": 0, "activo": False},
]
carga = 0
for s in servidores:
    if s["activo"]:
        carga = carga + s["cpu"]
        if s["cpu"] > 90:
            print("Alerta:", s["nombre"])
print("Carga total de los activos:", carga, "%")
```
Salida: `Alerta: web-2` y `Carga total de los activos: 137 %`.

## Errores encontrados

- Escribir `productos["nombre"]`: `productos` es la lista; el campo es del elemento (`p["nombre"]` dentro del `for`, o `productos[0]["nombre"]`).
- Registros con claves distintas (`"precio"` en uno y `"Precio"` en otro): `KeyError` en mitad del recorrido.

## Cuándo usarlo frente a alternativas

- Siempre que haya varios registros iguales; un único registro es un [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/Diccionarios|diccionario]] solo.

## Preguntas de repaso
¿Cómo se accede al nombre del primer producto de `productos = [{"nombre": ...}, ...]`?;;`productos[0]["nombre"]`: primero el índice de la lista y después la clave del diccionario.

## Relacionado
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/Diccionarios|Diccionarios]]
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/Recorrer-Colecciones|Recorrer colecciones]]
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/Elegir-Estructura-De-Datos|Elegir la estructura]]
- Fuente: teoría de la UD3, §12; ejemplos guiados, §12

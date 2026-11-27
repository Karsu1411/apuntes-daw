---
tipo: apunte
ambito: daw/año-2/desarrollo-python/unidades/ut03-tipos-de-datos-avanzados
estado: activo
fecha: 2026-11-21
resumen: "Un diccionario ({ }) guarda pares clave → valor; se accede con dic[\"clave\"], se cambia o se añade asignando y una clave que no existe da KeyError"
fuente: "Aula virtual de Python (Giacomo Lepore), UD3 · RA4: teoría «UD3 · RA4 · Tipos de datos avanzados» (§9) y «Ejemplos guiados · UD3 · RA4» (§9)"
aliases: ["Diccionarios (Python)"]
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

# Diccionarios

**Parte de:** [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/_MOC|UT03 — Tipos de datos avanzados]]

## Concepto

Un **diccionario** (`dict`) organiza la información en pares **clave → valor**, entre llaves. Las claves son únicas (normalmente cadenas) y sirven para localizar el valor. Es **mutable**: asignar a una clave que existe la **cambia** y a una que no existe la **añade**. Es ideal para un registro: alumno, producto, equipo, incidencia.

## Sintaxis

```python
alumno = {"nombre": "Ana", "edad": 20, "nota": 8.5}
alumno["nombre"]          # 'Ana'
alumno["nota"] = 9        # cambiar
alumno["grupo"] = "DAW2"  # añadir
del alumno["edad"]        # borrar
len(alumno)               # 3
```

## Ejemplo mínimo

```python
router = {"modelo": "RT-100", "ip": "192.168.1.1", "wifi": True}
router["ip"] = "192.168.0.1"
router["canal"] = 6
print(router)
```
Salida: `{'modelo': 'RT-100', 'ip': '192.168.0.1', 'wifi': True, 'canal': 6}`.

## Errores encontrados

- `dic["disco"]` con una clave que no existe → `KeyError: 'disco'`. Se comprueba con `in` o se usa [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/Metodo-Get|get()]].
- Escribir la clave sin comillas (`alumno[nombre]`): busca la **variable** `nombre`.
- Claves con distinta mayúscula (`"Nota"` y `"nota"`) son claves distintas.

## Cuándo usarlo frente a alternativas

- Diccionario cuando cada dato tiene nombre; lista cuando importan el orden y la posición; varios registros iguales, [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/Lista-De-Diccionarios|lista de diccionarios]].

## Preguntas de repaso
¿Qué pasa al asignar `dic["x"] = 1` si `"x"` existe y si no existe?;;Si existe, cambia su valor; si no, añade la clave.
¿Qué error da leer `dic["clave"]` si la clave no existe?;;`KeyError`; se evita con `in` o con `dic.get("clave")`.

## Relacionado
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/Metodo-Get|get()]]
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/Recorrer-Diccionarios|Recorrer diccionarios]]
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT03-Tipos-De-Datos-Avanzados/Lista-De-Diccionarios|Lista de diccionarios]]
- Fuente: teoría de la UD3, §9; ejemplos guiados, §9

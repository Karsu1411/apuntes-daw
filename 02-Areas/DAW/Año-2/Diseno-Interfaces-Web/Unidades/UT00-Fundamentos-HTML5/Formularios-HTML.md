---
tipo: apunte
ambito: daw/año-2/diseno-interfaces-web/unidades/ut00-fundamentos-html5
estado: activo
fecha: 2026-11-21
resumen: "form con action y method (get en la URL para búsquedas, post en el cuerpo para datos personales); cada campo con label for = id, name para el servidor y value; fieldset y legend agrupan"
fuente: "Aula virtual de DIW (Helena Corroto), UT0 - HTML: temario «UT0 · Fundamentos de HTML5» y diapositivas, apartado 0.7"
aliases: ["Formularios (HTML)"]
autoria: ia
revisado_ia:
tags: [formato/concepto, tema/html-css, flashcards/diw]
cssclasses: [karsu, karsu-tipo-apunte, karsu-formato-concepto, karsu-naturaleza-visual]
---

> [!info]- Guía: Apunte
> Conocimiento que viene de una **fuente externa**: clase, libro, vídeo, curso...
> **formato/:** se elige al crear. `clase` añade *Apuntes originales de clase* y el aviso *Ampliado*.
> En DAW se añaden las secciones de la naturaleza del módulo (código, infra, visual...).
> **fuente:** autor, título o enlace.
> **resumen:** la idea principal en una línea.
> Secciones opcionales: comando **Insertar bloque**.

# Formularios

**Parte de:** [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/_MOC|UT00 — Fundamentos de HTML5]]

## Concepto

`form` recoge datos: `action` dice a dónde se envían y `method` cómo: **`get`** los pone en la URL (búsquedas) y **`post`** los manda en el cuerpo de la petición (datos personales). Procesarlos es de DWES. Cada campo lleva su **`label`** con `for` igual al **`id`** del campo (pulsar el texto activa el campo), y un **`name`**, el nombre con el que llega al servidor. En `radio` y `checkbox`, `value` es lo que se envía. `fieldset` + `legend` agrupan campos.

## Sintaxis

```html
<form action="#" method="post">
    <fieldset>
        <legend>Tus datos</legend>
        <label for="nombre">Nombre</label>
        <input type="text" id="nombre" name="nombre">
    </fieldset>
    <button type="submit">Enviar</button>
</form>
```

## Ejemplo mínimo

Un formulario `method="get"` con un campo `name="q"` y `action="#"`.

Cómo verificarlo: al enviar, la URL termina en `?q=lo-escrito`; con `post`, no aparece en la URL (F12 → Red → Carga útil).

## Errores encontrados

- `label` sin `for`, o `for` que no coincide con el `id`: pulsar el texto no hace nada (accesibilidad).
- Campos sin `name`: no llegan al servidor.
- `id` repetidos en la misma página.

## Cuándo usarlo frente a alternativas

- `get` para búsquedas y filtros (la URL se puede compartir); `post` para datos personales o que cambian algo.

## Preguntas de repaso
¿Qué tiene que coincidir para que un `label` active su campo?;;El `for` del `label` con el `id` del campo.
Diferencia entre `get` y `post` en un formulario;;`get` pone los datos en la URL (búsquedas); `post` los envía en el cuerpo de la petición (datos personales).

## Relacionado
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/Tipos-De-Input|Tipos de input]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/Validacion-Nativa|Validación nativa]]

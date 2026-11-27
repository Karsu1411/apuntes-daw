---
tipo: apunte
ambito: daw/año-2/diseno-interfaces-web/unidades/ut00-fundamentos-html5
estado: activo
fecha: 2026-11-21
resumen: "text, email, password, number, tel, date, checkbox, radio (mismo name en el grupo), file y submit; además textarea (con cierre), select con option y button"
fuente: "Aula virtual de DIW (Helena Corroto), UT0 - HTML: temario «UT0 · Fundamentos de HTML5» y diapositivas, apartado 0.7"
aliases: ["Tipos de input (HTML)"]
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

# Tipos de input y otros campos

**Parte de:** [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/_MOC|UT00 — Fundamentos de HTML5]]

## Concepto

El atributo `type` de `input` cambia el campo y, en el móvil, el teclado. Además hay `textarea` (texto largo, **sí** tiene cierre), `select` con `option` (lista desplegable) y `button` (`type="submit"` envía, `type="reset"` vacía). `placeholder` es un texto gris de ayuda que desaparece al escribir; `checked` marca por defecto.

## Sintaxis

| `type` | Ventaja |
|---|---|
| `text` | El tipo por defecto |
| `email` | Comprueba la @; en el móvil, teclado con @ |
| `password` | Oculta lo escrito con puntos |
| `number` | Solo números; admite `min`, `max` y `step` |
| `tel` | En el móvil, teclado numérico |
| `date` | Calendario para elegir |
| `checkbox` / `radio` | Varias marcables / solo una |
| `file` / `submit` | Subir archivo / enviar |

## Ejemplo mínimo

```html
<input type="radio" id="comida" name="turno" value="comida" checked>
<label for="comida">Comida</label>
<input type="radio" id="cena" name="turno" value="cena">
<label for="cena">Cena</label>
<label for="sala">Sala</label>
<select id="sala" name="sala"><option>Interior</option><option>Terraza</option></select>
<label for="notas">Comentarios</label>
<textarea id="notas" name="notas" rows="4"></textarea>
```
Cómo verificarlo: solo se puede marcar un turno; en el móvil (barra de dispositivos), un `tel` saca el teclado numérico.

## Errores encontrados

- **`radio` con `name` distintos:** se pueden marcar los dos.
- Usar `placeholder` en lugar de `label`: desaparece al escribir y no lo leen todos los lectores de pantalla.
- `<textarea/>` sin cierre.

## Cuándo usarlo frente a alternativas

- El `type` más concreto posible: el navegador valida y el móvil saca el teclado adecuado.

## Preguntas de repaso
¿Cómo consigues que en un grupo de `radio` solo se pueda marcar uno?;;Dando a todos el mismo `name`.
¿Qué tipo de `input` muestra en el móvil el teclado numérico y cuál el teclado con @?;;`tel` el numérico; `email` el de la @.

## Relacionado
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/Formularios-HTML|Formularios]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/Validacion-Nativa|Validación nativa]]

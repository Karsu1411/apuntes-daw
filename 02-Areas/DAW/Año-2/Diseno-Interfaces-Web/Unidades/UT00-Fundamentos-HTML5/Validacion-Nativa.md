---
tipo: apunte
ambito: daw/año-2/diseno-interfaces-web/unidades/ut00-fundamentos-html5
estado: activo
fecha: 2026-11-21
resumen: "Sin JavaScript, el navegador valida con required, minlength y maxlength, min y max, y el type (email, number, date) antes de enviar"
fuente: "Aula virtual de DIW (Helena Corroto), UT0 - HTML: temario «UT0 · Fundamentos de HTML5» y diapositivas, apartado 0.7"
aliases: ["Validación HTML5"]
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

# Validación nativa de formularios

**Parte de:** [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/_MOC|UT00 — Fundamentos de HTML5]]

## Concepto

HTML5 valida formularios **sin JavaScript**: el navegador no envía y muestra un aviso si no se cumple `required` (obligatorio), `minlength`/`maxlength` (longitud del texto), `min`/`max` (en números y fechas) o el formato del `type` (`email`, `number`). Es la primera capa; el servidor tiene que volver a validar siempre (DWES).

## Sintaxis

```html
<input type="text" id="nombre" name="nombre" required minlength="3" maxlength="40">
<input type="email" id="email" name="email" required>
<input type="number" id="personas" name="personas" min="1" max="8" value="2">
```

## Ejemplo mínimo

Un formulario con los tres campos de arriba y un botón de enviar.

Cómo verificarlo: enviarlo vacío, con un nombre de 2 letras, un email sin @ o 9 personas: el navegador lo impide y señala el campo.

## Errores encontrados

- Confiar solo en la validación del navegador: se salta desde F12 quitando `required`. El servidor valida de nuevo ([[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Validacion-En-Servidor|validación en servidor]]).
- No marcar en la etiqueta qué campos son obligatorios (un `*` explicado).

## Cuándo usarlo frente a alternativas

- Siempre como primera capa; JavaScript (DWEC) para mensajes a medida; el servidor, siempre.

## Preguntas de repaso
Tres atributos de validación nativa y qué hacen;;`required` (obligatorio), `minlength`/`maxlength` (longitud) y `min`/`max` (rango numérico o de fecha).

## Relacionado
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/Formularios-HTML|Formularios]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/Tipos-De-Input|Tipos de input]]

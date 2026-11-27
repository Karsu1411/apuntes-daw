---
tipo: apunte
ambito: daw/año-2/dw-entorno-cliente/unidades/ut03-objetos-predefinidos-del-lenguaje
estado: activo
fecha: 2026-11-21
resumen: "textContent cambia el texto visible sin interpretar etiquetas; insertAdjacentHTML añade HTML (solo cadenas fijas, nunca texto del usuario); console.log es para el desarrollador, textContent para el usuario"
fuente: "Aula virtual de DWEC (Giacomo Lepore), UD3_RA3 Objetos predefinidos del lenguaje: apuntes interactivos «DWEC · UD3 · RA3», tema 4.2–4.3"
aliases: ["textContent e insertAdjacentHTML (JavaScript)"]
autoria: ia
revisado_ia:
tags: [formato/concepto, tema/javascript, flashcards/dwec]
cssclasses: [karsu, karsu-tipo-apunte, karsu-formato-concepto, karsu-naturaleza-codigo]
---

> [!info]- Guía: Apunte
> Conocimiento que viene de una **fuente externa**: clase, libro, vídeo, curso...
> **formato/:** se elige al crear. `clase` añade *Apuntes originales de clase* y el aviso *Ampliado*.
> En DAW se añaden las secciones de la naturaleza del módulo (código, infra, visual...).
> **fuente:** autor, título o enlace.
> **resumen:** la idea principal en una línea.
> Secciones opcionales: comando **Insertar bloque**.

# Generar contenido en la página

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT03-Objetos-Predefinidos-Del-Lenguaje/_MOC|UT03 — Objetos predefinidos del lenguaje]]

## Concepto

Para generar contenido visible: **`textContent`** cambia el texto de un elemento y **no interpreta** etiquetas (lo que se escriba sale tal cual, seguro). **`insertAdjacentHTML(posición, html)`** inserta HTML interpretado (`"beforeend"`: al final dentro del elemento). Nunca se inserta como HTML texto escrito por el usuario (riesgo de inyección). Y no confundir: `console.log()` es salida **de desarrollo**; `textContent` modifica lo que **ve el usuario**.

## Sintaxis

```js
document.querySelector("#salida").textContent = "Texto generado desde JavaScript";
document.body.insertAdjacentHTML("beforeend", "<p>Elemento añadido desde JavaScript</p>");
```

## Ejemplo mínimo

```html
<p id="salida">Esperando...</p>
<script>
  const salida = document.querySelector("#salida");
  salida.textContent = "<b>Hola</b>";
</script>
```
Cómo verificarlo: se ve literalmente `<b>Hola</b>`, sin negrita: `textContent` no interpreta etiquetas.

## Errores encontrados

- `insertAdjacentHTML` (o `innerHTML`) con lo que escribe el usuario: puede inyectar código.
- Usar `console.log` para "mostrar al usuario": el usuario no abre la consola.
- Usar `"afterend"` para añadir un `<li>` a una lista: lo deja fuera, como hermano. Para último hijo, dentro del elemento, es `"beforeend"`. (laboratorio, 5)

## Cuándo usarlo frente a alternativas

- `textContent` para texto; HTML solo con cadenas fijas (la creación de elementos con el DOM se ve en la UD6).

## Preguntas de repaso
¿Qué diferencia hay entre `console.log()` y `textContent`?;;`console.log` es salida para el desarrollador (Console); `textContent` cambia el texto que ve el usuario en la página.
¿Por qué `textContent` es más seguro que insertar HTML?;;Porque no interpreta etiquetas: lo que escribe el usuario sale como texto y no puede inyectar HTML ni scripts.

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT03-Objetos-Predefinidos-Del-Lenguaje/Objeto-Document|document]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT03-Objetos-Predefinidos-Del-Lenguaje/Dialogos-Alert-Confirm-Prompt|alert, confirm y prompt]]
- Fuente: apuntes de la UD3, «Interactuar con el usuario y generar contenido»
- Laboratorio del aula: experimento 5

---
tipo: apunte
ambito: daw/año-2/dw-entorno-cliente/unidades/ut03-objetos-predefinidos-del-lenguaje
estado: activo
fecha: 2026-11-21
resumen: "window.open(url, nombre, opciones) abre una ventana y devuelve su referencia, que se guarda para cerrarla con close(); se abre desde una acción del usuario porque los navegadores bloquean popups"
fuente: "Aula virtual de DWEC (Giacomo Lepore), UD3_RA3 Objetos predefinidos del lenguaje: apuntes interactivos «DWEC · UD3 · RA3», tema 6"
aliases: ["window.open (JavaScript)"]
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

# Ventanas secundarias

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT03-Objetos-Predefinidos-Del-Lenguaje/_MOC|UT03 — Objetos predefinidos del lenguaje]]

## Concepto

`window.open(url, nombre, opciones)` abre otra ventana y **devuelve una referencia** a ella, que se guarda en una variable para poder usarla o cerrarla después con `close()`. Se abre **desde una acción del usuario** (un clic): los navegadores bloquean los popups abiertos sin ella. La ventana abierta conserva relación con la que la abrió mediante `window.opener`, con restricciones de seguridad y origen.

## Sintaxis

```js
let ventanaSecundaria = null;
document.querySelector("#abrir").addEventListener("click", () => {
  ventanaSecundaria = window.open("secundaria.html", "ventanaSecundaria", "width=500,height=350");
});
document.querySelector("#cerrar").addEventListener("click", () => {
  if (ventanaSecundaria) ventanaSecundaria.close();
});
```

## Ejemplo mínimo

Con `index.html` (botones Abrir y Cerrar y el código de arriba) y una `secundaria.html` cualquiera, servidos en `localhost`.

Cómo verificarlo: Abrir crea la ventana de 500 × 350; Cerrar la cierra. Si se llama a `window.open` al cargar la página, el navegador la bloquea.

## Errores encontrados

- Abrir la ventana al cargar la página: bloqueada como popup.
- No guardar la referencia: luego no se puede cerrar ni usar.
- Confundir `window.open()` (abre y devuelve la referencia, o `null` si se bloquea) con `window.opener` (en la secundaria, apunta a la que la abrió; puede ser `null`). Y `localStorage` se comparte por origen, no por usar el mismo navegador. (laboratorio, 9)

## Cuándo usarlo frente a alternativas

- Monitores secundarios o vistas auxiliares; para la mayoría de casos, un modal en la misma página es mejor experiencia.

## Preguntas de repaso
¿Qué devuelve `window.open()` y por qué se abre desde un clic?;;Una referencia a la nueva ventana (para usarla o cerrarla); desde un clic porque los navegadores bloquean los popups sin acción del usuario.

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT03-Objetos-Predefinidos-Del-Lenguaje/Objeto-Window|window]]
- Fuente: apuntes de la UD3, «Crear otra ventana y conservar su referencia»
- Ejemplo del aula: Centro de control de una misión web, «Monitor secundario»
- Laboratorio del aula: experimento 9

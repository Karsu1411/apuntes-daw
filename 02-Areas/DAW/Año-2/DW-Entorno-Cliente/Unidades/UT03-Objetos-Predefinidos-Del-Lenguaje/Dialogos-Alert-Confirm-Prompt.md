---
tipo: apunte
ambito: daw/año-2/dw-entorno-cliente/unidades/ut03-objetos-predefinidos-del-lenguaje
estado: activo
fecha: 2026-11-21
resumen: "alert() avisa, confirm() devuelve true o false y prompt() devuelve el texto escrito (o null si se cancela); bloquean la página, solo para aprender y pruebas rápidas"
fuente: "Aula virtual de DWEC (Giacomo Lepore), UD3_RA3 Objetos predefinidos del lenguaje: apuntes interactivos «DWEC · UD3 · RA3», tema 4.1"
aliases: ["alert y prompt (JavaScript)"]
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

# alert, confirm y prompt

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT03-Objetos-Predefinidos-Del-Lenguaje/_MOC|UT03 — Objetos predefinidos del lenguaje]]

## Concepto

Diálogos del navegador para interactuar con el usuario: `alert(mensaje)` muestra un aviso; `confirm(pregunta)` devuelve `true` (Aceptar) o `false` (Cancelar); `prompt(pregunta)` devuelve el **texto** escrito o **`null`** si se cancela. Bloquean la interacción mientras están abiertos: sirven para aprender y para pruebas rápidas; más adelante se usan formularios.

## Sintaxis

```js
alert("Bienvenido a la UD3");
const continuar = confirm("¿Quieres continuar?");   // true o false
const nombre = prompt("Escribe tu nombre:");        // texto o null
```

## Ejemplo mínimo

```js
const edad = prompt("¿Cuántos años tienes?");
if (edad === null) {
  console.log("Cancelado");
} else if (Number.isNaN(Number(edad)) || edad.trim() === "") {
  console.log("No es un número");
} else {
  console.log("Edad:", Number(edad));
}
```
Cómo verificarlo: prueba con `25`, con `hola`, vacío y pulsando Cancelar.

## Errores encontrados

- Usar lo que devuelve `prompt` como número sin convertir: es texto.
- No contemplar `null` (Cancelar): `nombre.trim()` da `TypeError`.

## Cuándo usarlo frente a alternativas

- Solo para prototipos y pruebas; en una web real, formularios y mensajes en la página (UD5).

## Preguntas de repaso
¿Qué devuelven `confirm()` y `prompt()`?;;`confirm`: `true` o `false`. `prompt`: el texto escrito (string) o `null` si se cancela.

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT03-Objetos-Predefinidos-Del-Lenguaje/Generar-Contenido|Generar contenido]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Conversion-De-Tipos|Conversión de tipos (UT02)]]
- Fuente: apuntes de la UD3, «4.1 alert, confirm y prompt»

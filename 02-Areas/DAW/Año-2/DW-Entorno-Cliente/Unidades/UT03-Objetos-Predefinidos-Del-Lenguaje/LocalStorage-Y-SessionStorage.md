---
tipo: apunte
ambito: daw/año-2/dw-entorno-cliente/unidades/ut03-objetos-predefinidos-del-lenguaje
estado: activo
fecha: 2026-11-21
resumen: "setItem, getItem (null si no existe) y removeItem guardan pares clave-valor en el navegador; localStorage persiste al cerrar, sessionStorage solo dura la pestaña; todo se guarda como texto y nunca secretos"
fuente: "Aula virtual de DWEC (Giacomo Lepore), UD3_RA3 Objetos predefinidos del lenguaje: apuntes interactivos «DWEC · UD3 · RA3», tema 5"
aliases: ["localStorage (JavaScript)"]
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

# localStorage y sessionStorage

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT03-Objetos-Predefinidos-Del-Lenguaje/_MOC|UT03 — Objetos predefinidos del lenguaje]]

## Concepto

El navegador puede guardar pequeños datos en el equipo del usuario como pares **clave-valor de texto**. **`localStorage`** persiste entre recargas y al cerrar y volver a abrir el navegador; **`sessionStorage`** tiene la misma API pero dura solo la sesión de esa **pestaña**. `getItem` devuelve **`null`** si la clave no existe. **Todo se guarda como texto**: un número hay que convertirlo al leerlo. Nunca contraseñas, claves ni secretos.

## Sintaxis

```js
localStorage.setItem("nombre", "Marta");
localStorage.getItem("nombre");      // "Marta" (o null)
localStorage.removeItem("nombre");
sessionStorage.setItem("paso", "2");
```

## Ejemplo mínimo

```js
const visitas = Number(localStorage.getItem("visitas") ?? 0) + 1;
localStorage.setItem("visitas", visitas);
document.querySelector("#salida").textContent = `Visitas: ${visitas}`;
```
Cómo verificarlo: recarga varias veces y cierra el navegador: el contador sigue. En F12 → Application → Local Storage se ve y se borra la clave.

## Errores encontrados

- `localStorage.getItem("visitas") + 1` sin convertir: concatena (`"11"`).
- No contemplar el `null` de la primera vez.
- Guardar datos sensibles: cualquier script de la página los lee.
- Invertir clave y valor en `setItem(clave, valor)`, cambiar mayúsculas de la clave (distingue) o esperar `undefined` de una clave que no existe: `getItem` devuelve `null`. (laboratorio, 8)

## Cuándo usarlo frente a alternativas

- `localStorage` para preferencias que deben durar (tema, idioma); `sessionStorage` para el estado de un proceso en una pestaña (paso de un formulario); datos importantes, en el servidor.

## Preguntas de repaso
Diferencia entre `localStorage` y `sessionStorage`;;`localStorage` persiste al cerrar el navegador; `sessionStorage` dura solo la sesión de esa pestaña. La API es la misma.
¿Qué tipo de dato guarda `localStorage` y qué devuelve `getItem` si no hay nada?;;Siempre texto (string); `getItem` devuelve `null` si la clave no existe.

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT03-Objetos-Predefinidos-Del-Lenguaje/Objeto-Window|window]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/Cookies|Cookies (DWES)]]: la otra forma de guardar en el cliente
- Fuente: apuntes de la UD3, «Guardar información en el navegador»
- Ejemplo del aula: Centro de control de una misión web, «Memoria del navegador»
- Laboratorio del aula: experimento 8

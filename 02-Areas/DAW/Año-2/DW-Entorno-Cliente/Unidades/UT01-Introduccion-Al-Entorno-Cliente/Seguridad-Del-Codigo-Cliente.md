---
tipo: apunte
ambito: daw/año-2/dw-entorno-cliente/unidades/ut01-introduccion-al-entorno-cliente
estado: activo
fecha: 2026-11-21
resumen: "El JavaScript del cliente da respuesta inmediata e interfaces dinámicas, pero se descarga y se puede inspeccionar: nunca contraseñas ni claves en él, y todo lo que valide hay que validarlo también en el servidor"
fuente: "Aula virtual de DWEC (Giacomo Lepore), UD1 — Introducción al entorno cliente (RA1): apuntes «UD1 · Introducción al entorno cliente» y guía de errores frecuentes del examen"
aliases: ["Seguridad del JavaScript cliente"]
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

# Ventajas y riesgos del código cliente

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT01-Introduccion-Al-Entorno-Cliente/_MOC|UT01 — Introducción al entorno cliente]]

## Concepto

Todo el JavaScript del cliente **se descarga y se puede inspeccionar** (F12 → Sources): nunca se guardan en él contraseñas ni claves, y lo que valide el cliente hay que **volver a validarlo en el servidor**.

## Sintaxis

| Ventajas | Limitaciones y riesgos |
|---|---|
| Respuesta inmediata a muchas interacciones | El código se puede inspeccionar |
| Interfaces dinámicas sin recargar la página | Depende de las capacidades del navegador |
| Parte del trabajo se hace en el equipo del usuario | Restricciones de seguridad |
| Actualizar fragmentos sin recargar | Un código pesado afecta al rendimiento |

## Ejemplo mínimo

```js
// app.js — MAL: cualquiera lo lee en F12 → Sources
const CLAVE_API = "sk_live_...";
```
Cómo verificarlo: abre F12 → Sources en cualquier web y lee su JavaScript: todo está ahí.

## Errores encontrados

- **Creer que una clave en `app.js` está protegida** (examen UD1).
- Confiar en una validación hecha solo en el navegador: se salta desde F12.

## Cuándo usarlo frente a alternativas

- Cliente para lo que puede ver cualquiera; las claves y la lógica sensible, en el servidor.

## Preguntas de repaso
¿Por qué no se debe guardar una clave privada en el JavaScript del cliente?;;Porque el navegador descarga ese código y cualquiera puede inspeccionarlo.

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT01-Introduccion-Al-Entorno-Cliente/Cliente-Y-Servidor|Cliente y servidor]]

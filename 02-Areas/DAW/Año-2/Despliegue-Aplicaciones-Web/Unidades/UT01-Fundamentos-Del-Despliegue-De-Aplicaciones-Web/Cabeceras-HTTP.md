---
tipo: apunte
ambito: daw/año-2/despliegue-aplicaciones-web/unidades/ut01-fundamentos-del-despliegue-de-aplicaciones-web
estado: activo
fecha: 2026-11-21
resumen: "Host (obligatoria desde HTTP/1.1, permite varias webs en un servidor), User-Agent, Accept, Authorization, Cookie y Set-Cookie, Content-Type, Cache-Control, Location (en 3xx) y Server o X-Powered-By (se ocultan en producción)"
fuente: "Aula virtual de Despliegue (Ismael Pérez Roldán), UT1: apuntes «Arquitecturas web» y guía de repaso propia del 2026-10-26"
aliases: ["Cabeceras HTTP (Despliegue)"]
autoria: ia
revisado_ia:
tags: [formato/concepto, tema/redes, flashcards/despliegue]
cssclasses: [karsu, karsu-tipo-apunte, karsu-formato-concepto, karsu-naturaleza-infra]
---

> [!info]- Guía: Apunte
> Conocimiento que viene de una **fuente externa**: clase, libro, vídeo, curso...
> **formato/:** se elige al crear. `clase` añade *Apuntes originales de clase* y el aviso *Ampliado*.
> En DAW se añaden las secciones de la naturaleza del módulo (código, infra, visual...).
> **fuente:** autor, título o enlace.
> **resumen:** la idea principal en una línea.
> Secciones opcionales: comando **Insertar bloque**.

# Cabeceras HTTP

**Parte de:** [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/_MOC|UT01 — Fundamentos del despliegue de aplicaciones web]]

## Concepto

Las cabeceras son los metadatos de la petición y de la respuesta. Las que hay que saber para desplegar: `Host` (obligatoria desde HTTP/1.1; permite **varias webs en un mismo servidor**, la base de los sitios virtuales), `Authorization` (credenciales o tokens), `Cookie`/`Set-Cookie`, `Content-Type`, `Cache-Control`, `Location` (destino de una redirección 3xx) y `Server`/`X-Powered-By`, que **revelan el software** y se ocultan en producción.

## Sintaxis

| Cabecera | Va en | Para qué |
|---|---|---|
| `Host` | Petición | Qué web del servidor se pide |
| `User-Agent` | Petición | Qué cliente hace la petición |
| `Accept` | Petición | Qué formatos acepta |
| `Authorization` | Petición | Credenciales o token |
| `Cookie` / `Set-Cookie` | Petición / respuesta | Estado entre peticiones |
| `Content-Type` | Las dos | Tipo del cuerpo |
| `Cache-Control` | Las dos | Política de caché |
| `Location` | Respuesta 3xx | A dónde redirigir |
| `Server`, `X-Powered-By` | Respuesta | Software del servidor (ocultar en producción) |

## Ejemplo mínimo

```bash
curl -sI http://localhost/ | grep -iE '^(server|x-powered-by|content-type):'
```
Cómo verificarlo: se ve la versión de Apache y de PHP; en la UT02 se ocultan con `ServerTokens` y `expose_php`.

## Errores encontrados

- Dejar `Server: Apache/2.4.56 (Debian)` y `X-Powered-By: PHP/8.0.30` en producción: dan pistas de qué vulnerabilidades probar.

## Cuándo usarlo frente a alternativas

- `Host` para entender los sitios virtuales ([[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Sitios-Virtuales|UT02]]); las de seguridad, al configurar el servidor.

## Preguntas de repaso
¿Para qué sirve la cabecera `Host` y desde qué versión es obligatoria?;;Dice qué web del servidor se pide, lo que permite varias webs en un servidor (sitios virtuales). Obligatoria desde HTTP/1.1.

## Relacionado
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/Codigos-De-Estado|Códigos de estado]]
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Cabeceras-De-Seguridad|Cabeceras de seguridad (UT02)]]

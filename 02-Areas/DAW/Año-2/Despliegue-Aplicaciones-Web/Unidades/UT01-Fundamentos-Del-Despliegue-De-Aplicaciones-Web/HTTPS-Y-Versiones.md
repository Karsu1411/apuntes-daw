---
tipo: apunte
ambito: daw/año-2/despliegue-aplicaciones-web/unidades/ut01-fundamentos-del-despliegue-de-aplicaciones-web
estado: activo
fecha: 2026-11-21
resumen: "HTTPS = HTTP + TLS: confidencialidad, integridad y autenticación del servidor, pero no oculta el dominio ni protege de fallos de la aplicación; se redirige del 80 al 443 con un 301; HTTP/1.1, HTTP/2 y HTTP/3 (QUIC)"
fuente: "Aula virtual de Despliegue (Ismael Pérez Roldán), UT1: apuntes «Arquitecturas web» y guía de repaso propia del 2026-10-26"
aliases: ["HTTPS (concepto)"]
autoria: ia
revisado_ia:
tags: [formato/concepto, tema/redes, tema/seguridad, flashcards/despliegue]
cssclasses: [karsu, karsu-tipo-apunte, karsu-formato-concepto, karsu-naturaleza-infra]
---

> [!info]- Guía: Apunte
> Conocimiento que viene de una **fuente externa**: clase, libro, vídeo, curso...
> **formato/:** se elige al crear. `clase` añade *Apuntes originales de clase* y el aviso *Ampliado*.
> En DAW se añaden las secciones de la naturaleza del módulo (código, infra, visual...).
> **fuente:** autor, título o enlace.
> **resumen:** la idea principal en una línea.
> Secciones opcionales: comando **Insertar bloque**.

# HTTPS y versiones de HTTP

**Parte de:** [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/_MOC|UT01 — Fundamentos del despliegue de aplicaciones web]]

## Concepto

**HTTPS** = HTTP + **TLS** (sucesor de SSL). Aporta **confidencialidad** (nadie lee lo que viaja), **integridad** (nadie lo cambia) y **autenticación del servidor** (el certificado). ⚠️ **No** oculta a qué dominio te conectas ni protege de fallos de la aplicación (una inyección SQL sigue funcionando). Lo normal es redirigir del 80 al 443 con un **301**. Versiones: HTTP/1.1 → HTTP/2 (varias peticiones por conexión) → HTTP/3 (QUIC en vez de TCP).

## Sintaxis

| Versión | Novedad |
|---|---|
| HTTP/1.1 | `Host` obligatoria, conexiones persistentes |
| HTTP/2 | Varias peticiones a la vez por una conexión |
| HTTP/3 | Sobre QUIC (UDP) en vez de TCP |

## Ejemplo mínimo

```bash
curl -sI http://ejemplo.com | grep -i '^location'
curl -sI --http2 https://ejemplo.com | head -1
```
Cómo verificarlo: muchas webs responden en el 80 con un 301 hacia `https://`; la segunda muestra `HTTP/2 200`.

## Errores encontrados

- ⚠️ Creer que HTTPS hace segura la aplicación: solo protege el transporte.
- Redirigir a HTTPS con un 302: es permanente, va un 301.

## Cuándo usarlo frente a alternativas

- HTTPS siempre en producción; la configuración en Apache, en la [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/HTTPS-En-Apache|UT02]].

## Preguntas de repaso
¿Qué aporta HTTPS y qué no protege?;;Confidencialidad, integridad y autenticación del servidor. No oculta el dominio ni protege de fallos de la aplicación (inyección SQL).

## Relacionado
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/Codigos-De-Estado|Códigos de estado]]
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Certificados-Digitales|Certificados digitales (UT02)]]

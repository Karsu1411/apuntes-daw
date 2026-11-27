---
tipo: apunte
ambito: daw/año-2/despliegue-aplicaciones-web/unidades/ut01-fundamentos-del-despliegue-de-aplicaciones-web
estado: activo
fecha: 2026-11-21
resumen: "1xx informativo, 2xx éxito (200, 201, 204), 3xx redirección (301 permanente, 302 temporal, 304 caché), 4xx error del cliente (401 autenticación frente a 403 autorización) y 5xx del servidor (502 y 504: falla o tarda el backend)"
fuente: "Aula virtual de Despliegue (Ismael Pérez Roldán), UT1: apuntes «Arquitecturas web» y guía de repaso propia del 2026-10-26"
aliases: ["Códigos de estado (Despliegue)"]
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

# Códigos de estado HTTP

**Parte de:** [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/_MOC|UT01 — Fundamentos del despliegue de aplicaciones web]]

## Concepto

El código resume qué pasó y su primer dígito da la familia. Los pares que caen en examen: **401** = "no sé quién eres, identifícate" (autenticación) frente a **403** = "sé quién eres, pero no tienes permiso" (autorización); **301** permanente (afecta al SEO) frente a **302** temporal; **502 y 504** los devuelve el **proxy** cuando el programa de detrás falla o tarda: se mira primero el backend.

## Sintaxis

| Familia | Los que hay que saber |
|---|---|
| 1xx informativo | 100 Continue |
| 2xx éxito | 200 OK · 201 Created (tras un POST) · 204 No Content (tras un DELETE) |
| 3xx redirección | 301 permanente · 302 temporal · 304 Not Modified (caché) |
| 4xx error del cliente | 400 mal formada · 401 · 403 · 404 · 405 método no permitido · 429 demasiadas peticiones |
| 5xx error del servidor | 500 · 502 Bad Gateway · 503 no disponible · 504 Gateway Timeout |

## Ejemplo mínimo

```bash
curl -s -o /dev/null -w '%{http_code}\n' http://localhost/no-existe
```
Cómo verificarlo: `404`. Con una zona protegida con autenticación básica (UT02), sin credenciales sale `401`.

## Errores encontrados

- ⚠️ Confundir 401 y 403.
- Ante un 502 o 504, mirar el proxy en vez del backend.

## Cuándo usarlo frente a alternativas

- Leer el código antes que el cuerpo; en los logs de Apache, filtrar por 4xx y 5xx.

## Preguntas de repaso
Diferencia entre 401 y 403;;401: no identificado (autenticación). 403: identificado pero sin permiso (autorización).
¿Qué significan 502 y 504 y dónde se mira?;;El proxy no recibe bien la respuesta del backend (falla o tarda); se mira el backend.

## Relacionado
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/Metodos-HTTP|Métodos HTTP]]
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/HTTPS-Y-Versiones|HTTPS y versiones de HTTP]]

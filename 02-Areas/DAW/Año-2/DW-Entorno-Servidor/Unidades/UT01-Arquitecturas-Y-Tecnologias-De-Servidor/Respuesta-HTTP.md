---
tipo: apunte
ambito: daw/año-2/dw-entorno-servidor/unidades/ut01-arquitecturas-y-tecnologias-de-servidor
estado: activo
fecha: 2026-11-21
resumen: "Línea de estado (HTTP/1.1 200 OK), cabeceras como Content-Type (tipo MIME del cuerpo), Server y Last-Modified (caché), una línea en blanco y el cuerpo"
fuente: "Aula virtual de DWES (David Arroyo), U.T.1 Arquitecturas y tecnologías de servidor (RA1): presentaciones «El protocolo de las páginas web (HTTP)» y «Anatomía de la red», infografía de tres capas, guía de XAMPP y revisión de la prueba escrita de RA1"
aliases: ["Respuesta y cabeceras HTTP (DWES)"]
autoria: ia
revisado_ia:
tags: [formato/concepto, tema/php, tema/redes, flashcards/dwes]
cssclasses: [karsu, karsu-tipo-apunte, karsu-formato-concepto, karsu-naturaleza-codigo]
---

> [!info]- Guía: Apunte
> Conocimiento que viene de una **fuente externa**: clase, libro, vídeo, curso...
> **formato/:** se elige al crear. `clase` añade *Apuntes originales de clase* y el aviso *Ampliado*.
> En DAW se añaden las secciones de la naturaleza del módulo (código, infra, visual...).
> **fuente:** autor, título o enlace.
> **resumen:** la idea principal en una línea.
> Secciones opcionales: comando **Insertar bloque**.

# Respuesta HTTP

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT01-Arquitecturas-Y-Tecnologias-De-Servidor/_MOC|UT01 — Arquitecturas y tecnologías de servidor]]

## Concepto

La respuesta tiene una **línea de estado** (versión, [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT01-Arquitecturas-Y-Tecnologias-De-Servidor/Codigos-De-Estado-HTTP|código]] y texto), **cabeceras** (metadatos), **una línea en blanco** que las separa del cuerpo, y el **cuerpo** (HTML, una imagen, un PDF...). `Content-Type` dice qué es el cuerpo (tipo **MIME**): con él el navegador decide si lo pinta, lo muestra como imagen o lo descarga.

## Sintaxis

```text
HTTP/1.1 200 OK                         ← línea de estado
Content-Type: text/html; charset=UTF-8  ← cabeceras
Server: Apache/2.4.56 (Debian)
Last-Modified: Thu, 15 Oct 2026 10:00:00 GMT
                                        ← línea en blanco
<!DOCTYPE html>...                      ← cuerpo
```

| Cabecera | Pregunta que responde |
|---|---|
| `Content-Type` | ¿Qué es el cuerpo? (tipo MIME) |
| `Server` | ¿Quién contesta? (Apache y a veces el sistema) |
| `Last-Modified` | ¿Ha cambiado desde la última vez? (caché) |

## Ejemplo mínimo

```bash
curl -sI http://localhost/
```
Cómo verificarlo: `-I` pide solo las cabeceras; se ven la línea de estado, `Server` y `Content-Type`.

## Errores encontrados

- **No saber qué indica `Content-Type`** (pregunta sin contestar en la prueba escrita de RA1): el tipo MIME del cuerpo.
- `Server` revela la versión exacta de Apache: en producción se oculta (Despliegue, cabeceras de seguridad).

## Cuándo usarlo frente a alternativas

- Leer las cabeceras cuando el navegador hace algo raro con un recurso (lo descarga en vez de mostrarlo, usa una versión vieja de la caché).

## Preguntas de repaso
¿Qué indica la cabecera `Content-Type` en una respuesta HTTP?;;El tipo MIME del cuerpo de la respuesta (ej. `text/html`, `image/jpeg`).
¿Qué separa las cabeceras del cuerpo en una respuesta HTTP?;;Una línea en blanco.

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT01-Arquitecturas-Y-Tecnologias-De-Servidor/Peticion-HTTP|Petición HTTP]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT01-Arquitecturas-Y-Tecnologias-De-Servidor/Codigos-De-Estado-HTTP|Códigos de estado]]

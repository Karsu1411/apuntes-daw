---
tipo: apunte
ambito: daw/año-2/despliegue-aplicaciones-web/unidades/ut01-fundamentos-del-despliegue-de-aplicaciones-web
estado: activo
fecha: 2026-11-21
resumen: "GET pide, POST envía o crea, PUT sustituye, DELETE borra y OPTIONS pregunta; seguro = no cambia nada en el servidor; idempotente = repetirlo da lo mismo que una vez"
fuente: "Aula virtual de Despliegue (Ismael Pérez Roldán), UT1: apuntes «Arquitecturas web» y guía de repaso propia del 2026-10-26"
aliases: ["Métodos HTTP (Despliegue)"]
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

# Métodos HTTP

**Parte de:** [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/_MOC|UT01 — Fundamentos del despliegue de aplicaciones web]]

## Concepto

Cada petición lleva un **método**. **Seguro** significa que no cambia nada en el servidor; **idempotente**, que repetirlo diez veces da el mismo resultado que una. Un proxy puede reintentar un GET que falla, nunca un POST (podría duplicar una compra). OPTIONS lo usa el navegador antes de una petición **CORS**; el error `blocked by CORS policy` se arregla con cabeceras **en el servidor**, no en el cliente.

## Sintaxis

| Método | Para qué | Seguro | Idempotente |
|---|---|---|---|
| GET | Pedir algo | Sí | Sí |
| POST | Enviar datos o crear algo | No | No |
| PUT | Sustituir un recurso entero | No | Sí |
| DELETE | Borrar | No | Sí |
| OPTIONS | Preguntar qué métodos se permiten | Sí | Sí |

## Ejemplo mínimo

```bash
curl -i -X OPTIONS http://localhost/
curl -i -X DELETE http://localhost/index.html
```
Cómo verificarlo: Apache responde a OPTIONS con la cabecera `Allow` y rechaza el DELETE (405).

## Errores encontrados

- ⚠️ Creer que DELETE no es idempotente: borrar algo ya borrado deja el mismo estado.
- Intentar arreglar CORS desde el JavaScript del cliente.

## Cuándo usarlo frente a alternativas

- GET para leer; POST para crear; PUT y DELETE en APIs REST.

## Preguntas de repaso
Diferencia entre GET y POST en seguridad e idempotencia;;GET es seguro e idempotente; POST ninguna de las dos, por eso un proxy no reintenta un POST.

## Relacionado
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/Codigos-De-Estado|Códigos de estado]]
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/Cabeceras-HTTP|Cabeceras HTTP]]

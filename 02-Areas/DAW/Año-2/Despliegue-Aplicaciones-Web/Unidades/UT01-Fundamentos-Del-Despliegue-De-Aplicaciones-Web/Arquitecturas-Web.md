---
tipo: apunte
ambito: daw/año-2/despliegue-aplicaciones-web/unidades/ut01-fundamentos-del-despliegue-de-aplicaciones-web
estado: activo
fecha: 2026-11-21
resumen: "Monolito, N capas (la del módulo: cliente, servidor web, servidor de aplicaciones y base de datos), microservicios, serverless y JAMstack; ninguna es la correcta, cada una es un compromiso"
fuente: "Aula virtual de Despliegue (Ismael Pérez Roldán), UT1: apuntes «Arquitecturas web» y guía de repaso propia del 2026-10-26"
aliases: ["Monolito y microservicios"]
autoria: ia
revisado_ia:
tags: [formato/concepto, tema/despliegue, flashcards/despliegue]
cssclasses: [karsu, karsu-tipo-apunte, karsu-formato-concepto, karsu-naturaleza-infra]
---

> [!info]- Guía: Apunte
> Conocimiento que viene de una **fuente externa**: clase, libro, vídeo, curso...
> **formato/:** se elige al crear. `clase` añade *Apuntes originales de clase* y el aviso *Ampliado*.
> En DAW se añaden las secciones de la naturaleza del módulo (código, infra, visual...).
> **fuente:** autor, título o enlace.
> **resumen:** la idea principal en una línea.
> Secciones opcionales: comando **Insertar bloque**.

# Arquitecturas web

**Parte de:** [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/_MOC|UT01 — Fundamentos del despliegue de aplicaciones web]]

## Concepto

No hay una arquitectura correcta: cada una es un **compromiso** (*trade-off*) entre simplicidad, escalado y coste. La del módulo es **N capas**: cliente → servidor web → servidor de aplicaciones → base de datos.

## Sintaxis

| Modelo | Cómo reconocerlo | Cuándo sí | Cuándo no |
|---|---|---|---|
| Monolito | Un solo proceso con todo (Django, Rails, Laravel) | Equipo pequeño, proyecto que empieza | Partes que escalan muy distinto |
| N capas | Procesos separados: web, aplicación y datos | Separar responsabilidades; va a crecer | Aplicación muy simple |
| Microservicios | Muchos servicios independientes con API Gateway | Equipos grandes, escalar por partes | Equipo pequeño; negocio que cambia mucho |
| Serverless (FaaS) | Funciones ante un evento (AWS Lambda) | Tareas puntuales, picos irregulares | Estado o conexiones permanentes |
| JAMstack | HTML generado + APIs (Next.js, Astro, Hugo) | Blogs, documentación | Contenido muy dinámico por usuario |

## Ejemplo mínimo

El entorno de DWES (`~/dev/daw/entorno-servidor`) es N capas: contenedor `web` (Apache + PHP) y contenedor `db` (MariaDB), unidos por la red de Compose.

Cómo verificarlo: `docker compose ps` muestra un servicio por capa.

## Errores encontrados

- Elegir microservicios "porque es lo moderno" con un equipo de dos personas.

## Cuándo usarlo frente a alternativas

- Monolito o N capas para casi todo lo del curso; microservicios solo con equipos y escalado que lo justifiquen.

## Preguntas de repaso
¿Qué arquitectura usa el módulo y cuándo no conviene microservicios?;;N capas. Microservicios no convienen con un equipo pequeño o un negocio que cambia mucho.

## Relacionado
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/Partes-De-Una-Aplicacion-Web|Partes de una aplicación web]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT01-Arquitecturas-Y-Tecnologias-De-Servidor/Arquitectura-De-Tres-Capas|Tres capas (DWES)]]

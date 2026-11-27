---
tipo: apunte
ambito: daw/año-2/despliegue-aplicaciones-web/unidades/ut01-fundamentos-del-despliegue-de-aplicaciones-web
estado: activo
fecha: 2026-11-21
resumen: "Desplegar es poner una aplicación a funcionar en un servidor para que se pueda usar desde internet; el problema de fondo es \"en mi ordenador funciona\"; antes hay que conocer runtime, dependencias, recursos, puertos y variables"
fuente: "Aula virtual de Despliegue (Ismael Pérez Roldán), UT1: apuntes «Arquitecturas web» y guía de repaso propia del 2026-10-26"
aliases: ["Despliegue (concepto)"]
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

# Qué es desplegar

**Parte de:** [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/_MOC|UT01 — Fundamentos del despliegue de aplicaciones web]]

## Concepto

**Desplegar** es poner una aplicación a funcionar en un servidor para que se pueda usar desde internet. El problema de fondo es el "**en mi ordenador funciona**": en el servidor cambian el sistema, las versiones, las variables y los permisos. Git (el código y su historial) y Docker (la aplicación empaquetada con todo lo que necesita) son las dos herramientas de la UT1 para resolverlo.

## Sintaxis

Antes de desplegar hay que conocer:

| Requisito | Pregunta |
|---|---|
| Runtime | ¿Qué lenguaje y qué versión? (Node 22, PHP 8.0) |
| Dependencias | ¿Qué librerías? (`package.json`, `requirements.txt`) |
| Recursos | ¿Cuánta CPU, RAM y disco? |
| Puertos | ¿En cuál escucha? |
| Variables de entorno | ¿Qué configuración y qué secretos? |
| Desarrollo frente a producción | ¿Qué cambia entre los dos? |

## Ejemplo mínimo

```text
Código ──git push──▶ repositorio ──▶ servidor: docker compose up -d
                                    (imagen con runtime + dependencias, variables en .env)
```
Cómo verificarlo: la misma imagen arranca igual en el portátil y en el servidor.

## Errores encontrados

- Desplegar copiando a mano la carpeta del portátil (con `node_modules` y el `.env` de desarrollo).

## Cuándo usarlo frente a alternativas

- Siempre que la aplicación salga del equipo de desarrollo; en el módulo, con contenedores.

## Preguntas de repaso
¿Qué es desplegar una aplicación web?;;Ponerla a funcionar en un servidor para que se pueda usar desde internet.

## Relacionado
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/Partes-De-Una-Aplicacion-Web|Partes de una aplicación web]]
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/Imagenes-Y-Contenedores|Imágenes y contenedores]]

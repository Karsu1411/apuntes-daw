---
tipo: apunte
ambito: daw/año-2/despliegue-aplicaciones-web/unidades/ut01-fundamentos-del-despliegue-de-aplicaciones-web
estado: activo
fecha: 2026-11-21
resumen: "Punto de entrada, código fuente frente a generado, assets estáticos, dependencias y lockfile (se sube; node_modules no), .env (nunca se sube) y .env.example (sí), build frente a start, migraciones y tests"
fuente: "Aula virtual de Despliegue (Ismael Pérez Roldán), UT1: apuntes «Arquitecturas web» y guía de repaso propia del 2026-10-26"
aliases: ["Estructura de una app (Despliegue)"]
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

# Partes de una aplicación web

**Parte de:** [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/_MOC|UT01 — Fundamentos del despliegue de aplicaciones web]]

## Concepto

Para desplegar hay que saber qué es cada pieza del proyecto y qué se sube al repositorio. Regla: se sube lo necesario para **reconstruir**; no se sube lo **generado** ni los **secretos**.

## Sintaxis

| Pieza | Ejemplo | ¿Se sube? |
|---|---|---|
| Punto de entrada | `index.js`, `app.py` | Sí |
| Código generado | `dist/`, `build/` | No |
| Assets estáticos | `public/` (los sirve el servidor web) | Sí |
| Dependencias | `package.json` (`devDependencies` no van a producción) | Sí |
| Lockfile | `package-lock.json` | **Sí** |
| Librerías instaladas | `node_modules/` | No |
| Secretos | `.env` | **Nunca** |
| Plantilla de variables | `.env.example` (claves vacías) | Sí |
| Migraciones | Cambios numerados de la BD | Sí |
| Tests | Unitarios e integración | Sí |

**Build** prepara (compila, empaqueta); **start** arranca.

## Ejemplo mínimo

```text
# .gitignore
node_modules/
.env
dist/
*.log
```
Cómo verificarlo: `git status --ignored` lista `.env` y `node_modules` como ignorados.

## Errores encontrados

- No subir el lockfile: cada instalación puede traer versiones distintas.
- Subir `.env` (ver [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/Seguridad-En-Git|seguridad en Git]]).

## Cuándo usarlo frente a alternativas

- Revisarlo antes del primer commit de cualquier proyecto.

## Preguntas de repaso
¿Qué se sube a Git y qué no en una aplicación Node?;;Sí: código, `package.json`, `package-lock.json` y `.env.example`. No: `.env`, `node_modules` ni lo generado.

## Relacionado
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/Gitignore|.gitignore]]
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/Que-Es-Desplegar|Qué es desplegar]]

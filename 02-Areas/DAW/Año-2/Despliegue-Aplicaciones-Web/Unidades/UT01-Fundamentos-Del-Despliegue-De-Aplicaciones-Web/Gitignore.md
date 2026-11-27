---
tipo: apunte
ambito: daw/año-2/despliegue-aplicaciones-web/unidades/ut01-fundamentos-del-despliegue-de-aplicaciones-web
estado: activo
fecha: 2026-11-21
resumen: ".gitignore lista lo que Git no debe seguir (.env, node_modules); mejor desde el primer commit, porque añadir después un fichero ya subido no lo saca: hace falta git rm --cached y sigue en los commits antiguos"
fuente: "Aula virtual de Despliegue (Ismael Pérez Roldán), UT1: apuntes «Fundamentos del control de versiones con Git» y guía de repaso propia del 2026-10-26"
aliases: ["gitignore"]
autoria: ia
revisado_ia:
tags: [formato/concepto, tema/git, flashcards/despliegue]
cssclasses: [karsu, karsu-tipo-apunte, karsu-formato-concepto, karsu-naturaleza-infra]
---

> [!info]- Guía: Apunte
> Conocimiento que viene de una **fuente externa**: clase, libro, vídeo, curso...
> **formato/:** se elige al crear. `clase` añade *Apuntes originales de clase* y el aviso *Ampliado*.
> En DAW se añaden las secciones de la naturaleza del módulo (código, infra, visual...).
> **fuente:** autor, título o enlace.
> **resumen:** la idea principal en una línea.
> Secciones opcionales: comando **Insertar bloque**.

# .gitignore

**Parte de:** [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/_MOC|UT01 — Fundamentos del despliegue de aplicaciones web]]

## Concepto

`.gitignore` lista los ficheros y carpetas que Git **no debe seguir**: secretos (`.env`), dependencias instaladas (`node_modules`), lo generado y los logs. Mejor desde el **primer commit**: si un fichero ya se subió, añadirlo después al `.gitignore` **no lo saca**; hace falta `git rm --cached fichero`, y aun así **sigue en los commits antiguos**.

## Sintaxis

```text
.env
node_modules/
dist/
*.log
```
```bash
git rm --cached .env      # dejar de seguirlo (el fichero se queda en disco)
git status --ignored      # ver lo ignorado
```

## Ejemplo mínimo

```bash
cd /tmp/prueba-git && echo "CLAVE=123" > .env && git add .env && git commit -qm "Error: sube el .env"
echo ".env" > .gitignore && git status --short
git rm -q --cached .env && git add .gitignore && git commit -qm "Deja de seguir .env"
git log --oneline -- .env
```
Cómo verificarlo: el `.env` sigue apareciendo en el primer commit del historial: hay que **rotar** la clave.

## Errores encontrados

- ⚠️ Creer que el `.gitignore` borra lo que ya se subió.

## Cuándo usarlo frente a alternativas

- Crear el `.gitignore` antes del primer `git add .`.

## Preguntas de repaso
¿Basta con añadir al `.gitignore` un fichero que ya se había subido?;;No: hay que hacer `git rm --cached fichero`, y aun así sigue en los commits antiguos.

## Relacionado
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/Seguridad-En-Git|Seguridad en Git]]
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/Partes-De-Una-Aplicacion-Web|Partes de una aplicación web]]

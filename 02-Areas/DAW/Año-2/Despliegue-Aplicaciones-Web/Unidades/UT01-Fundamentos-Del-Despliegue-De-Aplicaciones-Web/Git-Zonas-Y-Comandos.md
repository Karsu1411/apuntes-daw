---
tipo: apunte
ambito: daw/año-2/despliegue-aplicaciones-web/unidades/ut01-fundamentos-del-despliegue-de-aplicaciones-web
estado: activo
fecha: 2026-11-21
resumen: "Directorio de trabajo → git add → staging → git commit → historial; status, diff, log, restore y commit --amend (solo antes del push); Git es distribuido, GitHub solo aloja"
fuente: "Aula virtual de Despliegue (Ismael Pérez Roldán), UT1: apuntes «Fundamentos del control de versiones con Git» y guía de repaso propia del 2026-10-26"
aliases: ["git add y commit"]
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

# Git: zonas y comandos básicos

**Parte de:** [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/_MOC|UT01 — Fundamentos del despliegue de aplicaciones web]]

## Concepto

**Git** guarda el historial de un proyecto; es **distribuido** (cada copia tiene el historial completo) y lo creó Linus Torvalds en 2005. **GitHub no es Git**: aloja repositorios y añade issues y Pull Requests (alternativas: GitLab, Bitbucket, Gitea, Forgejo, Codeberg). El historial vive en la carpeta `.git`, que no se toca a mano. Los cambios pasan por **tres zonas**.

## Sintaxis

| Zona | Qué es | Paso a la siguiente |
|---|---|---|
| Directorio de trabajo | Los ficheros que editas | `git add` |
| Staging | Lo elegido para el próximo commit | `git commit` |
| Repositorio | Los commits confirmados | — |

```bash
git init
git status                    # untracked = Git lo ve pero no lo sigue
git add fichero               # git add . = todo
git diff / git diff --staged  # sin preparar / preparado
git commit -m "Corrige el cálculo del total del carrito"
git log --oneline
git restore fichero           # descartar cambios (no se recuperan)
git restore --staged fichero  # sacar del staging sin perder el cambio
git commit --amend -m "..."   # corregir el último commit (solo antes del push)
```

## Ejemplo mínimo

```bash
mkdir -p /tmp/prueba-git && cd /tmp/prueba-git && git init -q
echo "hola" > a.txt && git add a.txt && git commit -qm "Primer commit"
echo "adiós" >> a.txt && git status --short && git diff --stat
```
Cómo verificarlo: `M a.txt` (modificado sin preparar) y una línea añadida en el diff.

## Errores encontrados

- `git commit --amend` después de un `push`: reescribe un commit que otros ya tienen.
- Mensajes como "cambios": el mensaje dice qué cambia y por qué.

## Cuándo usarlo frente a alternativas

- Commits pequeños y frecuentes, cada uno con un cambio con sentido.

## Preguntas de repaso
¿Cuáles son las tres zonas de Git y cómo se pasa entre ellas?;;Directorio de trabajo → `git add` → staging → `git commit` → repositorio (historial).
¿Es lo mismo Git que GitHub?;;No: Git es el sistema de control de versiones; GitHub es un servicio que aloja repositorios y añade issues y Pull Requests.

## Relacionado
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/Ramas-Y-Merge|Ramas y merge]]
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/Repositorios-Remotos|Repositorios remotos]]

---
tipo: apunte
ambito: daw/año-2/despliegue-aplicaciones-web/unidades/ut01-fundamentos-del-despliegue-de-aplicaciones-web
estado: activo
fecha: 2026-11-21
resumen: "clone, remote add origin, push -u (vincula), fetch descarga sin mezclar y pull = fetch + merge; origin es un apodo y origin/main la copia local del remoto; clave SSH pública a GitHub, la privada nunca sale"
fuente: "Aula virtual de Despliegue (Ismael Pérez Roldán), UT1: apuntes «Fundamentos del control de versiones con Git» y guía de repaso propia del 2026-10-26"
aliases: ["git push y pull"]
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

# Repositorios remotos

**Parte de:** [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/_MOC|UT01 — Fundamentos del despliegue de aplicaciones web]]

## Concepto

Un **remoto** es otra copia del repositorio (en GitHub). `origin` es solo un **apodo**; `origin/main` es la copia local de cómo estaba `main` en el remoto en el último `fetch`. **`fetch`** descarga **sin mezclar**; **`pull`** = `fetch` + `merge`. Costumbre: `pull` antes de empezar y antes de `push`. Con **SSH**, la clave **pública** (el candado) se da a GitHub y la **privada** (la llave) nunca sale del equipo.

## Sintaxis

```bash
git clone git@github.com:usuario/proyecto.git
git remote add origin git@github.com:usuario/proyecto.git
git push -u origin main     # -u vincula: luego basta "git push"
git fetch origin            # descarga SIN mezclar
git pull origin main        # descarga Y mezcla
ssh-keygen -t ed25519 -C "correo"   # ~/.ssh/id_ed25519.pub es la pública
```

## Ejemplo mínimo

```bash
git -C ~/Documentos/'Obsidian Vault' remote -v
git -C ~/Documentos/'Obsidian Vault' status -sb | head -1
```
Cómo verificarlo: el vault tiene `origin` por HTTPS; `## master...origin/master` sin "ahead" indica que todo está subido.

## Errores encontrados

- `push` sin `pull` previo: rechazado si el remoto tiene commits nuevos.
- Compartir la clave privada o subirla al repositorio.

## Cuándo usarlo frente a alternativas

- `fetch` para mirar qué hay sin tocar tu rama; `pull` para traerlo.

## Preguntas de repaso
Diferencia entre `git fetch` y `git pull`;;`fetch` descarga sin mezclar; `pull` es `fetch` + `merge`.
Clave SSH pública y privada: ¿cuál se da a GitHub?;;La pública (el candado); la privada (la llave) nunca sale del equipo.

## Relacionado
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/Git-Zonas-Y-Comandos|Zonas y comandos]]
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/Seguridad-En-Git|Seguridad en Git]]

---
tipo: apunte
ambito: daw/año-2/despliegue-aplicaciones-web/unidades/ut01-fundamentos-del-despliegue-de-aplicaciones-web
estado: activo
fecha: 2026-11-21
resumen: "Una rama es un puntero móvil a un commit; git switch -c crea y cambia; para fusionar, colocarse en la rama que recibe y git merge; un conflicto se resuelve editando y quitando las marcas; merge conserva la historia, rebase la reescribe"
fuente: "Aula virtual de Despliegue (Ismael Pérez Roldán), UT1: apuntes «Fundamentos del control de versiones con Git» y guía de repaso propia del 2026-10-26"
aliases: ["git branch y merge"]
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

# Ramas, merge y conflictos

**Parte de:** [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/_MOC|UT01 — Fundamentos del despliegue de aplicaciones web]]

## Concepto

Una **rama** es un puntero móvil a un commit; la principal es `main`. Para **fusionar**, primero te colocas en la rama que **recibe** y luego `merge`. Un **conflicto** ocurre cuando las dos ramas cambiaron la misma parte: se edita el fichero, se quitan las marcas `<<<<<<<`, `=======` y `>>>>>>>`, y luego `git add` + `git commit`. **merge** conserva la historia real; **rebase** la reescribe en línea recta.

## Sintaxis

```bash
git switch -c nueva      # crear y cambiar (= git checkout -b nueva)
git switch main          # 1) colocarse en la rama que RECIBE
git merge nueva          # 2) fusionar
git branch -d nueva      # borrar la rama ya fusionada
```

## Ejemplo mínimo

```bash
cd /tmp/prueba-git && git switch -qc titulo
echo "Título: Mi web" > README.md && git add README.md && git commit -qm "Título en la rama"
git switch -q main && echo "Título: Otra" > README.md && git add README.md && git commit -qm "Título en main"
git merge titulo; git status --short
```
Cómo verificarlo: `CONFLICT (add/add)` y `AA README.md`; se edita, `git add README.md` y `git commit`.

## Errores encontrados

- `git merge` estando en la rama equivocada (se fusiona al revés).
- ⚠️ `rebase` en una rama que otros ya han descargado.

## Cuándo usarlo frente a alternativas

- Una rama por cambio; `merge` en ramas compartidas; `rebase` solo en ramas locales propias.

## Preguntas de repaso
Diferencia entre `merge` y `rebase`;;`merge` conserva la historia real; `rebase` la reescribe en línea recta. Nunca rebase en una rama que otros ya han descargado.

## Relacionado
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/Git-Zonas-Y-Comandos|Zonas y comandos]]
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/Repositorios-Remotos|Repositorios remotos]]

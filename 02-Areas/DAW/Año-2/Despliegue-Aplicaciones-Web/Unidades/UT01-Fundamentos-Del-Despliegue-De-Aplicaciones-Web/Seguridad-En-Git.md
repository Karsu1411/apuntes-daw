---
tipo: apunte
ambito: daw/año-2/despliegue-aplicaciones-web/unidades/ut01-fundamentos-del-despliegue-de-aplicaciones-web
estado: activo
fecha: 2026-11-21
resumen: "Si se sube una contraseña o clave, lo primero es rotarla (borrarla en otro commit no sirve); rama protegida, Pull Request (de GitHub, no de Git) y roles con el permiso mínimo (RA6 CE f)"
fuente: "Aula virtual de Despliegue (Ismael Pérez Roldán), UT1: apuntes «Fundamentos del control de versiones con Git» y guía de repaso propia del 2026-10-26"
aliases: ["Secretos en Git"]
autoria: ia
revisado_ia:
tags: [formato/concepto, tema/git, tema/seguridad, flashcards/despliegue]
cssclasses: [karsu, karsu-tipo-apunte, karsu-formato-concepto, karsu-naturaleza-infra]
---

> [!info]- Guía: Apunte
> Conocimiento que viene de una **fuente externa**: clase, libro, vídeo, curso...
> **formato/:** se elige al crear. `clase` añade *Apuntes originales de clase* y el aviso *Ampliado*.
> En DAW se añaden las secciones de la naturaleza del módulo (código, infra, visual...).
> **fuente:** autor, título o enlace.
> **resumen:** la idea principal en una línea.
> Secciones opcionales: comando **Insertar bloque**.

# Seguridad en Git

**Parte de:** [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/_MOC|UT01 — Fundamentos del despliegue de aplicaciones web]]

## Concepto

Seguridad de la información y del código en el control de versiones (RA6, CE f). ⚠️ Si se sube una contraseña o clave, lo **primero es rotarla** (anularla y crear otra): borrarla en otro commit no sirve, porque sigue en el historial. Además: **rama protegida** (impide el push directo a `main`), **Pull Request** (función de GitHub, **no un comando de Git**: otra persona revisa antes de fusionar) y **roles** con el permiso mínimo (lector, colaborador, mantenedor, administrador).

## Sintaxis

| Medida | Qué evita |
|---|---|
| Rotar el secreto subido | Que la clave filtrada siga sirviendo |
| `.gitignore` con `.env` desde el principio | Subir secretos |
| Rama protegida | Cambios en `main` sin revisión |
| Pull Request | Fusionar sin que nadie revise |
| Permiso mínimo | Que una cuenta comprometida lo pueda todo |

## Ejemplo mínimo

Una clave de API subida por error en un commit: 1) revocarla en el servicio y crear otra; 2) ponerla en `.env` (ignorado); 3) `git rm --cached` y commit; 4) si el repositorio es público, considerar reescribir el historial.

Cómo verificarlo: la clave vieja ya no funciona en el servicio.

## Errores encontrados

- ⚠️ Borrar la clave en un commit nuevo y darlo por resuelto.
- Dar permiso de administrador a todos los colaboradores.

## Cuándo usarlo frente a alternativas

- Siempre en repositorios compartidos; rama protegida y PR en cuanto trabaja más de una persona.

## Preguntas de repaso
¿Qué hay que hacer primero si se sube una contraseña a un repositorio?;;Rotarla (anularla y crear otra): borrarla en un commit nuevo no sirve, sigue en el historial.
¿Es Pull Request un comando de Git?;;No, es una función de GitHub (o GitLab...): una petición para fusionar una rama que otra persona revisa antes.

## Relacionado
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/Gitignore|.gitignore]]
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/Repositorios-Remotos|Repositorios remotos]]
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/Software-Libre|Software libre]]

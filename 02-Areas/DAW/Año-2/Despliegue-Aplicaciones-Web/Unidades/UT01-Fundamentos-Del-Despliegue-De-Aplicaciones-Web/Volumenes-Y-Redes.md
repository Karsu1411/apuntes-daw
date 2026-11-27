---
tipo: apunte
ambito: daw/año-2/despliegue-aplicaciones-web/unidades/ut01-fundamentos-del-despliegue-de-aplicaciones-web
estado: activo
fecha: 2026-11-21
resumen: "Los datos sobreviven en volúmenes (con nombre, anónimo o bind mount); borrar un contenedor no es grave, borrar un volumen es borrar la base de datos; dos contenedores solo se ven en la misma red y se encuentran por nombre"
fuente: "Aula virtual de Despliegue (Ismael Pérez Roldán), UT1: apuntes «Fundamentos del uso de contenedores», guía de repaso propia del 2026-10-26 y clase del 2026-10-05"
aliases: ["Volúmenes Docker"]
autoria: ia
revisado_ia:
tags: [formato/concepto, tema/docker, flashcards/despliegue]
cssclasses: [karsu, karsu-tipo-apunte, karsu-formato-concepto, karsu-naturaleza-infra]
---

> [!info]- Guía: Apunte
> Conocimiento que viene de una **fuente externa**: clase, libro, vídeo, curso...
> **formato/:** se elige al crear. `clase` añade *Apuntes originales de clase* y el aviso *Ampliado*.
> En DAW se añaden las secciones de la naturaleza del módulo (código, infra, visual...).
> **fuente:** autor, título o enlace.
> **resumen:** la idea principal en una línea.
> Secciones opcionales: comando **Insertar bloque**.

# Volúmenes y redes en Docker

**Parte de:** [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/_MOC|UT01 — Fundamentos del despliegue de aplicaciones web]]

## Concepto

Un contenedor es efímero: lo que escribe dentro se pierde al borrarlo. Los datos sobreviven en **volúmenes**: **con nombre** (recomendado), **anónimo** o **bind mount** (una carpeta concreta del equipo, para el código en desarrollo). ⚠️ Borrar un contenedor no es grave; **borrar un volumen es borrar la base de datos**. **Redes:** dos contenedores solo se ven si están en la misma red, y se encuentran **por nombre** (`db`, no `localhost`).

## Sintaxis

```bash
docker volume create datos
docker volume ls | inspect datos | rm datos
docker run -d -v datos:/var/lib/postgresql/data postgres:16   # con nombre
docker run -d -v "$PWD":/app node:22-alpine                    # bind mount
docker network create red
docker run -d --network red --name db postgres:16
```

## Ejemplo mínimo

En el entorno de DWES, PHP se conecta a la base de datos con el host `db` (el nombre del servicio), no `localhost`; los datos están en el volumen `datos`.

Cómo verificarlo: `docker compose down` y `up -d`: los datos siguen; `down -v` los borra.

## Errores encontrados

- `localhost` desde un contenedor para llegar a otro: es el propio contenedor.
- `docker compose down -v` o `docker volume rm` sin pensar: se pierde la base de datos.

## Cuándo usarlo frente a alternativas

- Volumen con nombre para datos; bind mount para el código en desarrollo; una red propia (o la de Compose) para los servicios.

## Preguntas de repaso
¿Cómo se evita perder los datos de una base de datos en Docker?;;Montando un volumen con nombre (`-v nombre:ruta`). Borrar el contenedor no los borra; borrar el volumen, sí.
¿Cómo se comunican dos contenedores?;;Estando en la misma red; se encuentran por el nombre del contenedor o servicio (`db`), no por `localhost`.

## Relacionado
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/Comandos-Docker|Comandos de Docker]]
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/Docker-Compose|Docker Compose]]

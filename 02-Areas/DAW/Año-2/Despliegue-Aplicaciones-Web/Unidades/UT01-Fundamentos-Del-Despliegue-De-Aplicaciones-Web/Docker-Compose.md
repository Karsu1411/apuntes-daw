---
tipo: apunte
ambito: daw/año-2/despliegue-aplicaciones-web/unidades/ut01-fundamentos-del-despliegue-de-aplicaciones-web
estado: activo
fecha: 2026-11-21
resumen: "docker-compose.yml describe varios servicios (build o image, ports, volumes, environment con ${VAR} del .env) y los levanta con un comando; crea la red sola; down conserva los volúmenes y down -v los borra; depends_on no espera a que esté listo"
fuente: "Aula virtual de Despliegue (Ismael Pérez Roldán), UT1: apuntes «Fundamentos del uso de contenedores», guía de repaso propia del 2026-10-26 y clase del 2026-10-05"
aliases: ["docker compose (Despliegue)"]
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

# Docker Compose

**Parte de:** [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/_MOC|UT01 — Fundamentos del despliegue de aplicaciones web]]

## Concepto

**Docker Compose** describe varios servicios en un fichero y los levanta con un comando. Crea la **red** sola y los servicios se encuentran **por nombre**. `build:` construye con el Dockerfile; `image:` usa una imagen hecha. Lee las variables de `.env` (`${DB_PASSWORD}`). ⚠️ `depends_on` solo **ordena el arranque**: **no espera** a que la base de datos acepte conexiones.

## Sintaxis

```yaml
services:
  app:
    build: .
    ports: ["3000:3000"]
    environment:
      DB_HOST: db
      DB_PASSWORD: ${DB_PASSWORD}
    depends_on: [db]
  db:
    image: postgres:16
    environment:
      POSTGRES_PASSWORD: ${DB_PASSWORD}
    volumes: ["datos:/var/lib/postgresql/data"]
volumes:
  datos:
```
```bash
docker compose up -d          # levantar
docker compose down           # parar y borrar contenedores y red (CONSERVA volúmenes)
docker compose down -v        # ... y borra los volúmenes
docker compose logs -f
docker compose up -d --build  # reconstruir tras cambiar el código
```

## Ejemplo mínimo

El entorno de DWES es exactamente esto: `web` (Apache + PHP), `db` (MariaDB) y `phpmyadmin`, con el volumen `datos` y `DB_HOST: db`.

Cómo verificarlo: `docker compose ps` en `~/dev/daw/entorno-servidor` muestra los tres servicios.

## Errores encontrados

- ⚠️ Confiar en `depends_on` para que la base de datos esté lista (hace falta `healthcheck` o reintentos).
- `down -v` creyendo que es solo parar.
- Clave `version:` y el nombre `docker-compose.yml` (material): Compose v2 ya no necesita `version:` y lee también `compose.yaml`.

## Cuándo usarlo frente a alternativas

- En cuanto hay más de un contenedor; siempre con versiones fijadas y secretos en `.env`.

## Preguntas de repaso
¿Qué hace `depends_on` y qué no hace?;;Arranca antes el servicio del que depende; no espera a que esté listo para aceptar conexiones.
Diferencia entre `docker compose down` y `docker compose down -v`;;`down` borra contenedores y red pero conserva los volúmenes; `down -v` borra también los volúmenes (los datos).

## Relacionado
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/Dockerfile|Dockerfile]]
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/Volumenes-Y-Redes|Volúmenes y redes]]

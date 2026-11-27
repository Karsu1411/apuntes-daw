---
tipo: apunte
ambito: daw/año-2/despliegue-aplicaciones-web/unidades/ut01-fundamentos-del-despliegue-de-aplicaciones-web
estado: activo
fecha: 2026-11-21
resumen: "docker run con -d, -e, -p HOST:CONTENEDOR, -v y --name; ps y ps -a, stop (conserva) frente a rm (borra), logs -f, exec -it para entrar"
fuente: "Aula virtual de Despliegue (Ismael Pérez Roldán), UT1: apuntes «Fundamentos del uso de contenedores», guía de repaso propia del 2026-10-26 y clase del 2026-10-05"
aliases: ["docker run (Despliegue)"]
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

# Comandos de Docker

**Parte de:** [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/_MOC|UT01 — Fundamentos del despliegue de aplicaciones web]]

## Concepto

El ciclo de vida de un contenedor con la línea de comandos: crear y arrancar (`run`), ver (`ps`), parar (`stop`, conserva sus datos) o borrar (`rm`, tiene que estar parado o con `-f`), leer sus registros (`logs`) y ejecutar algo dentro (`exec`). En `-p HOST:CONTENEDOR`, la **izquierda es tu equipo** y la derecha el contenedor.

## Sintaxis

```bash
docker run -d -e POSTGRES_PASSWORD=password -p 5432:5432 \
  -v datos_postgres:/var/lib/postgresql/data --name db postgres:16
docker ps / docker ps -a        # en marcha / todos
docker stop db / docker start db
docker logs -f db
docker exec -it db psql -U postgres   # -i entrada abierta, -t terminal
docker rm db / docker rm -f db
```

| Flag | Qué hace |
|---|---|
| `-d` | Segundo plano |
| `-e` | Variable de entorno |
| `-p HOST:CONTENEDOR` | Publica un puerto |
| `-v nombre:ruta` | Volumen |
| `--name` | Nombre |
| `--network` | Red |

## Ejemplo mínimo

```bash
docker run -d --name web -p 8080:80 httpd:2.4
curl -s http://localhost:8080 | head -1
docker logs web | tail -2
docker rm -f web
```
Cómo verificarlo: `<html><body><h1>It works!</h1>` y los registros de Apache.

## Errores encontrados

- `-p 80:8080` al revés: publica el 80 del equipo hacia el 8080 del contenedor, donde no escucha nadie.
- `docker rm` de un contenedor en marcha sin `-f`: error.

## Cuándo usarlo frente a alternativas

- `docker` para probar un contenedor suelto; [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/Docker-Compose|Compose]] en cuanto hay más de uno.

## Preguntas de repaso
¿Qué hacen `-d`, `-e`, `-p 8080:80`, `-v datos:/ruta` y `--name` en `docker run`?;;Segundo plano; variable de entorno; puerto 8080 del equipo al 80 del contenedor; volumen; nombre del contenedor.
Diferencia entre `docker stop` y `docker rm`;;`stop` para el contenedor y conserva sus datos; `rm` lo borra (tiene que estar parado o con `-f`).

## Relacionado
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/Imagenes-Y-Contenedores|Imágenes y contenedores]]
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/Volumenes-Y-Redes|Volúmenes y redes]]

---
tipo: apunte
ambito: daw/año-2/despliegue-aplicaciones-web/unidades/ut01-fundamentos-del-despliegue-de-aplicaciones-web
estado: activo
fecha: 2026-11-21
resumen: "FROM (versión fijada), WORKDIR, COPY de las dependencias antes que el código (caché), RUN al construir, EXPOSE solo documenta, CMD al arrancar; .dockerignore excluye node_modules, .git y .env"
fuente: "Aula virtual de Despliegue (Ismael Pérez Roldán), UT1: apuntes «Fundamentos del uso de contenedores», guía de repaso propia del 2026-10-26 y clase del 2026-10-05"
aliases: ["Dockerfile (Despliegue)"]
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

# Dockerfile

**Parte de:** [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/_MOC|UT01 — Fundamentos del despliegue de aplicaciones web]]

## Concepto

Un **Dockerfile** son las instrucciones para construir una imagen propia, capa a capa. ⚠️ **`RUN`** se ejecuta **al construir**; **`CMD`**, **al arrancar** cada contenedor. **`EXPOSE` no publica** el puerto (solo lo documenta: sigue haciendo falta `-p`). Las dependencias se copian **antes** que el resto del código para que `npm install` solo se repita cuando cambian (caché de capas). **`.dockerignore`** excluye `node_modules`, `.git`, `.env` y los logs (lo más grave: un `.env` en una imagen pública).

## Sintaxis

```dockerfile
FROM node:22-alpine           # imagen base con versión fijada (siempre la primera)
WORKDIR /app
COPY package*.json ./         # primero SOLO las dependencias
RUN npm install --omit=dev    # al CONSTRUIR
COPY . .                      # el resto del código
EXPOSE 3000                   # solo documenta
CMD ["node", "index.js"]      # al ARRANCAR
```
```bash
docker build -t app:1.0 .     # el punto = contexto (carpeta actual)
docker run -d -p 3000:3000 --name app app:1.0
```

## Ejemplo mínimo

El `Dockerfile` de clase (05-10) y sus fallos:

```dockerfile
FROM node              # sin versión: latest
WORKDIR /var/app/
ADD . .                # antes de instalar: se pierde la caché
RUN npm install
CMD ["node","index.js"]
```
Cómo verificarlo: con la versión buena, cambia `index.js` y reconstruye: la capa de `npm install` sale `CACHED`.

## Errores encontrados

- `FROM node` sin etiqueta; `ADD . .` antes de `npm install`; `ADD` en vez de `COPY` (además descomprime y descarga, menos predecible); sin `.dockerignore`; sin `EXPOSE` (errores de mi Dockerfile de clase).
- `npm install --production` (material): obsoleto; hoy `--omit=dev` (o `npm ci --omit=dev` con lockfile).

## Cuándo usarlo frente a alternativas

- Dockerfile para la imagen de tu aplicación; las de base de datos, oficiales.

## Preguntas de repaso
Diferencia entre `RUN` y `CMD`;;`RUN` se ejecuta al construir la imagen; `CMD` cada vez que arranca un contenedor.
¿Por qué se copia `package.json` antes que el resto del código?;;Por la caché de capas: así `npm install` solo se repite cuando cambian las dependencias, no con cada cambio del código.

## Relacionado
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/Imagenes-Y-Contenedores|Imágenes y contenedores]]
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/Docker-Compose|Docker Compose]]
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Apache-En-Docker|Apache en Docker (UT02)]]

---
tipo: apunte
ambito: daw/año-2/despliegue-aplicaciones-web/unidades/ut01-fundamentos-del-despliegue-de-aplicaciones-web
estado: activo
fecha: 2026-11-21
resumen: "La imagen es la plantilla de solo lectura (molde) y el contenedor una copia en marcha (pastel); se construyen por capas con caché; Docker Hub y etiquetas (nunca latest en un proyecto real); Docker frente a Podman"
fuente: "Aula virtual de Despliegue (Ismael Pérez Roldán), UT1: apuntes «Fundamentos del uso de contenedores», guía de repaso propia del 2026-10-26 y clase del 2026-10-05"
aliases: ["Imagen y contenedor Docker"]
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

# Imágenes y contenedores

**Parte de:** [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/_MOC|UT01 — Fundamentos del despliegue de aplicaciones web]]

## Concepto

**Imagen** = plantilla de **solo lectura** (el molde, la clase); **contenedor** = una copia **en marcha** (cada pastel, el objeto). Borrar un contenedor no borra la imagen, pero para borrar una imagen no puede quedar ningún contenedor creado de ella, ni parado. Las imágenes se construyen **por capas**: si cambias algo, solo se reconstruyen las afectadas (caché). **Docker Hub** guarda imágenes; la **etiqueta** (*tag*) es la versión (`postgres:16`); sin etiqueta se usa `latest`. `alpine` = variante ligera. **Docker** es cliente-servidor con un demonio (`dockerd`) como root; **Podman** no tiene demonio y puede ir sin root, con los mismos comandos e imágenes compatibles (estándar OCI).

## Sintaxis

```bash
docker pull postgres:16     # descargar una imagen
docker images               # imágenes locales
docker rmi postgres:16      # borrar una imagen (sin contenedores de ella)
```

## Ejemplo mínimo

```bash
docker run --name a1 alpine echo hola
docker rmi alpine          # falla: hay un contenedor (parado) creado de ella
docker rm a1 && docker rmi alpine
```
Cómo verificarlo: el primer `rmi` da `conflict: unable to remove repository reference`.

## Errores encontrados

- ⚠️ `latest` en un proyecto real: puede cambiar de un día para otro y romper la aplicación; se fija la versión.
- Confundir imagen y contenedor.

## Cuándo usarlo frente a alternativas

- Imágenes oficiales con versión fijada (`postgres:16`, `node:22-alpine`); Podman si se quiere sin demonio ni root.

## Preguntas de repaso
Diferencia entre imagen y contenedor;;La imagen es la plantilla de solo lectura (molde, clase); el contenedor es una copia en marcha (objeto).
¿Por qué no se usa `latest` en un proyecto real?;;Porque puede cambiar de un día para otro y romper la aplicación; se fija la versión (`postgres:16`).

## Relacionado
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/Comandos-Docker|Comandos de Docker]]
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/Dockerfile|Dockerfile]]
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT01-Fundamentos-Del-Despliegue-De-Aplicaciones-Web/Contenedores-Frente-A-Maquinas-Virtuales|Contenedor frente a VM]]

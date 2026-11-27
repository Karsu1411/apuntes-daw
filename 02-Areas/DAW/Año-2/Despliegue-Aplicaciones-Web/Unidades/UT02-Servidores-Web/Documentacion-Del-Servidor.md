---
tipo: apunte
ambito: daw/año-2/despliegue-aplicaciones-web/unidades/ut02-servidores-web
estado: activo
fecha: 2026-11-20
resumen: "Se documenta lo específico del servidor (identificación, instalación, configuración cambiada y por qué, sitios, módulos, seguridad, logs, operación, pruebas, copias y registro de cambios), nunca los secretos"
fuente: "Aula virtual de Despliegue (Ismael Pérez Roldán), UT2: libro «Introducción a servidores web con Apache», cap. 10 «Documentación del servidor web»"
aliases: ["Documentar un servidor (Apache)"]
autoria: ia
revisado_ia:
tags: [formato/concepto, tema/despliegue, tema/seguridad, flashcards/despliegue]
cssclasses: [karsu, karsu-tipo-apunte, karsu-formato-concepto, karsu-naturaleza-infra]
---

> [!info]- Guía: Apunte
> Conocimiento que viene de una **fuente externa**: clase, libro, vídeo, curso...
> **formato/:** se elige al crear. `clase` añade *Apuntes originales de clase* y el aviso *Ampliado*.
> En DAW se añaden las secciones de la naturaleza del módulo (código, infra, visual...).
> **fuente:** autor, título o enlace.
> **resumen:** la idea principal en una línea.
> Secciones opcionales: comando **Insertar bloque**.

# Documentación del servidor web

**Parte de:** [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/_MOC|UT02 — Servidores web]]

## Concepto

Documentar no es copiar el manual de Apache: es dejar por escrito **lo específico de este servidor**, qué se instaló, qué se cambió respecto a lo de serie, **por qué** y cómo se opera. Prueba de calidad: alguien que no participó puede reconstruirlo y operarlo solo con el documento.

## Sintaxis

| Familia | Qué incluye |
|---|---|
| Identificación | Para qué sirve, aplicaciones, entorno, nombre y dirección, responsable, versión de Apache y del sistema o imagen |
| Instalación | Pasos exactos y versiones (`apt`; con Docker, `Dockerfile`, `compose` o el `docker run` completo) |
| Configuración modificada | Ficheros y directivas cambiados, cada uno con su motivo |
| Sitios virtuales y rutas | Dominios, carpeta de cada uno, logs y sitio por defecto |
| Módulos | Activos y para qué hace falta cada uno |
| Seguridad | Versiones de TLS, certificados (origen, caducidad, renovación), cabeceras, zonas protegidas y mecanismo, usuario de Apache y permisos |
| Logs y monitorización | Dónde, formato, conservación, rotación y qué se vigila |
| Operación diaria | Comprobar, recargar, reiniciar, renovar el certificado, diagnosticar un fallo |
| Pruebas | El plan y cómo ejecutarlo |
| Copias y recuperación | Qué, dónde, cada cuánto y cómo se restaura (probado) |
| Registro de cambios | Fecha, quién, qué y por qué |

## Ejemplo mínimo

Entrada del registro de cambios:

```text
2026-11-25 · tienda.conf · Options -Indexes en /var/www/tienda · evitar que se listen carpetas sin índice (descargas/)
```

Cómo verificarlo: cada cambio tiene fecha, fichero y motivo; ningún valor secreto aparece, solo dónde está y quién puede leerlo.

## Errores encontrados

- Escribir contraseñas, claves privadas o tokens: se documenta **dónde** se guardan y **quién** tiene acceso, no su contenido.
- Subir un secreto a Git y borrarlo en el siguiente commit: sigue en el historial.
- Documentar valores por defecto que no se tocaron: ruido; lo que importa es lo cambiado y su razón.
- En contenedores, usar `httpd:latest` sin anotarlo: se fija una versión (`httpd:2.4.x`) y se explica por qué.

## Cuándo usarlo frente a alternativas

- **Servidor en contenedor:** el `Dockerfile` y el `compose` ya documentan la instalación como código; hay que añadir lo que el código no cuenta: por qué esa etiqueta, qué monta cada volumen, qué puertos se publican y qué se pierde si se destruye el contenedor (debería ser nada importante).

## Preguntas de repaso
¿Cuál es la prueba de calidad de la documentación de un servidor?;;Que alguien que no participó pueda reconstruirlo y operarlo solo con ese documento.
¿Qué se documenta de un secreto (contraseña, clave privada)?;;Dónde se guarda y quién tiene acceso, nunca su contenido.
¿Qué hay que documentar de un servidor en contenedor además del `Dockerfile`?;;Por qué esa etiqueta de imagen, qué monta cada volumen, qué puertos publica y qué se pierde si se destruye el contenedor.

## Relacionado
- [[02-Areas/DAW/Año-2/Despliegue-Aplicaciones-Web/Unidades/UT02-Servidores-Web/Pruebas-De-Funcionamiento|Pruebas de funcionamiento]]
- UT09 — Documentación técnica

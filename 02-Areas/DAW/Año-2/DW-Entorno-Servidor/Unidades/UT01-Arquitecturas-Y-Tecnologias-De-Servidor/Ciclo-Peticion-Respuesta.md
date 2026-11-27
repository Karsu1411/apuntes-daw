---
tipo: apunte
ambito: daw/año-2/dw-entorno-servidor/unidades/ut01-arquitecturas-y-tecnologias-de-servidor
estado: activo
fecha: 2026-11-21
resumen: "Clic, petición al servidor, el servidor busca el archivo o ejecuta PHP, respuesta y renderizado; cada recurso enlazado (CSS, JS, imágenes) es una petición propia, así que una página son decenas de ciclos"
fuente: "Aula virtual de DWES (David Arroyo), U.T.1 Arquitecturas y tecnologías de servidor (RA1): presentaciones «El protocolo de las páginas web (HTTP)» y «Anatomía de la red», infografía de tres capas, guía de XAMPP y revisión de la prueba escrita de RA1"
aliases: ["Petición-respuesta (DWES)"]
autoria: ia
revisado_ia:
tags: [formato/concepto, tema/php, tema/redes, flashcards/dwes]
cssclasses: [karsu, karsu-tipo-apunte, karsu-formato-concepto, karsu-naturaleza-codigo]
---

> [!info]- Guía: Apunte
> Conocimiento que viene de una **fuente externa**: clase, libro, vídeo, curso...
> **formato/:** se elige al crear. `clase` añade *Apuntes originales de clase* y el aviso *Ampliado*.
> En DAW se añaden las secciones de la naturaleza del módulo (código, infra, visual...).
> **fuente:** autor, título o enlace.
> **resumen:** la idea principal en una línea.
> Secciones opcionales: comando **Insertar bloque**.

# Ciclo petición-respuesta

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT01-Arquitecturas-Y-Tecnologias-De-Servidor/_MOC|UT01 — Arquitecturas y tecnologías de servidor]]

## Concepto

Cargar una página es un ciclo: 1) **clic** (el `href` le dice al navegador que lance una petición); 2) **petición**: el navegador analiza la URL, abre conexión con el servidor y envía una línea de texto; 3) **el servidor procesa**: busca el archivo o ejecuta PHP y genera la respuesta; 4) **respuesta y renderizado**: el navegador construye el DOM y **pide cada recurso** que encuentra (CSS, JS, imágenes). Cada recurso es **una petición propia**: una web moderna son decenas de ciclos. Una URL se divide en **protocolo**, **servidor** y **documento**.

## Sintaxis

```text
http://data.pr4e.org/page1.htm
 │      │             └ documento
 │      └ servidor (host)
 └ protocolo
```

## Ejemplo mínimo

```http
GET /index.php HTTP/1.1
Host: localhost

HTTP/1.1 200 OK
Content-Type: text/html; charset=UTF-8

<!DOCTYPE html>...<link rel="stylesheet" href="estilo.css">...
```
El `<link>` del cuerpo provoca una segunda petición, `GET /estilo.css`, que vuelve con `Content-Type: text/css`.

## Errores encontrados

- **No saber por qué una página son decenas de peticiones** (pregunta sin contestar en la prueba escrita de RA1): cada recurso enlazado se pide aparte.

## Cuándo usarlo frente a alternativas

- Para diagnosticar: si falta un recurso, es una petición concreta que falló ([[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT01-Arquitecturas-Y-Tecnologias-De-Servidor/Pestana-Network|Network]]).

## Preguntas de repaso
¿Por qué cargar una página web moderna supone decenas de peticiones HTTP?;;Porque cada recurso enlazado (imágenes, CSS, scripts) se pide con su propia petición.

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT01-Arquitecturas-Y-Tecnologias-De-Servidor/Peticion-HTTP|Petición HTTP]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT01-Arquitecturas-Y-Tecnologias-De-Servidor/Respuesta-HTTP|Respuesta HTTP]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT01-Arquitecturas-Y-Tecnologias-De-Servidor/Pestana-Network|Pestaña Network]]

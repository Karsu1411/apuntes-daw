---
tipo: apunte
ambito: daw/año-2/dw-entorno-servidor/unidades/ut01-arquitecturas-y-tecnologias-de-servidor
estado: activo
fecha: 2026-11-21
resumen: "HTTP es el idioma entre navegador y servidor: protocolo de texto, sin estado, de petición y respuesta, sobre el puerto 80 (HTTPS, 443); creado por Berners-Lee y Cailliau en 1989-1990 y publicado como RFC del IETF"
fuente: "Aula virtual de DWES (David Arroyo), U.T.1 Arquitecturas y tecnologías de servidor (RA1): presentaciones «El protocolo de las páginas web (HTTP)» y «Anatomía de la red», infografía de tres capas, guía de XAMPP y revisión de la prueba escrita de RA1"
aliases: ["HTTP (DWES)"]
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

# Protocolo HTTP

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT01-Arquitecturas-Y-Tecnologias-De-Servidor/_MOC|UT01 — Arquitecturas y tecnologías de servidor]]

## Concepto

**HTTP** es el protocolo con el que hablan el navegador y el servidor: de **texto**, **sin estado** (cada petición es independiente; ver [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/HTTP-Sin-Estado|HTTP sin estado]]) y de **petición y respuesta**. Va por el puerto **80** (HTTPS, cifrado, por el **443**). Lo crearon Tim Berners-Lee y Robert Cailliau en 1989-1990, junto con la web, buscando la simplicidad: conectar, pedir un documento y recibirlo. Los estándares de Internet se publican como **RFC** (*Request for Comments*) del **IETF**: abiertos, sin dueño, cualquiera puede implementarlos.

## Sintaxis

```text
Cliente ──── petición (texto) ────▶ Servidor   (puerto 80 / 443)
Cliente ◀─── respuesta (texto + cuerpo) ─── Servidor
```

## Ejemplo mínimo

```bash
curl -v http://localhost/ 2>&1 | head -20
```
Cómo verificarlo: las líneas con `>` son la petición (texto) y las de `<`, la respuesta.

## Errores encontrados

- Decir que la conexión va siempre al 80: en HTTPS es el 443.
- **RFC no es "Remote Function Call"**: es *Request for Comments* (fallo de la prueba escrita de RA1).

## Cuándo usarlo frente a alternativas

- HTTP para la web; FTP o SMTP son otros protocolos de aplicación, más complejos.

## Preguntas de repaso
RFC;;;Request for Comments: documentos con los que el IETF publica los estándares de Internet, como HTTP.
¿Por qué HTTP se dice que es un protocolo sin estado?;;Porque cada petición es independiente: el servidor no recuerda las anteriores salvo que se use una cookie o una sesión.

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT01-Arquitecturas-Y-Tecnologias-De-Servidor/Peticion-HTTP|Petición HTTP]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT01-Arquitecturas-Y-Tecnologias-De-Servidor/Respuesta-HTTP|Respuesta HTTP]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT05-Aplicaciones-Web/HTTP-Sin-Estado|HTTP sin estado (UT05)]]

---
tipo: apunte
ambito: daw/año-2/dw-entorno-servidor/unidades/ut01-arquitecturas-y-tecnologias-de-servidor
estado: activo
fecha: 2026-11-21
resumen: "Primera línea con verbo, objetivo y versión (GET /index.php HTTP/1.1), cabeceras (Host obligatoria en HTTP/1.1) y una línea en blanco que marca el final; se puede escribir a mano con telnet, nc o curl"
fuente: "Aula virtual de DWES (David Arroyo), U.T.1 Arquitecturas y tecnologías de servidor (RA1): presentaciones «El protocolo de las páginas web (HTTP)» y «Anatomía de la red», infografía de tres capas, guía de XAMPP y revisión de la prueba escrita de RA1"
aliases: ["Petición HTTP (DWES)"]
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

# Petición HTTP

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT01-Arquitecturas-Y-Tecnologias-De-Servidor/_MOC|UT01 — Arquitecturas y tecnologías de servidor]]

## Concepto

Una petición HTTP es texto: una **primera línea** con el **verbo** (`GET`: dame este documento), el **objetivo** (la URI) y la **versión**; después las **cabeceras** (en HTTP/1.1, `Host` es obligatoria) y **una línea en blanco**, que le dice al servidor que la petición ha terminado. El navegador añade muchas cabeceras más (idioma, cookies, tipo de navegador).

## Sintaxis

```text
GET /page1.htm HTTP/1.1
Host: data.pr4e.org
                          ← línea en blanco
```
```bash
telnet data.pr4e.org 80                       # y teclear la petición
printf 'GET / HTTP/1.1\r\nHost: localhost\r\n\r\n' | nc localhost 80
curl -v http://localhost/
```

## Ejemplo mínimo

```bash
printf 'GET / HTTP/1.1\r\n\r\n' | nc localhost 80
```
Cómo verificarlo: sin `Host`, Apache contesta `400 Bad Request`; con `Host: localhost`, `200 OK`.

## Errores encontrados

- El material dice que basta con método, URI, versión y un salto de línea: eso vale en HTTP/1.0. **En HTTP/1.1, `Host` es obligatoria.**
- Olvidar la línea en blanco: el servidor se queda esperando.

## Cuándo usarlo frente a alternativas

- A mano (telnet, `nc`, `curl -v`) para entender el protocolo; las DevTools para diagnosticar aplicaciones reales.

## Preguntas de repaso
Escribe la petición HTTP/1.1 mínima para pedir `/index.php` a `localhost`;;`GET /index.php HTTP/1.1`, luego `Host: localhost` y una línea en blanco.
¿Qué tres partes tiene la primera línea de una petición HTTP?;;El verbo (GET), el objetivo (la URI del recurso) y la versión del protocolo (HTTP/1.1).

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT01-Arquitecturas-Y-Tecnologias-De-Servidor/Respuesta-HTTP|Respuesta HTTP]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT01-Arquitecturas-Y-Tecnologias-De-Servidor/Protocolo-HTTP|Protocolo HTTP]]

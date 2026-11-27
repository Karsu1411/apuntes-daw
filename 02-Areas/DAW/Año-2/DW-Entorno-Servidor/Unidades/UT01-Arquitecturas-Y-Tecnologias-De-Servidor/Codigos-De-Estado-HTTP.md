---
tipo: apunte
ambito: daw/año-2/dw-entorno-servidor/unidades/ut01-arquitecturas-y-tecnologias-de-servidor
estado: activo
fecha: 2026-11-21
resumen: "200 OK, 302 redirección (el PRG), 400 petición mal formada (sin Host), 404 no existe y 500 error del servidor (típico de un fallo de PHP); el primer dígito da la familia"
fuente: "Aula virtual de DWES (David Arroyo), U.T.1 Arquitecturas y tecnologías de servidor (RA1): presentaciones «El protocolo de las páginas web (HTTP)» y «Anatomía de la red», infografía de tres capas, guía de XAMPP y revisión de la prueba escrita de RA1"
aliases: ["Códigos HTTP (DWES)"]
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

# Códigos de estado HTTP

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT01-Arquitecturas-Y-Tecnologias-De-Servidor/_MOC|UT01 — Arquitecturas y tecnologías de servidor]]

## Concepto

El código de la línea de estado resume qué pasó. El **primer dígito** da la familia: 2xx éxito, 3xx redirección, 4xx error del cliente, 5xx error del servidor.

## Sintaxis

| Código | Significado | Cuándo sale en el módulo |
|---|---|---|
| `200 OK` | Encontrado y entregado | Cualquier página que funciona |
| `302 Found` / `303` | Redirección | El patrón PRG tras un POST |
| `400 Bad Request` | Petición mal formada | Una petición HTTP/1.1 sin `Host` |
| `404 Not Found` | No existe | Una ruta o un archivo mal escrito |
| `405 Method Not Allowed` | Método no permitido | Un borrado pedido por GET |
| `500 Internal Server Error` | Error del servidor | Un error fatal de PHP |

## Ejemplo mínimo

```bash
curl -s -o /dev/null -w '%{http_code}\n' http://localhost/
curl -s -o /dev/null -w '%{http_code}\n' http://localhost/no-existe.php
```
Cómo verificarlo: imprime `200` y `404`.

## Errores encontrados

- Ante un 500, mirar el navegador: el detalle está en el log de PHP/Apache (`docker compose logs web`).

## Cuándo usarlo frente a alternativas

- Network para ver el código de cada petición; un 4xx apunta a la petición, un 5xx al código del servidor.

## Preguntas de repaso
¿Qué significan los códigos 200, 404 y 500?;;200 OK: encontrado y entregado. 404 Not Found: el recurso no existe. 500: error interno del servidor (por ejemplo, un fallo de PHP).

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT01-Arquitecturas-Y-Tecnologias-De-Servidor/Respuesta-HTTP|Respuesta HTTP]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Patron-PRG|Patrón PRG (UT04)]]

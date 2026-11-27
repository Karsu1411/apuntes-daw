---
tipo: apunte
ambito: daw/año-2/dw-entorno-servidor/unidades/ut01-arquitecturas-y-tecnologias-de-servidor
estado: activo
fecha: 2026-11-21
resumen: "La pestaña Network (Red) enseña cada petición: método, estado, cabeceras, tipo y tiempos; \"Ver código fuente\" es el HTML que mandó el servidor e \"Inspeccionar\" el DOM vivo"
fuente: "Aula virtual de DWES (David Arroyo), U.T.1 Arquitecturas y tecnologías de servidor (RA1): presentaciones «El protocolo de las páginas web (HTTP)» y «Anatomía de la red», infografía de tres capas, guía de XAMPP y revisión de la prueba escrita de RA1"
aliases: ["Network (DevTools)"]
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

# Pestaña Network de las DevTools

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT01-Arquitecturas-Y-Tecnologias-De-Servidor/_MOC|UT01 — Arquitecturas y tecnologías de servidor]]

## Concepto

La pestaña **Network** (Red) de las DevTools (`F12`) muestra **cada petición**: método, código de estado, cabeceras, tipo (`Content-Type`), tamaño y tiempos. Responde a: ¿falló el cliente, falló el servidor o se corrompieron los datos por el camino? "Ver código fuente" enseña el HTML **tal como lo mandó el servidor**; "Inspeccionar" (Elements), el **DOM vivo**, que JavaScript puede haber cambiado.

## Sintaxis

| | Telnet (a mano) | Navegador y DevTools |
|---|---|---|
| Ejecución | Se teclea verbo y URL | Automática al hacer clic |
| Volumen | Un ciclo cada vez | Decenas de peticiones en paralelo |
| Cabeceras de petición | Solo las escritas | Idioma, cookies, navegador... |
| Para qué | Entender el protocolo | Diagnosticar aplicaciones reales |

## Ejemplo mínimo

Abre `F12` → Network y recarga una página tuya (con la pestaña ya abierta). Pulsa en una petición → Headers.

Cómo verificarlo: ves el método (GET o POST), el estado, las cabeceras de petición y de respuesta y, en un formulario, la carga útil enviada.

## Errores encontrados

- **Confundir Network con Elements** para ver las peticiones (fallo de la prueba escrita de RA1).
- Abrir Network después de cargar: las peticiones ya hechas no aparecen; hay que recargar.

## Cuándo usarlo frente a alternativas

- Network para peticiones y respuestas; Elements para el DOM; Console para errores de JavaScript.

## Preguntas de repaso
¿Qué pestaña de las DevTools muestra las cabeceras, el estado y los tiempos de cada petición HTTP?;;Network (Red).
Diferencia entre "Ver código fuente" e "Inspeccionar elemento";;El código fuente es el HTML tal como lo envió el servidor; Inspeccionar muestra el DOM vivo, que JavaScript puede haber cambiado.

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT01-Arquitecturas-Y-Tecnologias-De-Servidor/Ciclo-Peticion-Respuesta|Ciclo petición-respuesta]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT01-Introduccion-Al-Entorno-Cliente/DevTools|DevTools (DWEC)]]

---
tipo: apunte
ambito: daw/año-2/dw-entorno-servidor/unidades/ut01-arquitecturas-y-tecnologias-de-servidor
estado: activo
fecha: 2026-11-21
resumen: "Presentación (HTML, CSS y JS en el navegador), lógica de negocio (PHP en el servidor web) y acceso a datos (SQL contra MySQL/MariaDB); HTTP une cliente y servidor, SQL une servidor y base de datos"
fuente: "Aula virtual de DWES (David Arroyo), U.T.1 Arquitecturas y tecnologías de servidor (RA1): presentaciones «El protocolo de las páginas web (HTTP)» y «Anatomía de la red», infografía de tres capas, guía de XAMPP y revisión de la prueba escrita de RA1"
aliases: ["Tres capas (DWES)"]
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

# Arquitectura de tres capas

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT01-Arquitecturas-Y-Tecnologias-De-Servidor/_MOC|UT01 — Arquitecturas y tecnologías de servidor]]

## Concepto

Una aplicación web se organiza en **tres capas**, cada una con su tecnología y su sitio de ejecución. Los **requisitos** se materializan en las tres. **HTTP** es el puente entre el cliente y el servidor; entre el servidor y la base de datos, el puente es **SQL**. Las entregas del módulo siguen este reparto: RA2 es la capa de presentación, RA3 la de negocio y RA6 la de datos.

## Sintaxis

| Capa | Qué hace | Elementos | Tecnología |
|---|---|---|---|
| Presentación | Interacción con el usuario | Interfaces, formularios, navegación, mensajes, validaciones de entrada | HTML, CSS, JS (navegador) |
| Lógica de negocio | Aplica reglas y procesos | Reglas de negocio, casos de uso, decisiones, operaciones | PHP (servidor web, Apache) |
| Acceso a datos | Comunicación con la base de datos | Consultas, inserción, modificación, borrado, conexión | SQL (MySQL/MariaDB) |

## Ejemplo mínimo

Reservar mesa en un restaurante: el formulario y el mensaje de confirmación (presentación); "no se aceptan más de 8 personas ni reservas en el pasado" (negocio, regla `RN-01`); `INSERT INTO reserva ...` (datos).

Cómo verificarlo: cada archivo del proyecto pertenece a una sola capa (en el RA6, el SQL solo en la capa de datos).

## Errores encontrados

- Mezclar SQL en la página que pinta el HTML: cambiar la base de datos obliga a tocar la presentación.
- Poner reglas de negocio solo en JavaScript: el usuario las salta desde el navegador.

## Cuándo usarlo frente a alternativas

- Siempre que se diseñe una entrega: decidir qué va en cada capa antes de programar.

## Preguntas de repaso
¿Cuáles son las tres capas de una aplicación web y con qué se implementa cada una?;;Presentación (HTML, CSS, JS), lógica de negocio (PHP) y acceso a datos (SQL con MySQL/MariaDB).

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT01-Arquitecturas-Y-Tecnologias-De-Servidor/Ciclo-Peticion-Respuesta|Ciclo petición-respuesta]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Capa-De-Acceso-A-Datos|Capa de acceso a datos (UT04)]]

---
tipo: apunte
ambito: daw/año-2/diseno-interfaces-web/unidades/ut01-planificacion-diseno-interfaz-web
estado: activo
fecha: 2026-11-21
resumen: "Menú horizontal (4-7 secciones), vertical o lateral, hamburguesa en móvil, migas de pan, paginación y menú del pie"
fuente: "Aula virtual de DIW (Helena Corroto), Tema 1: temario «UT1 · Planificación y diseño de la interfaz web» y diapositivas, apartado 1.5; los porqués, de la guía de estudio «UT1 · el porqué del diseño» (chat con Claude, 2026-10-30)"
aliases: ["Menús de navegación (DIW)"]
autoria: ia
revisado_ia:
tags: [formato/concepto, tema/diseno-web, flashcards/diw]
cssclasses: [karsu, karsu-tipo-apunte, karsu-formato-concepto, karsu-naturaleza-visual]
---

> [!info]- Guía: Apunte
> Conocimiento que viene de una **fuente externa**: clase, libro, vídeo, curso...
> **formato/:** se elige al crear. `clase` añade *Apuntes originales de clase* y el aviso *Ampliado*.
> En DAW se añaden las secciones de la naturaleza del módulo (código, infra, visual...).
> **fuente:** autor, título o enlace.
> **resumen:** la idea principal en una línea.
> Secciones opcionales: comando **Insertar bloque**.

# Tipos de navegación

**Parte de:** [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT01-Planificacion-Diseno-Interfaz-Web/_MOC|UT01 — Planificación y diseño de la interfaz web]]

## Concepto

La navegación se elige según cuántas secciones hay y dónde se ve la web.

## Sintaxis

| Navegación | Cuándo se usa |
|---|---|
| Menú horizontal | Pocas secciones (4–7); el más habitual en ordenador |
| Menú vertical o lateral | Muchas secciones o paneles de administración |
| Hamburguesa (☰) | Móviles: se abre al pulsar el icono |
| Migas de pan | Webs con muchos niveles: "Inicio > Carta > Cafés" |
| Paginación | Listados largos: "1 2 3 … Siguiente" |
| Menú del pie | Enlaces secundarios: aviso legal, empleo, mapa del sitio |

## Ejemplo mínimo

```html
<nav aria-label="Migas de pan">
    <ol class="migas">
        <li><a href="index.html">Inicio</a></li>
        <li><a href="carta.html">Carta</a></li>
        <li aria-current="page">Cafés</li>
    </ol>
</nav>
```
Cómo verificarlo: con CSS (`display: flex` y un separador en `::before`) sale "Inicio > Carta > Cafés", y el lector de pantalla anuncia la página actual.

## Errores encontrados

- Hamburguesa también en el ordenador cuando caben las secciones: esconde la navegación sin necesidad.
- Más de 7 secciones en el menú horizontal (ley de Hick).

## Cuándo usarlo frente a alternativas

- Horizontal en ordenador con pocas secciones, hamburguesa en móvil ([[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Bootstrap-Componentes|navbar de Bootstrap]]); migas en cuanto hay más de dos niveles.

## Preguntas de repaso
¿Para qué sirven las migas de pan?;;Para que el usuario sepa dónde está en webs con muchos niveles ("Inicio > Carta > Cafés") y pueda volver atrás.

## Relacionado
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT01-Planificacion-Diseno-Interfaz-Web/Componentes-De-Una-Web|Componentes]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT01-Planificacion-Diseno-Interfaz-Web/Arquitectura-De-La-Informacion|Arquitectura de la información]]
- Fuente: temario de la UT1, «Tipos de navegación»; diapositivas, 45

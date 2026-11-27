---
tipo: apunte
ambito: daw/año-2/diseno-interfaces-web/unidades/ut01-planificacion-diseno-interfaz-web
estado: activo
fecha: 2026-11-21
resumen: "display: grid define una rejilla en dos dimensiones: grid-template-columns con fr, grid-template-areas para dibujar la página con nombres y repeat(auto-fit, minmax(250px, 1fr)) para una cuadrícula responsive"
fuente: "Aula virtual de DIW (Helena Corroto), Tema 1: temario «UT1 · Planificación y diseño de la interfaz web» y diapositivas, apartado 1.8; los porqués, de la guía de estudio «UT1 · el porqué del diseño» (chat con Claude, 2026-10-30)"
aliases: ["Grid (CSS)"]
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

# CSS Grid

**Parte de:** [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT01-Planificacion-Diseno-Interfaz-Web/_MOC|UT01 — Planificación y diseño de la interfaz web]]

## Concepto

**Grid** coloca en **dos dimensiones**: se define la rejilla en el contenedor y se colocan los hijos. La unidad **`fr`** reparte el espacio libre (`3fr 1fr` divide el ancho en 4 partes: 3 y 1). Con **`grid-template-areas`** se "dibuja" la página con nombres (cada palabra es una celda; si se repite, la zona ocupa varias) y cada hijo dice su zona con `grid-area`. Piensa **desde la rejilla**.

*[imagen no publicada]*
*[imagen no publicada]*

## Sintaxis

```css
.pagina {
    display: grid;
    grid-template-columns: 3fr 1fr;
    grid-template-areas:
        "cabecera cabecera"
        "menu     menu"
        "principal lateral"
        "pie      pie";
    gap: 16px;
}
header { grid-area: cabecera; }  nav { grid-area: menu; }
main   { grid-area: principal; } aside { grid-area: lateral; }  footer { grid-area: pie; }

.tarjetas { display: grid; grid-template-columns: repeat(auto-fit, minmax(250px, 1fr)); gap: 16px; }
```

## Ejemplo mínimo

El CSS de `.tarjetas` con seis `article`.

Cómo verificarlo: una columna en el móvil y 3 o 4 en el ordenador, **sin media queries**. F12 → icono `grid` muestra las líneas y los nombres de las áreas. Para practicar: Grid Garden (28 niveles).

## Errores encontrados

- Áreas que no forman un rectángulo en `grid-template-areas` (no válidas).
- Mezclar la rejilla de Bootstrap con tu Grid en los mismos elementos.

## Cuándo usarlo frente a alternativas

- Grid para la estructura de la página y las cuadrículas; [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT01-Planificacion-Diseno-Interfaz-Web/Flexbox|Flexbox]] para los componentes de dentro.

## Preguntas de repaso
¿Qué hace `grid-template-columns: 3fr 1fr`?;;Dos columnas: el ancho libre se divide en 4 partes, 3 para la primera y 1 para la segunda.
Cuadrícula de tarjetas responsive sin media queries;;`grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));`

## Relacionado
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT01-Planificacion-Diseno-Interfaz-Web/Flexbox|Flexbox]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT01-Planificacion-Diseno-Interfaz-Web/Componentes-De-Una-Web|Componentes]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Mobile-First|Mobile first (UT02)]]
- Fuente: temario de la UT1, «Grid: colocar en filas y columnas»; diapositivas, 28
- Guía Figma de la práctica: «Del diseño al CSS: cómo se usa lo que habéis hecho en la Parte B»

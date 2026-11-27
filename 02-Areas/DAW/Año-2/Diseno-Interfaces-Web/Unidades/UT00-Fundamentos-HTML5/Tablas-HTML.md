---
tipo: apunte
ambito: daw/año-2/diseno-interfaces-web/unidades/ut00-fundamentos-html5
estado: activo
fecha: 2026-11-21
resumen: "Solo para datos: caption, thead, tbody y tfoot, filas tr con celdas th (con scope) o td; colspan estira a la derecha y rowspan hacia abajo"
fuente: "Aula virtual de DIW (Helena Corroto), UT0 - HTML: temario «UT0 · Fundamentos de HTML5» y diapositivas, apartado 0.6"
aliases: ["Tablas (HTML)"]
autoria: ia
revisado_ia:
tags: [formato/concepto, tema/html-css, flashcards/diw]
cssclasses: [karsu, karsu-tipo-apunte, karsu-formato-concepto, karsu-naturaleza-visual]
---

> [!info]- Guía: Apunte
> Conocimiento que viene de una **fuente externa**: clase, libro, vídeo, curso...
> **formato/:** se elige al crear. `clase` añade *Apuntes originales de clase* y el aviso *Ampliado*.
> En DAW se añaden las secciones de la naturaleza del módulo (código, infra, visual...).
> **fuente:** autor, título o enlace.
> **resumen:** la idea principal en una línea.
> Secciones opcionales: comando **Insertar bloque**.

# Tablas

**Parte de:** [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/_MOC|UT00 — Fundamentos de HTML5]]

## Concepto

Las tablas son **solo para datos**, nunca para maquetar. Se escriben **fila a fila** (`tr`) y, dentro, celda a celda: `th` (encabezado, con `scope="col"` o `"row"`) o `td` (dato). No hay etiqueta de columna. `caption` (título) va justo después de `table`; `thead`, `tbody` y `tfoot` agrupan cabecera, datos y pie. `colspan` estira una celda **a la derecha** y `rowspan` **hacia abajo**; en las filas que ocupa un `rowspan` se escribe una celda menos.

## Sintaxis

```html
<table>
    <caption>Carta de cafés</caption>
    <thead><tr><th scope="col">Café</th><th scope="col">Precio</th></tr></thead>
    <tbody>
        <tr><th scope="row">Espresso</th><td>1,50 €</td></tr>
    </tbody>
    <tfoot><tr><td colspan="2">Precios con IVA</td></tr></tfoot>
</table>
```

## Ejemplo mínimo

```html
<table>
    <tr><th scope="row">15:05</th><td rowspan="2">Diseño de Interfaces</td><td>Itinerario</td></tr>
    <tr><th scope="row">16:00</th><td>Itinerario</td></tr>
</table>
```
Cómo verificarlo: la segunda fila tiene una celda menos y la tabla cuadra. Por defecto no hay bordes: para practicar, `table, th, td { border: 1px solid; border-collapse: collapse; }`.

## Errores encontrados

- Escribir la celda que ya ocupa un `rowspan`: la fila se descuadra.
- Tablas sin `caption` ni `th`: el lector de pantalla no sabe qué es cada dato.
- Tablas para colocar la página: eso es CSS (Flexbox y Grid).

## Cuándo usarlo frente a alternativas

- Datos con filas y columnas (horarios, precios, notas); para colocar bloques, CSS.

## Preguntas de repaso
En una tabla, ¿hacia dónde estira `colspan` y hacia dónde `rowspan`?;;`colspan` hacia la derecha (columnas); `rowspan` hacia abajo (filas).

## Relacionado
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/Accesibilidad-Basica|Accesibilidad básica]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Estilos-De-Tablas|Estilos de tablas (UT02)]]

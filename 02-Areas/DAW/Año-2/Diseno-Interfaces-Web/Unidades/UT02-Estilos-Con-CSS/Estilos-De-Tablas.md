---
tipo: apunte
ambito: daw/año-2/diseno-interfaces-web/unidades/ut02-estilos-con-css
estado: activo
fecha: 2026-11-21
resumen: "border-collapse: collapse une los bordes; bordes y padding en th y td, cabecera con color, efecto cebra con tr:nth-child(even) y resaltado con tr:hover"
fuente: "Aula virtual de DIW (Helena Corroto), UT2 Estilos con CSS, diapositivas de los apartados 2.1 a 2.6, apartado 2.4"
aliases: ["Tablas (CSS)"]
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

# Estilos de tablas

**Parte de:** [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/_MOC|UT02 — Estilos con CSS]]

## Concepto

Una tabla con estilo: `border-collapse: collapse` une los bordes dobles de las celdas en uno; los bordes y el relleno van en `th` y `td`; la cabecera se distingue con color; las filas pares se colorean (efecto **cebra**) y la fila bajo el ratón se resalta.

## Sintaxis

```css
table { border-collapse: collapse; width: 100%; }
th, td { border: 1px solid #D9DEE8; padding: 8px 16px; text-align: left; }
thead th { background: #6F4E37; color: white; }
tbody tr:nth-child(even) { background: #F6EFE4; }
tbody tr:hover { background: #FFE9CC; }
```

## Ejemplo mínimo

```html
<table>
  <thead><tr><th>Café</th><th>Precio</th></tr></thead>
  <tbody>
    <tr><td>Espresso</td><td>1,50 €</td></tr>
    <tr><td>Capuchino</td><td>2,20 €</td></tr>
    <tr><td>Cold brew</td><td>3,00 €</td></tr>
  </tbody>
</table>
```
Con el CSS de arriba. Cómo verificarlo: bordes simples, la fila de Capuchino coloreada y resaltado al pasar el ratón.

## Errores encontrados

- `<table border="1">`: HTML de aspecto obsoleto; los bordes van en CSS.
- Tablas para maquetar la página: las tablas son para datos; la maquetación, con Flexbox o Grid.
- Cebra con poco contraste entre filas: no se distingue (accesibilidad).

## Cuándo usarlo frente a alternativas

- Solo para datos tabulares; con `<thead>`, `<tbody>` y `<th>` para que se lea bien con lector de pantalla.

## Preguntas de repaso
¿Qué hace `border-collapse: collapse`?;;Une los bordes de las celdas contiguas en uno solo (sin él, cada celda dibuja el suyo y salen dobles).

## Relacionado
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Pseudoclases-Y-Pseudoelementos|Pseudoclases y pseudoelementos]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Estilos-De-Listas|Estilos de listas]]
- Fuente: diapositivas de la UT2, apartados 2.1 a 2.6, 42

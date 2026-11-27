---
tipo: apunte
ambito: daw/año-2/diseno-interfaces-web/unidades/ut02-estilos-con-css
estado: activo
fecha: 2026-11-21
resumen: "Un framework CSS son estilos ya escritos que se usan con clases; Bootstrap 5 por CDN (tu CSS después) y rejilla de 12 columnas: container, row y col-{breakpoint}-{n}, mobile first"
fuente: "Aula virtual de DIW (Helena Corroto), UT2 Estilos con CSS, diapositivas de los apartados 2.7 a 2.12, apartado 2.10"
aliases: ["Rejilla de Bootstrap"]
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

# Bootstrap: framework y rejilla

**Parte de:** [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/_MOC|UT02 — Estilos con CSS]]

## Concepto

Un **framework CSS** es un conjunto de estilos ya escritos (rejilla, botones, menús, tarjetas, formularios) que se usan añadiendo **clases** al HTML, responsive desde el principio. Ventajas: rapidez, responsive probado, componentes accesibles y un estándar que cualquiera entiende. Inconvenientes: el HTML se llena de clases, todas las webs se parecen si no se personaliza, se descarga CSS de más y hay que aprender sus clases. **Bootstrap** es el más usado; su **rejilla** tiene 12 columnas: `container` centra y limita el ancho, `row` es una fila y `col-md-8` son 8 de 12 columnas desde 768 px.

*[imagen no publicada]*

## Sintaxis

```html
<head>
  <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
  <link rel="stylesheet" href="css/estilos.css">     <!-- tu CSS, DESPUÉS -->
</head>
<body>
  <div class="container">
    <div class="row">
      <div class="col-12 col-md-8">Contenido</div>
      <div class="col-12 col-md-4">Lateral</div>
    </div>
  </div>
  <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>
</body>
```

| Clase | Desde | Ejemplo |
|---|---|---|
| `col-…` | Cualquier pantalla | `col-6`: la mitad siempre |
| `col-sm-…` | ≥ 576 px | `col-sm-6` |
| `col-md-…` | ≥ 768 px | `col-md-4`: un tercio desde tablet |
| `col-lg-…` | ≥ 992 px | `col-lg-3`: un cuarto desde portátil |
| `col-xl-…`, `col-xxl-…` | ≥ 1200, ≥ 1400 px | `col-xl-2` |

## Ejemplo mínimo

El HTML de arriba, con texto en las dos columnas.

Cómo verificarlo: estrecha la ventana: por debajo de 768 px las dos columnas se apilan (12 de 12 cada una); por encima, 8 + 4. Una columna con solo `col` reparte el espacio a partes iguales.

## Errores encontrados

- **Tu CSS antes del de Bootstrap:** no puedes redefinirlo (empate de especificidad, gana el último).
- **Columnas que suman más de 12** en una fila: saltan a la línea siguiente.
- `col` fuera de un `row`, o `row` fuera de un `container`: márgenes raros.
- Mezclar la rejilla de Bootstrap con tu propio Grid en los mismos elementos: se pisan.

## Cuándo usarlo frente a alternativas

- Bootstrap para prototipos y webs con muchos componentes estándar; CSS propio con Grid y Flexbox cuando el diseño es muy personal o importa el peso. Otros: Tailwind (utilidades), Bulma, Foundation, Pure.css, Skeleton; HTML5 Boilerplate es una plantilla, no componentes.

## Preguntas de repaso
¿Qué significa `col-12 col-md-8`?;;12 de 12 columnas (todo el ancho) en móvil y 8 de 12 desde 768 px (md) hacia arriba.
Las tres piezas de la rejilla de Bootstrap;;`container` (centra y limita el ancho), `row` (fila) y `col-…` (columnas de un total de 12).

## Relacionado
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Bootstrap-Componentes|Bootstrap: componentes y personalización]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Mobile-First|Mobile first]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Formas-De-Aplicar-CSS|Formas de aplicar CSS]]
- Fuente: diapositivas de la UT2, apartados 2.7 a 2.12, 35, 36

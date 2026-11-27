---
tipo: apunte
ambito: daw/año-2/diseno-interfaces-web/unidades/ut00-fundamentos-html5
estado: activo
fecha: 2026-11-21
resumen: "HTML (HyperText Markup Language) marca qué es cada contenido; CSS decide cómo se ve y JavaScript qué hace; no es un lenguaje de programación"
fuente: "Aula virtual de DIW (Helena Corroto), UT0 - HTML: temario «UT0 · Fundamentos de HTML5» y diapositivas, apartado 0.0"
aliases: ["Qué es HTML (DIW)"]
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

# Qué es HTML

**Parte de:** [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/_MOC|UT00 — Fundamentos de HTML5]]

## Concepto

**HTML** (*HyperText Markup Language*, lenguaje de marcado de hipertexto) **marca** el texto con etiquetas que dicen **qué es** cada cosa. **Hipertexto** es texto con enlaces a otros textos: lo que hace de la web una red. No tiene variables, bucles ni condiciones: no es un lenguaje de programación. HTML5 es la versión actual. Analogía de la casa: HTML son los ladrillos y las habitaciones (estructura), CSS la pintura y los muebles (aspecto) y JavaScript la electricidad (comportamiento). El navegador (cliente) pide la página, el servidor envía archivos de texto y el navegador los dibuja.

## Sintaxis

```html
<h1>Título</h1>            <!-- HTML: qué es -->
<style> h1 { color: brown; } </style>   <!-- CSS: cómo se ve -->
<script> alert("Hola"); </script>       <!-- JavaScript: qué hace -->
```

## Ejemplo mínimo

Abre cualquier web, pulsa F12 → Elementos: es un árbol de etiquetas HTML. Desactiva el CSS (en Firefox, Ver → Estilo de página → Sin estilo).

Cómo verificarlo: el contenido y su orden siguen ahí; solo cambia el aspecto.

## Errores encontrados

- Elegir etiquetas por cómo se ven (`h3` porque es más pequeño): se eligen por significado y el tamaño se cambia con CSS.

## Cuándo usarlo frente a alternativas

- HTML siempre para la estructura; nada de aspecto en el HTML ([[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Formas-De-Aplicar-CSS|formas de aplicar CSS]]).

## Preguntas de repaso
¿Qué responde HTML y qué deja a CSS y JavaScript?;;HTML: qué contenido hay y cómo está organizado. CSS: cómo se ve. JavaScript: qué hace.

## Relacionado
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/Anatomia-De-Etiquetas|Anatomía de etiquetas]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/Plantilla-HTML5|Plantilla de HTML5]]

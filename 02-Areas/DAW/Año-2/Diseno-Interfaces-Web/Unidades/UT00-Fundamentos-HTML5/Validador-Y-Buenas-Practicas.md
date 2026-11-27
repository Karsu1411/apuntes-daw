---
tipo: apunte
ambito: daw/año-2/diseno-interfaces-web/unidades/ut00-fundamentos-html5
estado: activo
fecha: 2026-11-21
resumen: "Indentar, minúsculas, comillas dobles, cerrar todo y semántica antes que div; el validador del W3C separa Errors (se corrigen siempre, empezando por el primero) de Warnings"
fuente: "Aula virtual de DIW (Helena Corroto), UT0 - HTML: temario «UT0 · Fundamentos de HTML5» y diapositivas, apartado 0.8"
aliases: ["Validador HTML del W3C"]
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

# Validador del W3C y buenas prácticas

**Parte de:** [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/_MOC|UT00 — Fundamentos de HTML5]]

## Concepto

Buenas prácticas: **indentar** (cada hija, 4 espacios más que su madre), minúsculas, comillas dobles, cerrar todo, semántica antes que `div`, comentar lo importante y separar contenido y aspecto. Un documento está terminado cuando pasa el **validador del W3C** (`validator.w3.org`, pestaña *Validate by Direct Input*): **Errors** en rojo (se corrigen siempre) y **Warnings** en amarillo (recomendaciones). Se corrige **el primer error** y se vuelve a validar: un cierre que falta provoca errores en cadena.

## Sintaxis

| Mensaje del validador | Qué significa |
|---|---|
| Stray end tag `p` | Cierre sin su apertura |
| Unclosed element `div` | Falta cerrar una etiqueta |
| Start tag seen without seeing a doctype | Falta `<!DOCTYPE html>` |
| Section lacks heading | `section` o `article` sin encabezado |
| `&` did not start a character reference | `&` sin escribir `&amp;` |
| Element `p` not allowed as child of `ul` | Un `p` directamente dentro de una lista |

## Ejemplo mínimo

Valida la Práctica 1 (o cualquier página) y quita a propósito un `</li>`.

Cómo verificarlo: aparecen varios errores; al reponer el cierre desaparecen todos. Meta: "Document checking completed. No errors or warnings to show".

## Errores encontrados

- Corregir los errores en otro orden: muchos son consecuencia del primero.
- Editar en F12 → Elementos y creer que está guardado: se pierde al recargar.

## Cuándo usarlo frente a alternativas

- Antes de dar estilo (CSS sobre HTML mal anidado da resultados que no se entienden) y antes de cada entrega.

## Preguntas de repaso
¿Qué error corriges primero en el validador del W3C y por qué?;;El primero: un solo fallo, como una etiqueta sin cerrar, provoca errores en cadena que desaparecen al arreglarlo.
¿Qué significa el mensaje "Stray end tag `p`"?;;Que hay una etiqueta de cierre `</p>` sin su apertura.

## Relacionado
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/Anatomia-De-Etiquetas|Anatomía de etiquetas]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Validacion-De-CSS|Validación de CSS (UT02)]]

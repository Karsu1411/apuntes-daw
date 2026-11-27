---
tipo: apunte
ambito: daw/año-2/diseno-interfaces-web/unidades/ut02-estilos-con-css
estado: activo
fecha: 2026-11-21
resumen: "El validador del W3C (por URI, archivo o entrada directa) separa errores (corregir siempre, empezando por el primero) de avisos; F12 (estilos, calculado, dispositivos), caniuse, MDN y Stylelint completan el flujo"
fuente: "Aula virtual de DIW (Helena Corroto), UT2 Estilos con CSS, diapositivas de los apartados 2.7 a 2.12, apartado 2.8"
aliases: ["Validador CSS del W3C"]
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

# Validación de CSS y herramientas

**Parte de:** [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/_MOC|UT02 — Estilos con CSS]]

## Concepto

El **validador de CSS del W3C** (jigsaw.w3.org/css-validator) comprueba el código por URI, subiendo el archivo o pegándolo. Distingue **errores** (en rojo: propiedad que no existe, valor no válido, falta un `;` o una llave; se corrigen siempre) de **avisos** (en amarillo: funciona pero puede dar problemas, como una fuente sin alternativa; se revisan). Flujo de trabajo: escribir en VS Code → probar con Live Server → depurar con F12 → validar con el W3C.

*[imagen no publicada]*
*[imagen no publicada]*
*[imagen no publicada]*
*[imagen no publicada]*

## Sintaxis

```css
.tarjeta {
    colour: red;      /* error: la propiedad colour no existe */
    padding: 16px     /* falta el ; ... */
    margin: 8px;      /* ... y esta línea se pierde con la anterior */
}
```

| Herramienta | Para |
|---|---|
| F12 → Estilos | Todas las reglas del elemento; las tachadas han perdido en la cascada |
| F12 → Calculado | Valor final y diagrama de la caja con medidas reales |
| F12 → Dispositivos | Simular móviles y tablets |
| caniuse.com | Qué navegadores admiten una propiedad |
| MDN Web Docs | Documentación con ejemplos interactivos |
| Stylelint | Reglas de estilo del CSS para equipos |

## Ejemplo mínimo

Pega tu `estilos.css` en el validador ("Por entrada directa"), escribe `colour` en vez de `color` y quita un punto y coma.

Cómo verificarlo: salen los errores con su línea; corrige **el primero** y valida otra vez: una llave sin cerrar provoca errores en cadena.

## Errores encontrados

- Corregir los errores de abajo arriba: muchos son consecuencia del primero.
- Dar por mala una propiedad muy nueva que el validador marca: puede que los navegadores ya la admitan; se comprueba en caniuse.

## Cuándo usarlo frente a alternativas

- Validar antes de cada entrega; F12 mientras se trabaja; caniuse antes de usar una novedad (`:has()`, container queries).

## Preguntas de repaso
Diferencia entre error y aviso en el validador del W3C, y qué se corrige primero;;Error: código incorrecto, se corrige siempre. Aviso: funciona pero puede dar problemas, se revisa. Primero el primer error, y se vuelve a validar.

## Relacionado
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Regla-CSS|Regla de CSS]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Cascada-Y-Especificidad|Cascada y especificidad]]
- Fuente: diapositivas de la UT2, apartados 2.7 a 2.12, 11, 12, 13, 14

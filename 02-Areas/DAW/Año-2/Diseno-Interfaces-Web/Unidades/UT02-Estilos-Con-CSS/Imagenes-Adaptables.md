---
tipo: apunte
ambito: daw/año-2/diseno-interfaces-web/unidades/ut02-estilos-con-css
estado: activo
fecha: 2026-11-21
resumen: "img { max-width: 100%; height: auto } evita que se salga; object-fit: cover rellena una caja sin deformar; srcset y sizes dejan al navegador elegir el archivo según la pantalla"
fuente: "Aula virtual de DIW (Helena Corroto), UT2 Estilos con CSS, diapositivas de los apartados 2.1 a 2.6, apartado 2.5 y 2.9"
aliases: ["Imágenes adaptables (CSS)"]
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

# Imágenes adaptables

**Parte de:** [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/_MOC|UT02 — Estilos con CSS]]

## Concepto

Una imagen adaptable nunca es más ancha que su contenedor (`max-width: 100%` con `height: auto`, que mantiene la proporción). `object-fit: cover` hace que rellene una caja de tamaño fijo **sin deformarse** (recorta). Y con `srcset` y `sizes` (apartado 2.9) se ofrecen varios tamaños del archivo para que el móvil no descargue una foto de 1600 px.

## Sintaxis

```css
img { max-width: 100%; height: auto; }
.foto-tarjeta { width: 100%; height: 200px; object-fit: cover; }
```
```html
<img src="img/cafe-800.jpg"
     srcset="img/cafe-400.jpg 400w, img/cafe-800.jpg 800w, img/cafe-1600.jpg 1600w"
     sizes="(min-width: 768px) 50vw, 100vw"
     alt="Taza de café sobre una mesa de madera">
```

## Ejemplo mínimo

```html
<div style="width: 300px"><img class="foto-tarjeta" src="cafe.jpg" alt="Capuchino"></div>
```
```css
.foto-tarjeta { width: 100%; height: 200px; object-fit: cover; }
```
Cómo verificarlo: la foto ocupa 300 × 200 sin deformarse. Con `srcset`, en F12 → Red (con la barra de dispositivos) se ve qué archivo descarga en cada ancho.

## Errores encontrados

- `width` y `height` fijos sin `object-fit`: la imagen se deforma.
- `srcset` sin `sizes`: el navegador supone que ocupa todo el ancho y puede bajar un archivo más grande del necesario.
- Olvidar el `alt` (UT0): el lector de pantalla no sabe qué hay.

## Cuándo usarlo frente a alternativas

- `max-width: 100%` en todas las imágenes (va en el reset); `object-fit` en miniaturas de tarjetas; `srcset` en fotos grandes de contenido.

## Preguntas de repaso
Regla para que ninguna imagen se salga de su contenedor;;`img { max-width: 100%; height: auto; }`
¿Para qué sirven `srcset` y `sizes`?;;`srcset` ofrece varios tamaños del archivo y `sizes` dice cuánto ocupará la imagen, para que el navegador descargue el adecuado.

## Relacionado
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Fondos-Y-Degradados|Fondos y degradados]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Media-Queries|Media queries]]
- Fuente: diapositivas de la UT2, apartados 2.1 a 2.6, 47; apartados 2.7 a 2.12, 28

---
tipo: apunte
ambito: daw/año-2/diseno-interfaces-web/unidades/ut02-estilos-con-css
estado: activo
fecha: 2026-11-21
resumen: "Las variables (--color) se declaran en :root y se usan con var(); redefinidas dentro de @media (prefers-color-scheme: dark) dan un tema oscuro automático sin tocar el resto del CSS"
fuente: "Aula virtual de DIW (Helena Corroto), UT2 Estilos con CSS, diapositivas de los apartados 2.1 a 2.6, apartado 2.6 y 2.7"
aliases: ["Variables CSS (custom properties)"]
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

# Variables CSS y modo oscuro

**Parte de:** [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/_MOC|UT02 — Estilos con CSS]]

## Concepto

Las **variables CSS** (*custom properties*) guardan un valor con nombre: se declaran con `--nombre` (normalmente en `:root`, para toda la página) y se usan con `var(--nombre)`. Siguen vivas en el navegador, así que se pueden redefinir: con la media query **`prefers-color-scheme: dark`** solo se cambian las variables y toda la web pasa a modo oscuro. Son la guía de estilo en código (apartado 2.7).

## Sintaxis

```css
:root {
  --fondo: #FAF3E8;
  --texto: #16213E;
  --color-acento: #F28C28;
}
@media (prefers-color-scheme: dark) {
  :root { --fondo: #16213E; --texto: #FAF3E8; }
}
body { background: var(--fondo); color: var(--texto); }
.boton { background: var(--color-acento, orange); }   /* segundo valor: reserva */
```

## Ejemplo mínimo

```html
<body><h1>Café Malasaña</h1><a class="boton" href="#">Reservar</a></body>
```
Con el CSS de arriba. Cómo verificarlo: F12 → ⋮ → Más herramientas → Renderizado → "Emular prefers-color-scheme: dark": cambian fondo y texto; el botón sigue igual porque su variable no se redefine.

## Errores encontrados

- **Repetir el mismo color 40 veces** en vez de una variable: cambiar la paleta es buscar y reemplazar ([[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Organizacion-Del-CSS|buenas prácticas]]).
- Confundirlas con las de Sass (`$color`): las de Sass desaparecen al compilar; las de CSS se pueden cambiar en el navegador y con JavaScript ([[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Sass-Variables-Y-Anidamiento|Sass]]).
- En el tema oscuro, comprobar de nuevo el contraste (UT1).

## Cuándo usarlo frente a alternativas

- Variables CSS para colores, tipografías y espaciados de la guía de estilo y para temas; Sass si además hace falta calcular al compilar.

## Preguntas de repaso
Declara una variable `--fondo` para toda la página y úsala en `body`;;`:root { --fondo: #FAF3E8; }` y `body { background: var(--fondo); }`
¿Cómo se hace un modo oscuro automático con variables?;;Redefiniendo las variables de `:root` dentro de `@media (prefers-color-scheme: dark) { … }`; el resto del CSS no cambia.

## Relacionado
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Hojas-Alternativas|Hojas alternativas]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Organizacion-Del-CSS|Organización del CSS]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Sass-Variables-Y-Anidamiento|Sass: variables y anidamiento]]
- Fuente: diapositivas de la UT2, apartados 2.1 a 2.6, 55; apartados 2.7 a 2.12, 8

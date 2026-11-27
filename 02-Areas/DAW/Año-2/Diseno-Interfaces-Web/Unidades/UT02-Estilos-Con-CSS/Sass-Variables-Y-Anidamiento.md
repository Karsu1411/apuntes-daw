---
tipo: apunte
ambito: daw/año-2/diseno-interfaces-web/unidades/ut02-estilos-con-css
estado: activo
fecha: 2026-11-21
resumen: "Sass es un preprocesador: se escribe .scss y se compila a .css (sass --watch); variables con $ que se sustituyen al compilar y reglas anidadas con & para el selector padre"
fuente: "Aula virtual de DIW (Helena Corroto), UT2 Estilos con CSS, diapositivas de los apartados 2.7 a 2.12, apartado 2.11"
aliases: ["Sass (variables y anidamiento)"]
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

# Sass: compilar, variables y anidamiento

**Parte de:** [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/_MOC|UT02 — Estilos con CSS]]

## Concepto

Un **preprocesador** añade a CSS lo que no tiene (o no tenía): variables, anidamiento, mixins, funciones y archivos parciales. **Sass** (sintaxis `.scss`) se escribe y se **compila** a un `.css` normal, que es el que se enlaza en el HTML. Las **variables** van con `$` y admiten operaciones (`$espacio * 2`); se sustituyen al compilar, así que en el navegador ya no existen (las [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Variables-CSS|variables CSS]] sí). El **anidamiento** escribe reglas dentro de reglas; `&` es el selector padre.

*[imagen no publicada]*

## Sintaxis

```bash
npm install -g sass
sass css/estilos.scss css/estilos.css                  # compilar una vez
sass --watch css/estilos.scss:css/estilos.css          # recompilar al guardar
```
```scss
$color-primario: #6F4E37;
$espacio: 8px;

nav {
  background: $color-primario;
  ul { display: flex; gap: 24px; }
  a {
    color: white;
    &:hover { text-decoration: underline; }   // & = el selector padre (nav a)
  }
}
.boton { padding: $espacio * 2; }
```

## Ejemplo mínimo

El `.scss` de arriba compila a:

```css
nav { background: #6F4E37; }
nav ul { display: flex; gap: 24px; }
nav a { color: white; }
nav a:hover { text-decoration: underline; }
.boton { padding: 16px; }
```
Cómo verificarlo: con `sass --watch`, cambia `$color-primario` y guarda: `estilos.css` se regenera y Live Server recarga. Sin instalar nada: sass-lang.com/playground.

## Errores encontrados

- **Enlazar el `.scss` en el HTML:** el navegador no lo entiende; se enlaza siempre el `.css` generado.
- **Editar el `.css` generado:** los cambios se pierden en la siguiente compilación.
- **Anidar más de tres niveles:** selectores largos y muy específicos ([[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Organizacion-Del-CSS|buenas prácticas]]).

## Cuándo usarlo frente a alternativas

- Sass en proyectos medianos o grandes y para personalizar Bootstrap; variables CSS para lo que cambie en el navegador (temas). Less es la misma idea (`@color`), hoy menos usado.

## Preguntas de repaso
Diferencia entre una variable de Sass (`$color`) y una de CSS (`--color`);;La de Sass se sustituye al compilar y no existe en el navegador; la de CSS sigue viva y se puede redefinir (media queries, JavaScript).
¿Qué significa `&` dentro de una regla anidada de Sass?;;El selector padre: `a { &:hover {…} }` compila a `a:hover`.

## Relacionado
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Sass-Parciales-Mixins-Y-Funciones|Sass: parciales, mixins y funciones]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/Variables-CSS|Variables CSS]]
- Fuente: diapositivas de la UT2, apartados 2.7 a 2.12, 46, 47, 48

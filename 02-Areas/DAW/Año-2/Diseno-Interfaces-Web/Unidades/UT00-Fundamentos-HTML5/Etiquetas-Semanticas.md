---
tipo: apunte
ambito: daw/año-2/diseno-interfaces-web/unidades/ut00-fundamentos-html5
estado: activo
fecha: 2026-11-21
resumen: "header, nav, main (uno), section (parte con título), article (se entiende solo), aside (complementario) y footer; div solo si ninguna encaja"
fuente: "Aula virtual de DIW (Helena Corroto), UT0 - HTML: temario «UT0 · Fundamentos de HTML5» y diapositivas, apartado 0.3"
aliases: ["HTML semántico"]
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

# Etiquetas semánticas

**Parte de:** [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/_MOC|UT00 — Fundamentos de HTML5]]

## Concepto

Las etiquetas **semánticas** dicen qué papel tiene cada bloque de la página. Mejoran la accesibilidad (saltar al menú o al contenido), el SEO y el mantenimiento. Prueba para elegir: "si copio este bloque en otra web, ¿se entiende solo?" Si sí, `article`; si es parte de algo mayor con título, `section`; si ninguna encaja y solo es diseño, `div`.

## Sintaxis

| Etiqueta | Contiene |
|---|---|
| `header` | Cabecera de la página o de una sección |
| `nav` | Menú de navegación principal |
| `main` | Contenido principal, uno por página |
| `section` | Parte temática con su propio título |
| `article` | Contenido que se entiende solo (noticia, producto, comentario) |
| `aside` | Contenido complementario |
| `footer` | Pie de la página o de una sección |

## Ejemplo mínimo

```html
<body>
    <header><h1>TecnoBlog</h1></header>
    <nav><ul><li><a href="index.html">Inicio</a></li></ul></nav>
    <main>
        <section>
            <h2>Últimas noticias</h2>
            <article><h3>Titular</h3><p>Texto.</p></article>
        </section>
    </main>
    <aside><h2>Lo más leído</h2></aside>
    <footer><p><small>&copy; 2026 TecnoBlog</small></p></footer>
</body>
```
Cómo verificarlo: el validador no da "Section lacks heading"; F12 → Accesibilidad muestra los puntos de referencia (*landmarks*).

## Errores encontrados

- `section` o `article` sin encabezado (aviso del validador).
- Dos `main`.
- `section` usado como un `div` cualquiera para dar estilo.

## Cuándo usarlo frente a alternativas

- Semántica siempre que una encaje; `div` solo para agrupar sin significado.

## Preguntas de repaso
¿`article` o `section`?;;`article` si el bloque se entiende solo fuera de la página (noticia, producto); `section` si es una parte de algo mayor con su propio título.

## Relacionado
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/Bloque-Y-En-Linea|Bloque y en línea]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/Accesibilidad-Basica|Accesibilidad básica]]
- Lecciones de HTML5 semántico

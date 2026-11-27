---
tipo: moc
ambito: daw/año-2/diseno-interfaces-web/unidades/ut00-fundamentos-html5
estado: activo
fecha: 2026-10-27
resumen: "Unidad de nivelación sin RA propio: índice de la UT00, HTML5 desde cero (plantilla, texto, semántica, listas, enlaces, imágenes, tablas, formularios, validación y accesibilidad), con una nota por concepto y ejercicios que los mezclan"
autoria: ia
revisado_ia: 
tags: []
cssclasses: [karsu, karsu-tipo-moc]
---

> [!info]- Guía: MOC
> Índice de un proyecto, área o subárea. Siempre **_MOC.md** en la raíz de su carpeta.
> Lista a mano los enlaces principales: son los que cuentan para el grafo.
> Las consultas de abajo se rellenan solas.
> **resumen:** qué es este ámbito, en una línea.
> Un MOC principal (raíz de un proyecto o área) sale sin línea Parte de.

# UT00 — Fundamentos de HTML5

**Parte de:** [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/_MOC|Unidades]]

## Descripción

Unidad instrumental de nivelación: no tiene RA propio porque el currículo da HTML por sabido desde Lenguajes de Marcas de 1º, pero prepara la base de RA1 (maquetación y plantillas), RA2 (CSS), RA4 (multimedia) y RA5 (HTML semántico y accesible). La web que se hace en la práctica en grupo es la que se sigue usando el resto del curso.

Cada concepto tiene su nota, pensada como documentación para consultar al maquetar: qué es, sintaxis, ejemplo mínimo con cómo verificarlo, errores (con la accesibilidad), cuándo usarlo y 1–2 tarjetas (`flashcards/diw`). Principio de toda la unidad: cada etiqueta se elige por lo que el contenido **es**, no por cómo se ve.

## Estado actual

Convertida al formato por concepto el 2026-11-21 (antes, una sola nota `formato/clase` del 2026-10-27, revisada contra el temario el 2026-10-30): 16 notas de concepto. Arranca el tramo 1 del plan de estudio (desde el 1-12), con el diagnóstico: si el ejercicio 3 sale sin mirar en menos de 10 minutos, pasa directamente a la cola.

## Enlaces clave

**Qué es y cómo se escribe**
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/Que-Es-HTML|Qué es HTML]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/Anatomia-De-Etiquetas|Anatomía de etiquetas]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/Plantilla-HTML5|Plantilla de HTML5]]

**Texto y estructura**
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/Etiquetas-De-Texto|Etiquetas de texto]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/Bloque-Y-En-Linea|Bloque y en línea]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/Entidades-HTML|Entidades]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/Etiquetas-Semanticas|Etiquetas semánticas]]

**Listas, enlaces e imágenes**
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/Listas-HTML|Listas]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/Enlaces-Y-Rutas|Enlaces y rutas]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/Imagenes-HTML|Imágenes]]

**Tablas y formularios**
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/Tablas-HTML|Tablas]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/Formularios-HTML|Formularios]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/Tipos-De-Input|Tipos de input]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/Validacion-Nativa|Validación nativa]]

**Calidad**
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/Validador-Y-Buenas-Practicas|Validador del W3C y buenas prácticas]]
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/Accesibilidad-Basica|Accesibilidad básica]]

## En mi entorno

- Editor: Neovim con LazyVim en lugar de VS Code y Live Server, según la decisión del 2026-10-06. Equivalencias: snippet `html5` por `!` + Tab, `:!xdg-open %` y F5 por Live Server.
- Los ejercicios y prácticas van en `~/dev/daw/diseno-interfaces/`.
- Herramientas del temario: VS Code con Live Server, Chrome o Firefox (F12) y `validator.w3.org`.

## Ejercicios

En `~/dev/daw/diseno-interfaces/ejercicios/ut00/`, con Neovim; se abre con `xdg-open index.html` y se recarga con F5. Cada uno termina pasando el validador del W3C. Cada ejercicio mezcla varios conceptos. Al menos 10 minutos de intento antes de abrir la solución.

**1. Horario con celdas combinadas (fácil).** *Mezcla: [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/Tablas-HTML|tablas]], [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/Accesibilidad-Basica|accesibilidad]].* Crea `horario.html` con una tabla del horario de los martes y viernes de DAW2V de 15:05 a 17:50 (horario): `caption`, `thead` con las columnas Hora, Martes y Viernes, y `th scope="row"` en cada hora. El martes, Diseño de Interfaces ocupa las tres horas en una sola celda (`rowspan`). Añade un `tfoot` con una celda que ocupe toda la fila con el texto "Aula IF13".

> [!success]- Solución
> ```html
> <table>
>     <caption>Horario DAW2V: martes y viernes, primeras horas</caption>
>     <thead>
>         <tr>
>             <th scope="col">Hora</th>
>             <th scope="col">Martes</th>
>             <th scope="col">Viernes</th>
>         </tr>
>     </thead>
>     <tbody>
>         <tr>
>             <th scope="row">15:05</th>
>             <td rowspan="3">Diseño de Interfaces</td>
>             <td>Itinerario Personal</td>
>         </tr>
>         <tr>
>             <th scope="row">16:00</th>
>             <!-- sin celda del martes: la ocupa el rowspan -->
>             <td>Itinerario Personal</td>
>         </tr>
>         <tr>
>             <th scope="row">16:55</th>
>             <td>Digitalización</td>
>         </tr>
>     </tbody>
>     <tfoot>
>         <tr>
>             <td colspan="3">Aula IF13</td>
>         </tr>
>     </tfoot>
> </table>
> ```
> Comprobación: cuenta las celdas de cada fila del `tbody`. La primera tiene tres; las otras dos, solo dos, porque el `rowspan` ya ocupa la columna del martes.

**2. Formulario con validación nativa (medio).** *Mezcla: [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/Formularios-HTML|formularios]], [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/Tipos-De-Input|tipos de input]], [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/Validacion-Nativa|validación nativa]].* Crea `reserva.html` con un formulario de reserva de mesa (`action="#"`, `method="post"`) en dos `fieldset`: "Tus datos" (nombre obligatorio de al menos 3 caracteres, email obligatorio, teléfono) y "La reserva" (fecha obligatoria, número de personas entre 1 y 8, turno comida o cena con `radio`, alergias con tres `checkbox` y comentarios en `textarea`). Prueba a enviarlo vacío y con 9 personas: el navegador tiene que impedirlo sin una línea de JavaScript.

> [!success]- Solución
> ```html
> <form action="#" method="post">
>     <fieldset>
>         <legend>Tus datos</legend>
>         <label for="nombre">Nombre *</label>
>         <input type="text" id="nombre" name="nombre" required minlength="3">
>         <label for="email">Correo electrónico *</label>
>         <input type="email" id="email" name="email" required>
>         <label for="tel">Teléfono</label>
>         <input type="tel" id="tel" name="tel">
>     </fieldset>
>     <fieldset>
>         <legend>La reserva</legend>
>         <label for="fecha">Fecha *</label>
>         <input type="date" id="fecha" name="fecha" required>
>         <label for="personas">Personas</label>
>         <input type="number" id="personas" name="personas" min="1" max="8" value="2">
>         <p>Turno:</p>
>         <input type="radio" id="comida" name="turno" value="comida" checked>
>         <label for="comida">Comida</label>
>         <input type="radio" id="cena" name="turno" value="cena">
>         <label for="cena">Cena</label>
>         <p>Alergias:</p>
>         <input type="checkbox" id="gluten" name="alergias" value="gluten">
>         <label for="gluten">Gluten</label>
>         <input type="checkbox" id="lactosa" name="alergias" value="lactosa">
>         <label for="lactosa">Lactosa</label>
>         <input type="checkbox" id="frutos" name="alergias" value="frutos-secos">
>         <label for="frutos">Frutos secos</label>
>         <label for="comentarios">Comentarios</label>
>         <textarea id="comentarios" name="comentarios" rows="4"></textarea>
>     </fieldset>
>     <button type="submit">Reservar</button>
> </form>
> ```
> Claves: los dos `radio` comparten `name="turno"` (solo se marca uno); los `checkbox` comparten `name` pero se pueden marcar varios; cada `label for` coincide con un `id` único. Haz clic en el texto de cada etiqueta: tiene que activar su campo.

**3. Sitio de tres páginas con rutas relativas (medio-alto, el que mezcla toda la unidad).** *Mezcla: [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/Plantilla-HTML5|plantilla]], [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/Etiquetas-Semanticas|semántica]], [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/Listas-HTML|listas]], [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/Enlaces-Y-Rutas|enlaces y rutas]], [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/Imagenes-HTML|imágenes]], [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT00-Fundamentos-HTML5/Validador-Y-Buenas-Practicas|validador]].* Crea esta estructura y enlaza todo con rutas relativas:

```text
mini-web/
├── index.html
├── img/logo.svg
└── paginas/
    ├── carta.html
    └── contacto.html
```

Las tres páginas comparten `header` (el logo enlaza a la portada, con un `alt` que lo diga), `nav` con lista y `footer`. En `contacto.html`, un enlace `mailto:`, otro `tel:`, un enlace externo a un mapa que se abra en pestaña nueva y un "Volver arriba" que lleve al `header` con un `id`. Comprueba cada enlace a mano.

> [!success]- Solución
> Rutas desde `index.html`: `img/logo.svg`, `paginas/carta.html`, `paginas/contacto.html`.
> Rutas desde `paginas/carta.html`: `../img/logo.svg`, `../index.html`, `contacto.html`.
> ```html
> <!-- paginas/contacto.html -->
> <header id="arriba">
>     <a href="../index.html">
>         <img src="../img/logo.svg" alt="Mini Web - Volver al inicio" width="120" height="60">
>     </a>
> </header>
> <nav>
>     <ul>
>         <li><a href="../index.html">Inicio</a></li>
>         <li><a href="carta.html">Carta</a></li>
>         <li><a href="contacto.html">Contacto</a></li>
>     </ul>
> </nav>
> <main>
>     <h1>Contacto</h1>
>     <p><a href="mailto:info@ejemplo.com">Escríbenos un correo</a></p>
>     <p><a href="tel:+34910000000">Llámanos al 910 000 000</a></p>
>     <p><a href="https://www.openstreetmap.org" target="_blank" rel="noopener">Cómo llegar (mapa, pestaña nueva)</a></p>
>     <p><a href="#arriba">Volver arriba</a></p>
> </main>
> ```
> Error típico: copiar el `header` de `index.html` a `paginas/` sin añadir `../`. El logo deja de verse y los enlaces dan "archivo no encontrado".

### Variantes para la cola de ejercicios

El ejercicio 3 es el que mezcla toda la unidad. Cuando la unidad se cierre (vía desde cero, fase 4), entra en la cola del plan de estudio y cada repetición rehace sin mirar la variante siguiente (Método de código, fase 5).

1. **+1 día:** el ejercicio 3 tal cual, desde una carpeta vacía.
2. **+3 días:** añade a `carta.html` una tabla de precios con `caption`, `thead` y un `rowspan`, y a `contacto.html` el formulario de reserva del ejercicio 2.
3. **+7 días:** una cuarta página `paginas/blog/entrada.html` (dos niveles: `../../`), con `article`, `figure` y `figcaption`, y una lista de definiciones.
4. **+21 días:** la misma mini-web con estilos (UT02): una hoja externa común para las cuatro páginas.
5. **Cada 21 días después:** una mini-web nueva de otra temática, validada sin errores y recorrida solo con el teclado.

## Dudas / por aclarar

- Resuelta (revisión del aula del 2026-11-17): grupo asignado, **Grupo 2**, con Asier y Santiago; la Práctica HTML consta "Enviado para calificar".
- La prueba diagnóstica del temario remite a un "solucionario para la docente al final del documento" que no está en la copia del aula. Las respuestas se deducen de los apuntes (1 a, 2 b, 3 c, 4 c, 5 b, 6 c, 7 b, 8 c, 9 b, 10 b); no hace falta preguntarlo.

## Material de clase

- temario, diapositivas 0.0–0.4, diapositivas 0.5–0.8, enunciado de la Práctica 1 y enunciado de la Práctica HTML en grupo (referencia)

### Autoevaluación del temario

Prueba diagnóstica (15 minutos recomendados), con la respuesta deducida de los apuntes:

1. ¿Qué significa HTML? **HyperText Markup Language** (no *High Technology Modern Language*, *HyperText Machine Language* ni *Home Tool Markup Language*).
2. ¿Dónde va lo que se ve? **Dentro de `body`**.
3. ¿Qué hace que tildes y ñ se vean bien? **`<meta charset="UTF-8">`** (no `viewport` ni `lang`).
4. ¿Cuál no tiene cierre? **`img`** (frente a `p`, `a`, `li`).
5. ¿Menú principal? **`nav`** (no `menu`, `header` ni `aside`).
6. ¿Receta con pasos en orden? **`ol`**.
7. Desde `paginas/servicios.html` a `img/logo.png`: **`../img/logo.png`**.
8. ¿Atributo que describe la imagen? **`alt`** (no `title`, `src` ni `caption`).
9. ¿Celda que ocupa dos columnas? **`colspan="2"`**.
10. ¿Qué activa un campo al pulsar su `label`? **El `for` del `label` igual al `id` del `input`**.

Glosario del temario: **atributo**, **elemento**, **etiqueta**, **etiqueta vacía**, **entidad** (código para caracteres reservados o especiales), **indentar** (sangrar para ver qué está dentro de qué), **navegador** (Chrome, Firefox, Edge, Safari), **ruta absoluta** (empieza por `https://`), **ruta relativa** (desde el archivo actual), **semántica**, **SEO** (*Search Engine Optimization*), **validar** y **W3C**.

### Apuntes originales de clase

Texto de la sección del aula virtual (2026-10-27), tal cual. No hay volcado propio de clase.

```text
UT0 - HTML
Temario UT0 - Fundamentos HTML
Presentaciones
Diapositivas UT0 (0-4)
Diapositivas UT0 (5-8)
Ejercicios/Prácticas Individuales
Práctica 1
Entrega Práctica 1
Apertura: viernes, 2 de octubre de 2026, 00:00
Cierre: martes, 6 de octubre de 2026, 23:59
Proyecto Pareja/Grupo
Formación Parejas/Grupos
Abierto: martes, 6 de octubre de 2026, 17:29
Cierra: jueves, 8 de octubre de 2026, 23:59
Práctica HTML
Apertura: martes, 6 de octubre de 2026, 00:00
Cierre: viernes, 23 de octubre de 2026, 23:59
```

## Contenido de la unidad
```dataview
TABLE WITHOUT ID file.link AS "Nota", resumen
WHERE file.folder = this.file.folder AND file.path != this.file.path
SORT file.name ASC
```

## Relacionado
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT01-Planificacion-Diseno-Interfaz-Web/_MOC|UT01 — Planificación y diseño de la interfaz web]]: el diseño y la maquetación de esta misma web
- [[02-Areas/DAW/Año-2/Diseno-Interfaces-Web/Unidades/UT02-Estilos-Con-CSS/_MOC|UT02 — Estilos con CSS]]
- Lecciones de HTML5 semántico y el enunciado de la Práctica 1
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT01-Introduccion-Al-Entorno-Cliente/_MOC|UT01 de DWEC]]: el papel de HTML, CSS y JavaScript en el navegador

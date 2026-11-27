---
tipo: moc
ambito: daw/año-2/dw-entorno-cliente/unidades/ut01-introduccion-al-entorno-cliente
estado: activo
fecha: 2026-10-27
resumen: "RA1 (10 %): índice de la UT01, dónde se ejecuta el código de una web, qué hace el navegador, el papel de HTML, CSS y JavaScript, cómo se integra un script y las herramientas para probar y depurar, con una nota por concepto"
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

# UT01 — Introducción al entorno cliente

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/_MOC|Unidades]]

## Descripción

Una aplicación web se reparte entre dos sitios: el navegador del usuario, que pinta la interfaz y ejecuta JavaScript para responder al momento, y el servidor, que guarda los datos y hace lo que no se puede confiar al cliente. HTML, CSS y JavaScript cumplen cada uno un papel, y las DevTools permiten ver qué está pasando en cada capa en vez de adivinarlo.

El RA1 pesa un 10 % del módulo. Dentro del RA: actividad 1 (10 %), actividad 2 (10 %), práctica integradora (30 %) y examen individual en papel (50 %).

| CE | Qué hay que demostrar |
|---|---|
| a | Diferenciar ejecución en servidor y en cliente |
| b | Identificar capacidades y mecanismos de ejecución del navegador |
| c | Reconocer los principales lenguajes del entorno cliente |
| d | Explicar particularidades, ventajas e inconvenientes de los scripts |
| e | Comprender cómo se integran HTML y los lenguajes de programación |
| f | Reconocer y valorar herramientas de programación y prueba |

Tareas: actividad 1 (analizar con Network una web real; ejemplo resuelto), actividad 2 (integrar un `app.js` externo y comprobarlo con DevTools; guía de preparación) y práctica integradora (diagnosticar y corregir una página que no funciona).

Cada concepto tiene su nota, pensada como documentación para consultar al programar: qué es, sintaxis, ejemplo mínimo, errores, cuándo usarlo y 1–2 tarjetas (`flashcards/dwec`).

## Estado actual

Convertida al formato por concepto el 2026-11-21 (antes, una sola nota `formato/clase` del 2026-10-27): 9 notas de concepto. Primera unidad del tramo 2 del plan de estudio (DWEC, después de Python).

## Enlaces clave

**Dónde se ejecuta**
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT01-Introduccion-Al-Entorno-Cliente/Cliente-Y-Servidor|Cliente y servidor]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT01-Introduccion-Al-Entorno-Cliente/Navegador-Como-Plataforma|El navegador como plataforma]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT01-Introduccion-Al-Entorno-Cliente/DOM|DOM]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT01-Introduccion-Al-Entorno-Cliente/Seguridad-Del-Codigo-Cliente|Ventajas y riesgos del código cliente]]

**Scripts en la página**
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT01-Introduccion-Al-Entorno-Cliente/HTML-CSS-Y-JavaScript|HTML, CSS y JavaScript]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT01-Introduccion-Al-Entorno-Cliente/Integrar-Scripts|Integrar scripts en HTML]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT01-Introduccion-Al-Entorno-Cliente/Programacion-Dirigida-Por-Eventos|Programación dirigida por eventos]]

**Herramientas**
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT01-Introduccion-Al-Entorno-Cliente/DevTools|DevTools y herramientas de trabajo]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT01-Introduccion-Al-Entorno-Cliente/Probar-Y-Depurar|Probar y depurar]]

## En mi entorno

- En clase: VS Code + Live Server + DevTools de Chrome o Edge.
- En el portátil: VS Code (`code`) o Neovim, y Firefox o Chromium. Sin Live Server, basta con un servidor local desde la carpeta del proyecto: `python3 -m http.server 8000` y abrir `http://localhost:8000`. Abrir el HTML con doble clic (`file://`) también funciona para estos ejercicios, pero no enseña peticiones HTTP en Network.
- Para probar JavaScript suelto sin navegador: `node archivo.js` (Node 26 instalado con mise).
- Carpeta de trabajo según la convención `~/dev/daw/<asignatura>/<práctica>`: `~/dev/daw/entorno-cliente/ejercicios/ut01/`.

## Ejercicios

En `~/dev/daw/entorno-cliente/ejercicios/ut01/`, servido con `python3 -m http.server 8000` desde esa carpeta. Cada ejercicio mezcla varios conceptos. Al menos 10 minutos de intento antes de abrir la solución.

**1. Script externo con `defer` (fácil, el que mezcla toda la unidad).** *Mezcla: [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT01-Introduccion-Al-Entorno-Cliente/Integrar-Scripts|integrar scripts]], [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT01-Introduccion-Al-Entorno-Cliente/HTML-CSS-Y-JavaScript|HTML, CSS y JavaScript]], [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT01-Introduccion-Al-Entorno-Cliente/Programacion-Dirigida-Por-Eventos|eventos]], [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT01-Introduccion-Al-Entorno-Cliente/DOM|DOM]].* Crea `index.html`, `estilos.css` y `app.js`. La página tiene un botón "Cambiar tema" y un párrafo. Al pulsar el botón, `app.js` cambia el texto del párrafo y añade o quita una clase CSS `oscuro` en el `<body>`, y escribe en Console qué tema queda. Enlaza el script en el `<head>` con `defer`. Después quita el `defer` y explica qué falla.

> [!success]- Solución
> ```html
> <!DOCTYPE html>
> <html lang="es">
> <head>
>   <meta charset="UTF-8">
>   <link rel="stylesheet" href="estilos.css">
>   <script src="app.js" defer></script>
> </head>
> <body>
>   <button id="tema">Cambiar tema</button>
>   <p id="estado">Tema claro</p>
> </body>
> </html>
> ```
> ```css
> /* estilos.css */
> .oscuro { background: #222; color: #eee; }
> ```
> ```js
> // app.js
> const boton = document.querySelector("#tema");
> const estado = document.querySelector("#estado");
> boton.addEventListener("click", () => {
>   document.body.classList.toggle("oscuro");
>   const oscuro = document.body.classList.contains("oscuro");
>   estado.textContent = oscuro ? "Tema oscuro" : "Tema claro";
>   console.log("Tema actual:", estado.textContent);
> });
> ```
> Sin `defer`, el script se ejecuta antes de que exista el botón: `document.querySelector("#tema")` devuelve `null` y Console muestra `TypeError: Cannot read properties of null (reading 'addEventListener')` (Chromium) o `boton is null` (Firefox).

**2. 404 frente a error de JavaScript (medio).** *Mezcla: [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT01-Introduccion-Al-Entorno-Cliente/Probar-Y-Depurar|probar y depurar]], [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT01-Introduccion-Al-Entorno-Cliente/DevTools|DevTools]].* Con el proyecto del ejercicio 1, provoca dos fallos por separado y, para cada uno, apunta qué herramienta lo muestra, qué mensaje sale y cuál es la consecuencia: (a) renombra `app.js` a `principal.js` sin cambiar el HTML; (b) deja el nombre bien pero cambia en `app.js` el selector a `#temas`.

> [!success]- Solución
> - **(a)** Network: `app.js` con estado **404** (tipo `script`). Console puede mostrar también el aviso de que el recurso no se cargó, pero la causa está en Network. Consecuencia: el script no se ejecuta y el botón no hace nada.
> - **(b)** Network: `app.js` con **200**, se cargó bien. Console: `TypeError` al llamar a `addEventListener` sobre `null`, en la línea del selector. Consecuencia: el script se para en esa línea y no registra el evento.
> - Regla: si el recurso no llega, Network; si llega pero falla al ejecutarse, Console.

**3. Breakpoint paso a paso (fácil).** *Mezcla: [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT01-Introduccion-Al-Entorno-Cliente/Probar-Y-Depurar|breakpoints]], [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT01-Introduccion-Al-Entorno-Cliente/Programacion-Dirigida-Por-Eventos|eventos]].* Añade a `app.js` un contador de clics (`let clics = 0;` y `clics++` dentro del evento, mostrando el valor en el párrafo). En Sources, pon un breakpoint en la línea del `clics++`, pulsa el botón tres veces y, en cada parada, mira el valor de `clics` en el panel de ámbito (*Scope*) antes y después de "Step over". Anota los valores.

> [!success]- Solución
> ```js
> let clics = 0;
> document.querySelector("#tema").addEventListener("click", () => {
>   clics++;                                  // ← breakpoint aquí
>   document.querySelector("#estado").textContent = `Clics: ${clics}`;
> });
> ```
> En cada parada, antes del "Step over" `clics` vale 0, 1 y 2; después, 1, 2 y 3. La ejecución solo se detiene al hacer clic, porque el código del evento no corre hasta que ocurre el evento.

### Variantes para la cola de ejercicios

El ejercicio 1 es el que mezcla toda la unidad. Cuando la unidad se cierre (vía desde cero, fase 4), entra en la cola del plan de estudio y cada repetición rehace sin mirar la variante siguiente (Método de código, fase 5).

1. **+1 día:** el ejercicio 1 tal cual, desde una carpeta vacía, y explica por escrito qué pasa sin `defer`.
2. **+3 días:** añade un segundo botón que restablezca el tema claro y un contador de cambios; provoca y explica un 404 y un `TypeError` (ejercicio 2) sin mirar la solución.
3. **+7 días:** el tema elegido se recuerda al recargar con `localStorage` (UD3) y se depura con un breakpoint la lectura al cargar.
4. **+21 días:** reescribe la explicación de la variante 1 como respuesta de examen: elemento concreto, qué ocurre y por qué, para tres fallos distintos.
5. **Cada 21 días después:** diagnostica una página rota que no hayas escrito tú (la práctica integradora de la UD1 o una de otra unidad) solo con DevTools.

## Dudas / por aclarar

 → Preguntas para el profesor
- Los apuntes reparten el RA1 en 10 + 10 + 80 % (la programación) y el aula en 10 + 10 + 30 + 50 %: se entiende que el 80 % se divide en integradora y examen, como explica el cronograma. → Preguntas para el profesor

## Cómo lo aplico

Antes de tocar código cuando algo no funciona: Network (¿se cargó todo? ¿algún 404?), luego Console (¿algún error en rojo?, ¿qué línea?), luego Elements (¿el DOM es el que espero?) y, si hace falta, un breakpoint en Sources. Al diseñar cualquier funcionalidad, decidir primero qué va en el cliente y qué tiene que comprobar el servidor. Es lo mismo que la arquitectura de tres capas de [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT01-Arquitecturas-Y-Tecnologias-De-Servidor/_MOC|UT01 de DWES]], vista desde el navegador.

## Material de clase

- apuntes (HTML original) y apuntes impresos en PDF, guía de errores del examen

### Apuntes originales de clase

Texto de la sección en el aula virtual (2026-10-27), tal cual. No hay volcado propio de clase.

```text
1 · UD1 — Introducción al entorno cliente
UD 1 - Introduccion_entorno_cliente
Resultado final de la evaluación de UD1
La distribución quedaría:
UD1 Actividad 1 → 10 %
28/09: UD1 Actividad 2 → 10 %
30/09: Práctica integradora → 30 %
05/10: Examen → 50 %
Total = 100 % del RA1.
Ejemplo resuelto
UD1 Actividad 1
Apertura: miércoles, 23 de septiembre de 2026, 00:00
Cierre: viernes, 25 de septiembre de 2026, 21:00
¡Importante!
Todas las actividades deben entregarse antes de la próxima clase. Se dará la posibilidad de entrega extemporánea pero con una penalización de 1.5 puntos sobre la nota que obtengan.
Ayuda preparación Actividad dos
UD1 Actividad 2
Apertura: domingo, 27 de septiembre de 2026, 00:00
Cierre: viernes, 2 de octubre de 2026, 21:00
Sigue las instrucciones de la tarea adjunta.
Práctica integradora
Apertura: miércoles, 30 de septiembre de 2026, 00:00
Cierre: viernes, 2 de octubre de 2026, 23:00
Está práctica viene a complementar el examen de la UD1
Examen UD1-RA1
Apertura: jueves, 8 de octubre de 2026, 00:00
Cierre: jueves, 8 de octubre de 2026, 21:00
Hoy 5 de octubre examen UD1
Dispondrán de un mínimo de 50 minutos.
El examen es en papel.
¡Suerte!
Guía rápida de errores examen UD1
Usen este archivo para revisar los errores que cometieron en el examen.
```

## Contenido de la unidad
```dataview
TABLE WITHOUT ID file.link AS "Nota", resumen
WHERE file.folder = this.file.folder AND file.path != this.file.path
SORT file.name ASC
```

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/_MOC|UT02 — Manejo del lenguaje de entorno cliente]]: empezar a escribir JavaScript
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT01-Arquitecturas-Y-Tecnologias-De-Servidor/_MOC|UT01 de DWES]]: el mismo ciclo petición-respuesta visto desde el servidor

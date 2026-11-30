---
tipo: moc
ambito: daw/año-2/dw-entorno-cliente/unidades/ut03-objetos-predefinidos-del-lenguaje
estado: activo
fecha: 2026-10-27
resumen: "RA3 (10 %): índice de la UT03, objetos predefinidos de JavaScript (String, Number, Math, Date) y del navegador (window, document, location, navigator, history, almacenamiento y ventanas), con una nota por concepto y ejercicios que los mezclan"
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

# UT03 — Objetos predefinidos del lenguaje

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/_MOC|Unidades]]

## Descripción

En la UD2 se aprendió a escribir instrucciones; en la UD3, a aprovechar los **objetos que JavaScript y el navegador ya traen**: para texto, números y fechas (String, Number, Math, Date) y para la ventana, el documento, la URL, el historial, el almacenamiento y otras ventanas. El profesor la da comprimida (unos 14 períodos frente a los 30 de la programación) y prioriza lo que se usará en la UD5–UD7.

- **RA3**, 10 % del módulo. Sesiones previstas: 26, 28 y 30 oct.; 4, 6, 11 y 13 nov.
- **Evaluación según el aula:** prácticas de aula de objetos nativos (10 %) y de objetos del navegador (10 %), en un cuestionario unificado; **integradora, 30 %** (cuestionario de 60 minutos: 20 preguntas tipo test sobre fragmentos de código y 6 de desarrollo breve, sin apuntes); y **examen, 50 %**, un cuestionario aparte ("DWEC_UD3_RA3_Examen 50%", visto en el aula el 2026-11-25).

| CE | Qué debe demostrar | Nota |
|---|---|---|
| a | Identificar objetos predefinidos | [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT03-Objetos-Predefinidos-Del-Lenguaje/Objetos-Propiedades-Y-Metodos\|Objetos]], String, Number, Math, Date |
| b | Analizar objetos relativos a ventanas y documentos | window, document, location... |
| c | Usar objetos predefinidos para modificar navegador y documento | document, location |
| d | Generar texto y etiquetas desde código | [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT03-Objetos-Predefinidos-Del-Lenguaje/Generar-Contenido\|Generar contenido]] |
| e | Interactuar con el usuario | [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT03-Objetos-Predefinidos-Del-Lenguaje/Dialogos-Alert-Confirm-Prompt\|alert, confirm y prompt]] |
| f | Utilizar documentos con varias ventanas | [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT03-Objetos-Predefinidos-Del-Lenguaje/Ventanas-Secundarias\|Ventanas secundarias]] |
| g | Almacenar y recuperar información | [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT03-Objetos-Predefinidos-Del-Lenguaje/LocalStorage-Y-SessionStorage\|localStorage y sessionStorage]] |
| h | Depurar y documentar código | [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT03-Objetos-Predefinidos-Del-Lenguaje/Depurar-Objetos\|Depurar objetos]] |

Cada concepto tiene su nota, pensada como documentación para consultar al programar: qué es, sintaxis, ejemplo mínimo (los que no necesitan navegador, comprobados con `node`), errores, cuándo usarlo y 1–2 tarjetas (`flashcards/dwec`).

## Estado actual

Convertida al formato por concepto el 2026-11-21 desde los apuntes interactivos (antes, un esqueleto con el cronograma): 13 notas de concepto. En clase ya se está en la UD4; esta unidad va en el tramo 2 del plan de estudio, justo antes de la UD4.

## Enlaces clave

**Tema 1 · Qué es un objeto**
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT03-Objetos-Predefinidos-Del-Lenguaje/Objetos-Propiedades-Y-Metodos|Objetos, propiedades y métodos]]

**Tema 2 · Objetos nativos**
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT03-Objetos-Predefinidos-Del-Lenguaje/Objeto-String|String]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT03-Objetos-Predefinidos-Del-Lenguaje/Objeto-Number|Number]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT03-Objetos-Predefinidos-Del-Lenguaje/Objeto-Math|Math]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT03-Objetos-Predefinidos-Del-Lenguaje/Objeto-Date|Date]]

**Tema 3 · Objetos del navegador**
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT03-Objetos-Predefinidos-Del-Lenguaje/Objeto-Window|window]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT03-Objetos-Predefinidos-Del-Lenguaje/Objeto-Document|document]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT03-Objetos-Predefinidos-Del-Lenguaje/Location-Navigator-E-History|location, navigator e history]]

**Tema 4 · Usuario y contenido**
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT03-Objetos-Predefinidos-Del-Lenguaje/Dialogos-Alert-Confirm-Prompt|alert, confirm y prompt]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT03-Objetos-Predefinidos-Del-Lenguaje/Generar-Contenido|Generar contenido en la página]]

**Temas 5 a 7 · Almacenamiento, ventanas y depuración**
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT03-Objetos-Predefinidos-Del-Lenguaje/LocalStorage-Y-SessionStorage|localStorage y sessionStorage]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT03-Objetos-Predefinidos-Del-Lenguaje/Ventanas-Secundarias|Ventanas secundarias]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT03-Objetos-Predefinidos-Del-Lenguaje/Depurar-Objetos|Depurar objetos]]

## En mi entorno

- Los objetos nativos (String, Number, Math, Date) se prueban con `node archivo.js`; los del navegador necesitan página: `index.html` + `app.js` con `defer`, servidos con `python3 -m http.server 8000` (con `file://`, `location.hostname` sale vacío y las ventanas y el almacenamiento se comportan distinto).
- F12 → Application → Local Storage / Session Storage para ver y borrar las claves.
- El laboratorio del aula pide VS Code con Live Server; aquí basta servir su carpeta con `python3 -m http.server 8000` y abrir `http://localhost:8000/2026-11-18-laboratorio-ud3-errores-frecuentes.html` (el original no se guarda: se descarga del aula).
- Carpeta: `~/dev/daw/entorno-cliente/ejercicios/ut03/`.

## Ejercicios

Cada ejercicio mezcla varios conceptos. Ejercicios propios, distintos de la práctica guiada del material ("Panel de diagnóstico") y de las tareas evaluables. Predecir antes de ejecutar; al menos 10 minutos de intento antes de abrir la solución.

**1. Ficha de producto (fácil).** *Mezcla: [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT03-Objetos-Predefinidos-Del-Lenguaje/Objeto-String|String]], [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT03-Objetos-Predefinidos-Del-Lenguaje/Objeto-Number|Number]], [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT03-Objetos-Predefinidos-Del-Lenguaje/Objeto-Math|Math]].* Con `const nombre = "  teclado mecánico  "` y `const precio = 49.999`, muestra con `node`: el nombre sin espacios y en mayúsculas, cuántos caracteres tiene ya limpio, si contiene "mec", sus 7 primeras letras, el precio con dos decimales seguido de " €", el precio redondeado hacia arriba y hacia abajo, y un código de producto "TEC-" seguido de un número aleatorio de 1000 a 9999.

> [!success]- Solución
> ```js
> const nombre = "  teclado mecánico  ";
> const precio = 49.999;
> const limpio = nombre.trim();
> console.log(limpio.toUpperCase(), limpio.length, limpio.includes("mec"), limpio.slice(0, 7));
> console.log(precio.toFixed(2) + " €", Math.ceil(precio), Math.floor(precio));
> const codigo = "TEC-" + (Math.floor(Math.random() * 9000) + 1000);
> console.log(codigo);
> ```
> Salida: `TECLADO MECÁNICO 16 true teclado`, `50.00 € 50 49` y un código entre `TEC-1000` y `TEC-9999`. `Math.random() * 9000` da 0 a 8999,99…; con `floor` y `+ 1000`, 1000 a 9999.

**2. Cuenta atrás al examen (medio).** *Mezcla: [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT03-Objetos-Predefinidos-Del-Lenguaje/Objeto-Date|Date]], [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT03-Objetos-Predefinidos-Del-Lenguaje/Objeto-Math|Math]], condicionales de la UT02.* Con `const hoy = new Date(2026, 10, 21)` (fija, para poder comprobarlo) y el examen el 27 de noviembre de 2026, muestra la fecha del examen en formato español, el número de mes **tal como lo entendemos** (11), cuántos días faltan (la diferencia entre dos `Date` da milisegundos) y un mensaje: "¡Es hoy!", "Queda menos de una semana" o "Hay tiempo".

> [!success]- Solución
> ```js
> const hoy = new Date(2026, 10, 21);
> const examen = new Date(2026, 10, 27);       // mes 10 = noviembre
> const MS_POR_DIA = 1000 * 60 * 60 * 24;
> const dias = Math.round((examen - hoy) / MS_POR_DIA);
> console.log(examen.toLocaleDateString("es-ES"), "· mes", examen.getMonth() + 1, "· faltan", dias, "días");
> if (dias === 0) {
>   console.log("¡Es hoy!");
> } else if (dias < 7) {
>   console.log("Queda menos de una semana");
> } else {
>   console.log("Hay tiempo");
> }
> ```
> Salida: `27/11/2026 · mes 11 · faltan 6 días` y `Queda menos de una semana`. `Math.round` evita errores de una hora con el cambio de horario.

**3. Bloc de notas del navegador (medio-alto, el que mezcla toda la unidad).** *Mezcla: [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT03-Objetos-Predefinidos-Del-Lenguaje/LocalStorage-Y-SessionStorage|localStorage y sessionStorage]], [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT03-Objetos-Predefinidos-Del-Lenguaje/Dialogos-Alert-Confirm-Prompt|prompt y confirm]], [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT03-Objetos-Predefinidos-Del-Lenguaje/Generar-Contenido|textContent]], [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT03-Objetos-Predefinidos-Del-Lenguaje/Location-Navigator-E-History|location y navigator]], [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT03-Objetos-Predefinidos-Del-Lenguaje/Objeto-Date|Date]], [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT03-Objetos-Predefinidos-Del-Lenguaje/Ventanas-Secundarias|ventanas]].* Una página que muestre: el servidor (`hostname`) y el idioma; la nota guardada (o "Sin nota") con la fecha en que se guardó; y cuántas veces se ha recargado **en esta pestaña**. Botones: "Escribir nota" (con `prompt`; si se cancela o queda vacía, no cambia nada; guarda la nota y la fecha), "Borrar nota" (con `confirm`) y "Abrir ayuda" (abre `ayuda.html` en una ventana de 400 × 300).

> [!success]- Solución
> ```html
> <!-- index.html -->
> <p>Servidor: <span id="host"></span> · Idioma: <span id="idioma"></span></p>
> <p>Nota: <span id="nota"></span></p>
> <p>Recargas en esta pestaña: <span id="recargas"></span></p>
> <button id="escribir">Escribir nota</button>
> <button id="borrar">Borrar nota</button>
> <button id="ayuda">Abrir ayuda</button>
> <script src="app.js" defer></script>
> ```
> ```js
> // app.js
> document.querySelector("#host").textContent = location.hostname || "(archivo local)";
> document.querySelector("#idioma").textContent = navigator.language;
>
> const recargas = Number(sessionStorage.getItem("recargas") ?? 0) + 1;
> sessionStorage.setItem("recargas", recargas);
> document.querySelector("#recargas").textContent = recargas;
>
> function mostrarNota() {
>   const nota = localStorage.getItem("nota");
>   const fecha = localStorage.getItem("notaFecha");
>   document.querySelector("#nota").textContent =
>     nota === null ? "Sin nota" : `${nota} (guardada el ${fecha})`;
> }
> mostrarNota();
>
> document.querySelector("#escribir").addEventListener("click", () => {
>   const texto = prompt("Escribe la nota:");
>   if (texto === null || texto.trim() === "") return;   // cancelado o vacío
>   localStorage.setItem("nota", texto.trim());
>   localStorage.setItem("notaFecha", new Date().toLocaleString("es-ES"));
>   mostrarNota();
> });
>
> document.querySelector("#borrar").addEventListener("click", () => {
>   if (confirm("¿Borrar la nota?")) {
>     localStorage.removeItem("nota");
>     localStorage.removeItem("notaFecha");
>     mostrarNota();
>   }
> });
>
> let ventanaAyuda = null;
> document.querySelector("#ayuda").addEventListener("click", () => {
>   ventanaAyuda = window.open("ayuda.html", "ayuda", "width=400,height=300");
> });
> ```
> Comprobación: la nota sobrevive a cerrar el navegador; el contador de recargas vuelve a 1 en una pestaña nueva; `<b>hola</b>` como nota se ve como texto, sin negrita. En Application se ven las tres claves.

### Variantes para la cola de ejercicios

El ejercicio 3 es el que mezcla toda la unidad. Cuando la unidad se cierre (vía desde cero, fase 4), entra en la cola del plan de estudio y cada repetición rehace sin mirar la variante siguiente (Método de código, fase 5).

1. **+1 día:** el ejercicio 3 tal cual.
2. **+3 días:** varias notas en lugar de una: se guardan numeradas (`nota1`, `nota2`...) con un contador en `localStorage` y se muestran todas.
3. **+7 días:** la ventana de ayuda muestra la nota actual leyéndola de `localStorage` (misma web, mismo almacenamiento) y un botón "Cerrar ayuda" en la principal.
4. **+21 días:** con un array de notas guardado como JSON (`JSON.stringify` y `JSON.parse`, UD4) y una función por operación.
5. **Cada 21 días después:** reescribe el bloc con un formulario en lugar de `prompt` (UD5) y elementos creados con el DOM (UD6).

**Del aula, para mezclar:** la práctica integradora guiada del laboratorio (panel de seguimiento: `trim`, `Number`, `Math.round`, `localStorage` e `insertAdjacentHTML` juntos). Antes de entregar cualquier ejercicio, su lista de comprobación y el experimento 11: el valor literal y los identificadores del enunciado son parte del requisito.

## Dudas / por aclarar

Ninguna abierta.

## Material de clase

- Apuntes (copia en Markdown): UD3 · RA3 · Objetos predefinidos (interactivo); pierde solo el texto de los botones de las preguntas de opción.
- Ejemplo: Centro de control de una misión web (página para observar objetos nativos y del navegador en DevTools).
- Laboratorio interactivo: 12 experimentos de errores frecuentes, con su manual. Los experimentos 1 a 10 están enlazados desde "Errores encontrados" de cada concepto.
- Repaso interactivo del aula: [Pastillas de conocimiento UD3](https://aulavirtual33.educa.madrid.org/ies.juandelacierva.madrid/mod/scorm/view.php?id=158579) (paquete SCORM de autoevaluación; se abre con la sesión de EducaMadrid).

## Contenido de la unidad
```dataview
TABLE WITHOUT ID file.link AS "Nota", resumen
WHERE file.folder = this.file.folder AND file.path != this.file.path
SORT file.name ASC
```

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/_MOC|UT02 — Manejo del lenguaje]]: las instrucciones que aquí se aplican a objetos
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT04-Arrays-Funciones-Y-Objetos-Definidos-Por-El-Usuario/_MOC|UT04 — Arrays, funciones y objetos propios]]
- Desarrollo Web en Entorno Cliente

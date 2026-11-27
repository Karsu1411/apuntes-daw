---
tipo: moc
ambito: daw/año-2/dw-entorno-cliente/unidades/ut02-manejo-del-lenguaje-de-entorno-cliente
estado: activo
fecha: 2026-10-27
resumen: "RA2 (10 %): índice de la UT02, primeros programas en JavaScript (sentencias, variables y tipos, operadores, ámbito y conversiones; decisiones, bucles, prueba y depuración), con 26 notas de concepto y ejercicios que los mezclan"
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

# UT02 — Manejo del lenguaje de entorno cliente

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/_MOC|Unidades]]

## Descripción

Un programa en JavaScript guarda datos en variables con nombre, los transforma con operadores, decide qué camino seguir con `if` o `switch` y repite trabajo con bucles. Como el tipo va con el valor y los formularios entregan texto, hay que saber en cada momento si un dato es número o texto, comparar con `===` y convertir con `Number()`. Y como un programa puede ejecutarse sin errores y aun así estar mal, se prueba con casos límite y se observa con Console y breakpoints.

| CE | Qué hay que demostrar | Tema |
|---|---|---|
| a | Elegir un lenguaje de cliente según sus posibilidades | 1 |
| b | Usar variables y operadores | 2-3 |
| c | Identificar el ámbito de las variables | 4 |
| d | Reconocer y comprobar conversiones entre tipos | 4 |
| e | Usar mecanismos de decisión | 5 |
| f | Usar bucles y verificar su funcionamiento | 6 |
| g | Añadir comentarios al código | 1 y 7 |
| h | Usar herramientas para programar, probar y documentar | 7 |

El RA2 pesa un 10 % del módulo. Dentro del RA: actividad de aula 1 (sintaxis, 10 %), actividad de aula 2 (condicionales y bucles, 10 %), práctica integradora (30 %) y examen (50 %). Las tareas trabajan con la estructura `index.html` + `estilos.css` + `app.js`, se abren con Live Server (no con el botón ▶ de VS Code) y piden **predecir antes de ejecutar**. Enunciados: actividad 1, actividad 2 y práctica integradora.

**Repaso interactivo del aula:** [UD2 · Pastillas de conocimiento y autoevaluación](https://aulavirtual33.educa.madrid.org/ies.juandelacierva.madrid/mod/scorm/view.php?id=157858) (paquete SCORM con explicaciones y preguntas autocorregibles; intentos ilimitados, los errores no penalizan y no se ha abierto todavía). Necesita la sesión del aula iniciada.

Cada concepto tiene su nota, pensada como documentación para consultar al programar: qué es, sintaxis, ejemplo mínimo (comprobado con `node`), errores, cuándo usarlo y 1–2 tarjetas (`flashcards/dwec`). Los conceptos con el mismo nombre en Python enlazan a su equivalente.

## Estado actual

Convertida al formato por concepto el 2026-11-21 (antes, una sola nota `formato/clase` del 2026-10-27. Tramo 2 del plan de estudio; con la UT02 de Python hecha, buena parte se transfiere.

## Enlaces clave


**Tema 1 · Sentencias y comentarios**
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Sentencias-Y-Expresiones|Sentencias y expresiones]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Comentarios|Comentarios]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Tipos-De-Error|Tipos de error]]

**Tema 2 · Variables y tipos**
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Const-Let-Var|const, let y var]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Tipos-De-Datos|Tipos de datos]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Operador-Typeof|Operador typeof]]

**Tema 3 · Operadores**
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Operadores-Aritmeticos-Y-De-Asignacion|Operadores aritméticos y de asignación]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Comparacion-Estricta|Comparación estricta]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Operadores-Logicos|Operadores lógicos]]

**Tema 4 · Ámbito y conversiones**
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Ambito-De-Bloque|Ámbito de bloque]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Conversion-De-Tipos|Conversión de tipos]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Valor-NaN|NaN]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Truthy-Y-Falsy|Truthy y falsy]]

**Tema 5 · Decisiones**
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Sentencia-If-Else|if / else]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Else-If|else if]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Switch|switch]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Operador-Ternario|Operador ternario]]

**Tema 6 · Bucles**
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Bucle-For|Bucle for]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Bucle-While|Bucle while]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Bucle-Do-While|Bucle do...while]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Acumuladores-Y-Contadores|Acumuladores y contadores]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Sentencia-Break|break]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Sentencia-Continue|continue]]

**Tema 7 · Prueba y depuración**
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Metodos-De-Console|Métodos de console]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Depuracion-Con-Breakpoints|Depuración con breakpoints]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Casos-De-Prueba|Casos de prueba]]

## En mi entorno

- En clase: VS Code + Live Server + DevTools.
- En el portátil: los ejercicios de lógica se pueden ejecutar directamente con `node archivo.js` (Node 26), sin navegador. Para Console y breakpoints, un `index.html` con `<script src="app.js" defer>` servido con `python3 -m http.server 8000`.
- Carpeta: `~/dev/daw/entorno-cliente/ejercicios/ut02/`.

## Ejercicios

En `~/dev/daw/entorno-cliente/ejercicios/ut02/`, con `node archivo.js` o en el navegador. **Predecir primero** y escribir la predicción como comentario; luego ejecutar y comparar. Cada ejercicio mezcla varios conceptos. Al menos 10 minutos de intento antes de abrir la solución.

**1. Predicción de tipos y conversiones (fácil).** *Mezcla: [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Operador-Typeof|typeof]], [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Conversion-De-Tipos|conversiones]], [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Valor-NaN|NaN]], [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Comparacion-Estricta|===]], [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Operadores-Logicos|lógicos]], [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Operadores-Aritmeticos-Y-De-Asignacion|asignación]].* Sin ejecutar, escribe qué muestra cada línea; después compruébalo.

```js
console.log(typeof 25, typeof "25", typeof true, typeof undefined);
console.log("10" + 5, Number("10") + 5, "10" - 5);
console.log(Number("hola"), Number.isNaN(Number("hola")));
console.log(parseInt("18px"), Number("18px"), parseFloat("3.14abc"));
console.log("5" === 5, "5" == 5, 5 === 5);
console.log(10 > 5 && 2 === "2", 10 > 5 || 2 === "2", !(7 % 2 === 0));
let x = 3;
x += 2;
x *= 2;
console.log(x, x % 3);
```

> [!success]- Solución
> ```text
> number string boolean undefined
> 105 15 5
> NaN true
> 18 NaN 3.14
> false true true
> false true true
> 10 1
> ```
> `"10" + 5` concatena porque uno es texto; `"10" - 5` resta porque `-` solo existe para números. `Number("18px")` es `NaN` porque toda la cadena tiene que ser un número; `parseInt` lee solo el principio.

**2. Clasificador con `else if` y `switch` (fácil).** *Mezcla: [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Else-If|else if]], [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Switch|switch]], [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Bucle-For|for]], [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Casos-De-Prueba|casos límite]].* Escribe un programa que, para cada nota de `[9.5, 7, 6.99, 5, 4.99]`, muestre su calificación (Sobresaliente ≥ 9, Notable ≥ 7, Aprobado ≥ 5, No superado) con `if / else if`; y que, para cada día de `["lunes", "miércoles", "viernes", "sábado"]`, diga con un `switch` si hay clase de DWEC (lunes, miércoles y viernes) o no. Usa un `for` para recorrer cada lista.

> [!success]- Solución
> ```js
> const notas = [9.5, 7, 6.99, 5, 4.99];
> for (let i = 0; i < notas.length; i++) {
>   const nota = notas[i];
>   let resultado;
>   // De mayor a menor: se entra en la primera condición verdadera
>   if (nota >= 9) {
>     resultado = "Sobresaliente";
>   } else if (nota >= 7) {
>     resultado = "Notable";
>   } else if (nota >= 5) {
>     resultado = "Aprobado";
>   } else {
>     resultado = "No superado";
>   }
>   console.log(nota, resultado);
> }
>
> const dias = ["lunes", "miércoles", "viernes", "sábado"];
> for (let i = 0; i < dias.length; i++) {
>   switch (dias[i]) {
>     case "lunes":
>     case "miércoles":
>     case "viernes":            // varios case seguidos comparten el mismo bloque
>       console.log(dias[i], "→ clase de DWEC");
>       break;
>     default:
>       console.log(dias[i], "→ sin clase");
>   }
> }
> ```
> Salida esperada: `9.5 Sobresaliente`, `7 Notable`, `6.99 Aprobado`, `5 Aprobado`, `4.99 No superado`; lunes, miércoles y viernes con clase, sábado sin clase. El 7, el 5 y el 4.99 son los casos límite.

**3. Bucles, acumulador y validación (medio, el que mezcla toda la unidad).** *Mezcla: [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Conversion-De-Tipos|conversión]], [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Valor-NaN|validar]], [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Bucle-For|for]], [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Bucle-While|while]], [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Acumuladores-Y-Contadores|acumulador]], [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Sentencia-Continue|continue]], [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT02-Manejo-Del-Lenguaje-De-Entorno-Cliente/Metodos-De-Console|console.error]].* Partiendo de un texto `const entrada = "6";` (como si llegara de un formulario): (a) conviértelo y, si no es un número entero entre 1 y 10, muestra un error con `console.error` y no sigas; (b) con un `for`, muestra la tabla de multiplicar de ese número del 1 al 10 y acumula la suma de los resultados; (c) con un `while`, cuenta hacia atrás desde el número hasta 1 y luego muestra "¡Despegue!"; (d) con `continue`, muestra solo los números impares del 1 al número. Prueba con `"6"`, `"10"`, `"0"`, `"11"` y `"hola"`.

> [!success]- Solución
> ```js
> const entrada = "6";
> const n = Number(entrada);
>
> // Validación: entero entre 1 y 10
> if (!Number.isInteger(n) || n < 1 || n > 10) {
>   console.error(`Entrada no válida: "${entrada}"`);
> } else {
>   // (b) tabla con acumulador
>   let suma = 0;
>   for (let i = 1; i <= 10; i++) {
>     const resultado = n * i;
>     suma += resultado;
>     console.log(`${n} x ${i} = ${resultado}`);
>   }
>   console.log("Suma de la tabla:", suma);
>
>   // (c) cuenta atrás: la resta garantiza que termina
>   let cuenta = n;
>   while (cuenta >= 1) {
>     console.log(cuenta);
>     cuenta--;
>   }
>   console.log("¡Despegue!");
>
>   // (d) solo impares
>   for (let i = 1; i <= n; i++) {
>     if (i % 2 === 0) continue;
>     console.log("Impar:", i);
>   }
> }
> ```
> Comprobación: con `"6"` la suma de la tabla es 330, la cuenta atrás va de 6 a 1 y los impares son 1, 3 y 5; `"10"` es válido (límite); `"0"`, `"11"` y `"hola"` dan error. `Number.isInteger(NaN)` es `false`, así que `"hola"` también lo detecta.

### Variantes para la cola de ejercicios

El ejercicio 3 es el que mezcla toda la unidad. Cuando la unidad se cierre (vía desde cero, fase 4), entra en la cola del plan de estudio y cada repetición rehace sin mirar la variante siguiente (Método de código, fase 5).

1. **+1 día:** el ejercicio 3 tal cual, con las cinco entradas de prueba.
2. **+3 días:** la entrada se pide con un `do...while` hasta que sea válida (simulada con un array de intentos), y la tabla se para con `break` en el primer resultado mayor que 50.
3. **+7 días:** en el navegador: un `input` y un botón; al pulsar, se valida y la tabla se pinta en una lista (repaso de la UT01), con un breakpoint en el acumulador.
4. **+21 días:** el mismo programa con funciones y arrays (UD4): `validar(texto)`, `tabla(n)` que devuelve un array y `sumar(lista)`.
5. **Cada 21 días después:** el ejercicio equivalente en Python ([[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/_MOC|UT02 de Python]]) y en PHP (UT03 de DWES), anotando las diferencias.

## Dudas / por aclarar

- El enunciado de la práctica integradora dice "30 % del RA2" al principio y "40 % del RA2" en la entrega final. → Preguntas para el profesor
 → Preguntas para el profesor
- ¿El examen es tipo test, de completar código o de desarrollo? El aula solo dice "cuestionario". → Preguntas para el profesor

## Cómo lo aplico

Antes de ejecutar cualquier fragmento, predecir qué saldrá (es lo que piden las tareas y el examen); luego ejecutar y explicar la diferencia. Con datos de formularios, convertir y validar con `Number()` y `Number.isNaN()` antes de calcular. En cada `if`, probar el valor límite; en cada bucle, localizar qué variable hace que termine. Explicado línea a línea, el ejemplo mínimo: convierte el texto "5" a número; si es un número válido y positivo, suma de 1 a 5 en un acumulador y lo muestra; si no, avisa con `console.error`.

## Material de clase

- apuntes de la UD2 (versión ampliada)

### Apuntes originales de clase

Texto de la sección en el aula virtual (2026-10-27), tal cual. No hay volcado propio de clase.

```text
UD2_RA2 Manejo del lenguaje de entorno cliente
UD2-RA2
Actividad_Aula_Parte1
Apertura: miércoles, 7 de octubre de 2026, 00:00
Cierre: domingo, 11 de octubre de 2026, 00:00
Peso sobre el UD2-RA2
Sintaxis básica · 10 %
Actividad aula parte 2
Apertura: viernes, 16 de octubre de 2026, 00:00
Cierre: domingo, 25 de octubre de 2026, 23:00
Peso sobre el UD2-RA2
Condicionales_Bucles · 10 %
UD2 · Pastillas de conocimiento y autoevaluación · Sintaxis, decisiones y bucles
Recurso interactivo de repaso de la UD2. Revisa pequeñas explicaciones y ejemplos de JavaScript y comprueba tu comprensión mediante preguntas autocorregibles. Puedes repetir cada pregunta tantas veces como necesites; los errores no penalizan y después de cada respuesta recibirás una explicación.
UD2_RA2_Practica_Integradora
Apertura: sábado, 24 de octubre de 2026, 00:00
Cierre: martes, 27 de octubre de 2026, 23:00
Peso sobre el UD2-RA2 · 30 %
Programa corto con diagnóstico, decisiones y bucles.
En los cuadros para las respuestas podrán dar enter y escribir lo que crean necesario. No tienen que limitarse al tamaño del cuadro de texto.
Examen UD2-RA2
Abre: viernes, 30 de octubre de 2026, 19:30
Cierra: viernes, 30 de octubre de 2026, 20:45
30 oct. · Examen · 50 %
RA2 completo, individual.
```

## Contenido de la unidad
```dataview
TABLE WITHOUT ID file.link AS "Nota", resumen
WHERE file.folder = this.file.folder AND file.path != this.file.path
SORT file.name ASC
```

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Cliente/Unidades/UT01-Introduccion-Al-Entorno-Cliente/_MOC|UT01 — Introducción al entorno cliente]]: Console, Sources y Live Server
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT02-Insercion-De-Codigo-En-Paginas-Web/_MOC|UT02 de DWES]] y [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT03-Estructuras-De-Programacion/_MOC|UT03 de DWES]]: tipos, coerción y estructuras de control en PHP, para comparar

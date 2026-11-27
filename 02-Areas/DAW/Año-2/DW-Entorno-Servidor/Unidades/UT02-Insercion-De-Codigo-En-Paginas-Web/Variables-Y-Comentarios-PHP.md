---
tipo: apunte
ambito: daw/año-2/dw-entorno-servidor/unidades/ut02-insercion-de-codigo-en-paginas-web
estado: activo
fecha: 2026-11-21
resumen: "Las variables empiezan por $ y distinguen mayúsculas; comentarios con //, # o /* */; olvidar el $ en PHP 8 es un Error que para el script"
fuente: "Aula virtual de DWES (David Arroyo), U.T. 2 Inserción de código en páginas web (RA2): presentaciones «Radiografía de la web» y «PHP: la mente del camaleón», tabla de operadores del libro, infografía de navegación, ejercicios con soluciones y restaurante"
aliases: ["Variables (PHP)"]
autoria: ia
revisado_ia:
tags: [formato/concepto, tema/php, flashcards/dwes]
cssclasses: [karsu, karsu-tipo-apunte, karsu-formato-concepto, karsu-naturaleza-codigo]
---

> [!info]- Guía: Apunte
> Conocimiento que viene de una **fuente externa**: clase, libro, vídeo, curso...
> **formato/:** se elige al crear. `clase` añade *Apuntes originales de clase* y el aviso *Ampliado*.
> En DAW se añaden las secciones de la naturaleza del módulo (código, infra, visual...).
> **fuente:** autor, título o enlace.
> **resumen:** la idea principal en una línea.
> Secciones opcionales: comando **Insertar bloque**.

# Variables y comentarios en PHP

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT02-Insercion-De-Codigo-En-Paginas-Web/_MOC|UT02 — Inserción de código en páginas web]]

## Concepto

En PHP las variables empiezan por **`$`** y **distinguen mayúsculas** (`$nombre` y `$Nombre` son distintas); no se declaran: se crean al asignarlas. Comentarios: `//` o `#` de línea y `/* ... */` de bloque. Herencias: llaves, `;` y comentarios de C; el `$`, de Perl y la shell.

## Sintaxis

```php
<?php
$nombre = "Sam";     // variable
$Nombre = "Otra";    // distinta: mayúsculas
# también comentario de línea
/* comentario
   de bloque */
```

## Ejemplo mínimo

```php
<?php
$edad = 20;
$edad = $edad + 1;
echo "Edad: $edad
";
```
Salida: `Edad: 21`.

## Errores encontrados

- **Olvidar el `$`:** el material dice que PHP asume una constante y da un 0 silencioso; en PHP 8 es `Error: Undefined constant "nombre"` y el script se para (comprobado con PHP 8.0.30 el 2026-10-27).
- Usar una variable que no existe: `Warning: Undefined variable`.

## Cuándo usarlo frente a alternativas

- Nombres claros en minúscula (`$precioFinal` o `$precio_final`, siempre el mismo estilo).

## Preguntas de repaso
¿Qué pasa en PHP 8 si olvidas el `$` de una variable?;;`Error: Undefined constant`: PHP lo interpreta como una constante que no existe y para el script.

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT02-Insercion-De-Codigo-En-Paginas-Web/Tipos-Y-Coercion-PHP|Tipos y coerción]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT02-Insercion-De-Codigo-En-Paginas-Web/Echo-Print-Y-Comillas|echo, print y comillas]]

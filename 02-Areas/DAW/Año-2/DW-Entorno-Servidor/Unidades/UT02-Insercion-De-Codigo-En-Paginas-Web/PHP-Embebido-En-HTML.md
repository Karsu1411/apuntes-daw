---
tipo: apunte
ambito: daw/año-2/dw-entorno-servidor/unidades/ut02-insercion-de-codigo-en-paginas-web
estado: activo
fecha: 2026-11-21
resumen: "PHP entra y sale del HTML con <?php ... ?> y <?= ... ?>; el servidor ejecuta cada hueco y el navegador solo recibe el HTML generado"
fuente: "Aula virtual de DWES (David Arroyo), U.T. 2 Inserción de código en páginas web (RA2): presentaciones «Radiografía de la web» y «PHP: la mente del camaleón», tabla de operadores del libro, infografía de navegación, ejercicios con soluciones y restaurante"
aliases: ["Etiquetas PHP (DWES)"]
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

# PHP embebido en HTML

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT02-Insercion-De-Codigo-En-Paginas-Web/_MOC|UT02 — Inserción de código en páginas web]]

## Concepto

PHP nació como **motor de plantillas**: una página PHP es un HTML con **huecos**. `<?php ... ?>` abre un bloque de código y `<?= expresión ?>` imprime una expresión (equivale a `<?php echo ...; ?>`). El servidor ejecuta cada hueco, lo sustituye por lo que imprime y manda al navegador **HTML puro**: el PHP nunca sale del servidor. Al pedir una carpeta, Apache sirve su `index.php` (o `index.html`).

## Sintaxis

```php
<?php
$titulo = "Carta";        // lógica arriba
?>
<h1><?= $titulo ?></h1>   <!-- huecos en el HTML -->
<?php if ($titulo !== ""): ?>
  <p>Hay título</p>
<?php endif; ?>
```

## Ejemplo mínimo

```php
<?php $hora = date('H'); ?>
<p><?= $hora < 14 ? "Buenos días" : "Buenas tardes" ?></p>
```
Cómo verificarlo: en el navegador, Ctrl + U solo muestra `<p>Buenos días</p>` (o tardes): ni rastro del PHP.

## Errores encontrados

- Abrir el `.php` con doble clic (`file://`): el navegador muestra el código; hay que pedirlo al servidor (`http://localhost/...`).
- Comentarios HTML `<!-- -->` con datos privados: viajan al navegador. Los de PHP (`//`) no.

## Cuándo usarlo frente a alternativas

- Lógica PHP arriba (leer, validar, calcular, redirigir) y HTML abajo con `<?= ?>` en los huecos.

## Preguntas de repaso
¿Qué ve el navegador de una página PHP?;;Solo el HTML que genera el servidor; el código PHP nunca sale del servidor.
Diferencia entre `<?php ... ?>` y `<?= ... ?>`;;`<?php` abre un bloque de código; `<?= expr ?>` imprime una expresión, equivale a `<?php echo expr; ?>`.

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT02-Insercion-De-Codigo-En-Paginas-Web/Echo-Print-Y-Comillas|echo, print y comillas]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT01-Arquitecturas-Y-Tecnologias-De-Servidor/Ciclo-Peticion-Respuesta|Ciclo petición-respuesta (UT01)]]

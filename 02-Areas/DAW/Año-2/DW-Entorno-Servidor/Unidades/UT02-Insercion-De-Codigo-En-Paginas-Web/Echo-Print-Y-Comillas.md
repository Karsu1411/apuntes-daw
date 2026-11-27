---
tipo: apunte
ambito: daw/año-2/dw-entorno-servidor/unidades/ut02-insercion-de-codigo-en-paginas-web
estado: activo
fecha: 2026-11-21
resumen: "Las comillas dobles expanden variables y \\n, las simples imprimen tal cual; echo admite varios argumentos separados por comas, print uno; . concatena"
fuente: "Aula virtual de DWES (David Arroyo), U.T. 2 Inserción de código en páginas web (RA2): presentaciones «Radiografía de la web» y «PHP: la mente del camaleón», tabla de operadores del libro, infografía de navegación, ejercicios con soluciones y restaurante"
aliases: ["echo y comillas (PHP)"]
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

# echo, print y comillas

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT02-Insercion-De-Codigo-En-Paginas-Web/_MOC|UT02 — Inserción de código en páginas web]]

## Concepto

Las **comillas dobles** expanden las variables y las secuencias como `\n`; las **simples** imprimen el texto **tal cual**. `echo` admite **varios argumentos** separados por comas; `print` funciona como una función de un solo argumento. El operador **`.`** concatena cadenas.

## Sintaxis

```php
<?php
$nombre = "Sam";
echo "Hola $nombre\n";         // Hola Sam
echo 'Hola $nombre\n';         // Hola $nombre\n (literal)
echo "Hola ", $nombre, "\n";   // varios argumentos
print("Hola " . $nombre);      // uno solo, concatenado
echo "Total: {$precio}€";      // llaves para delimitar la variable
```

## Ejemplo mínimo

```php
<?php
$n = 7;
echo 'Valor: $n\n', "\n", "Valor: $n\n";
```
Salida: `Valor: $n\n` en una línea y `Valor: 7` en la siguiente.

## Errores encontrados

- Comillas simples cuando se quería el valor de la variable.
- `"Total: $precio€"` funciona, pero `"$precioEUR"` busca una variable `$precioEUR`: con llaves, `"{$precio}EUR"`.

## Cuándo usarlo frente a alternativas

- Simples para texto fijo; dobles (o `.`) cuando hay variables; `<?= ?>` dentro del HTML.

## Preguntas de repaso
¿Qué imprime `echo 'Hola $nombre';` y qué imprime con comillas dobles?;;Con simples, el texto literal `Hola $nombre`; con dobles, el valor de la variable (`Hola Sam`).
Diferencia entre `echo` y `print`;;`echo` admite varios argumentos separados por comas; `print` funciona como función de un solo argumento. Imprimen lo mismo.

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT02-Insercion-De-Codigo-En-Paginas-Web/PHP-Embebido-En-HTML|PHP embebido en HTML]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT02-Insercion-De-Codigo-En-Paginas-Web/Tipos-Y-Coercion-PHP|Tipos y coerción]]

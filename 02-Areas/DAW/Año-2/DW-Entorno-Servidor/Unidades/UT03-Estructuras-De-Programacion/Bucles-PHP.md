---
tipo: apunte
ambito: daw/año-2/dw-entorno-servidor/unidades/ut03-estructuras-de-programacion
estado: activo
fecha: 2026-11-21
resumen: "while (comprueba antes, fin desconocido), do-while (al menos una vez), for (vueltas conocidas, control en la cabecera); break sale y continue salta; sin actualizar la variable, bucle infinito"
fuente: "Aula virtual de DWES (David Arroyo), U.T. 3 Estructuras de programación (RA3): presentaciones de formularios, estructuras de control, arrays y funciones, ejercicios de sentencias de control y arrays, y restaurante con reglas de negocio"
aliases: ["while y for (PHP)"]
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

# Bucles en PHP

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT03-Estructuras-De-Programacion/_MOC|UT03 — Estructuras de programación]]

## Concepto

`while` comprueba **antes** (puede no ejecutarse); `do-while` comprueba **después** (al menos una vez); `for` lleva la variable de control en la cabecera (número de vueltas conocido). `break` sale del bucle y `continue` salta al siguiente ciclo. Bucle infinito: la condición nunca cambia porque falta actualizar la variable. Para arrays, mejor [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT03-Estructuras-De-Programacion/Foreach|foreach]].

## Sintaxis

| | `while` | `do-while` | `for` |
|---|---|---|---|
| Comprueba | Antes | Después | Antes |
| Vueltas mínimas | 0 | 1 | 0 |
| Variable de control | A mano | A mano | En la cabecera |

## Ejemplo mínimo

```php
<?php
$fuel = 3;
while ($fuel > 0) {
    echo "Combustible: $fuel\n";
    $fuel = $fuel - 1;          // sin esto, infinito
}
for ($i = 1; $i <= 10; $i++) {
    if ($i % 3 !== 0) continue;
    echo "Múltiplo de 3: $i\n";
}
```

## Errores encontrados

- La diapositiva escribe `if fuel > 1` para un bucle: un `if` no repite; es `while ($fuel > 1)`.
- Olvidar actualizar la variable del `while`.

## Cuándo usarlo frente a alternativas

- `for` con contador; `while` con condición; `foreach` para recorrer arrays.

## Preguntas de repaso
Diferencia entre `while` y `do-while`;;`while` comprueba antes y puede no ejecutarse; `do-while` ejecuta y luego comprueba: al menos una vez.

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT03-Estructuras-De-Programacion/Foreach|foreach]]
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT03-Estructuras-De-Programacion/Estructuras-De-Control-PHP|if y switch]]

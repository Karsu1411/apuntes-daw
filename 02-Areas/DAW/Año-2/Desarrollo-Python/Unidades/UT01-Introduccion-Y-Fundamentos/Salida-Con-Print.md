---
tipo: apunte
ambito: daw/año-2/desarrollo-python/unidades/ut01-introduccion-y-fundamentos
estado: activo
fecha: 2026-11-21
resumen: "print() muestra valores separados por espacios; las f-strings (f\"{total:.2f} €\") meten variables en el texto y dan formato sin cambiar el valor"
fuente: "Aula virtual de Python (Giacomo Lepore), UD1 · RA1: cierre de la UD1 y guía «Aprender de los errores del examen UD1»"
aliases: ["print y f-strings (Python)"]
autoria: ia
revisado_ia:
tags: [formato/concepto, tema/python, tema/programacion, flashcards/python]
cssclasses: [karsu, karsu-tipo-apunte, karsu-formato-concepto, karsu-naturaleza-codigo]
---

> [!info]- Guía: Apunte
> Conocimiento que viene de una **fuente externa**: clase, libro, vídeo, curso...
> **formato/:** se elige al crear. `clase` añade *Apuntes originales de clase* y el aviso *Ampliado*.
> En DAW se añaden las secciones de la naturaleza del módulo (código, infra, visual...).
> **fuente:** autor, título o enlace.
> **resumen:** la idea principal en una línea.
> Secciones opcionales: comando **Insertar bloque**.

# Salida con print() y f-strings

**Parte de:** [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT01-Introduccion-Y-Fundamentos/_MOC|UT01 — Introducción y fundamentos]]

## Concepto

`print()` muestra en pantalla los valores que recibe, separados por espacios. Una **f-string** (`f"..."`) mete variables entre llaves dentro del texto; tras `:` va el formato: `.2f` son dos decimales en punto fijo. El formato solo cambia **cómo se muestra**: el valor guardado conserva todos sus decimales.

## Sintaxis

```python
print("Total:", total, "€")          # valores separados por espacios
print(f"Total: {total:.2f} €")       # dos decimales
print(f"IVA ({IVA * 100:.0f} %)")    # expresión dentro de las llaves
print()                               # línea en blanco
```

## Ejemplo mínimo

```python
importe_iva = 42.5 * 0.21
print(importe_iva)
print(f"IVA: {importe_iva:.2f} €")
```
Salida: `8.924999999999999` y `IVA: 8.92 €`. El 8,925 exacto no se puede guardar en binario y queda un poco por debajo, así que redondea a 8.92: los `float` tienen esos restos, y por eso el formato se aplica solo al mostrar.

## Errores encontrados

- **Importes sin `:.2f`** (`30.855 €`) o **etiquetas que no corresponden** (llamar "IVA" al total con IVA; poner € a una cantidad): errores de la prueba.
- Olvidar la `f` delante: se imprime `{total}` literalmente.

## Cuándo usarlo frente a alternativas

- f-string siempre que se mezclen texto y valores o haga falta formato; `print(a, b)` para pruebas rápidas.

## Preguntas de repaso
Escribe cómo mostrar `total` con dos decimales y el símbolo de euro;;`print(f"Total: {total:.2f} €")`

## Relacionado
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT01-Introduccion-Y-Fundamentos/Entrada-Con-Input|Entrada con input()]]
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT01-Introduccion-Y-Fundamentos/Estructura-De-Un-Programa|Estructura de un programa]]

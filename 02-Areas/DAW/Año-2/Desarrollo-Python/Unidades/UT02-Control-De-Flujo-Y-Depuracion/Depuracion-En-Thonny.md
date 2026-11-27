---
tipo: apunte
ambito: daw/año-2/desarrollo-python/unidades/ut02-control-de-flujo-y-depuracion
estado: activo
fecha: 2026-10-29
resumen: "El depurador de Thonny ejecuta el programa paso a paso y enseña el valor de cada variable: es como se encuentran los errores lógicos"
fuente: "Aula virtual de Python (Giacomo Lepore), UD2: teoría \"UD2 · Fundamentos del lenguaje de programación Python\" (§11) y Taller 2 (repetir, saltar y controlar errores)"
aliases: ["Depuración en Thonny (Python)"]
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

# Depuración en Thonny

**Parte de:** [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/_MOC|UT02 — Control de flujo y depuración]]

## Concepto

El modo de depuración de Thonny ejecuta el programa paso a paso y enseña el valor de cada variable y la instrucción siguiente. Es la forma de encontrar los [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Tipos-De-Error|errores lógicos]]: ver en qué línea el valor real se separa del esperado.

## Sintaxis

| Acción | Botón o tecla |
|---|---|
| Empezar a depurar | Botón del insecto (`Ctrl+F5`) |
| Avanzar una línea | *Step over* (`F6`) |
| Entrar dentro de la instrucción | *Step into* (`F7`) |
| Parar | Botón rojo *Stop* (`Ctrl+F2`) |
| Ver las variables | Menú *Ver → Variables* |

## Ejemplo mínimo

```python
# Debería dar 6.5 (media de 5, 6, 7 y 8)
suma = 0
cantidad = 0
for nota in range(5, 9):
    suma += nota
    cantidad = 1          # error: debería ser cantidad += 1
print("Media:", suma / cantidad)   # 26.0
```

## Errores encontrados

- Depurar sin saber qué valor debería tener cada variable: se ve cómo cambian, pero no cuándo está mal. Antes, calcular a mano dos o tres vueltas.
- Entrar con `F7` en cada instrucción (también en `print`) y perderse: para avanzar, `F6`.
- Llenar el código de `print` para depurar y olvidar quitarlos.

En el ejemplo, con `F6` se ve que `cantidad` vale 1 en todas las vueltas: ahí está el error.

## Cuándo usarlo frente a alternativas

- **Depurador:** errores lógicos, sobre todo en bucles (ver cómo cambian contadores y [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Acumuladores-Y-Contadores|acumuladores]] vuelta a vuelta).
- **`print` temporal:** una comprobación rápida, o fuera de Thonny (`python3 archivo.py`).
- **Con un error de ejecución:** primero leer el `Traceback`, que ya dice la línea ([[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Tipos-De-Error|tipos de error]]).

## Preguntas de repaso
¿Para qué sirve el modo de depuración de Thonny?;;Para ejecutar paso a paso y ver el valor de cada variable y la siguiente instrucción, y así encontrar errores lógicos.
En el depurador de Thonny, ¿qué hacen `F6` y `F7`?;;`F6` avanza a la línea siguiente; `F7` entra dentro de la instrucción.
¿Qué hay que saber antes de depurar paso a paso?;;Qué valor debería tener cada variable, para ver en qué línea se separa del real.

## Relacionado
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Tipos-De-Error|Tipos de error]]: qué se busca al depurar
- [[02-Areas/DAW/Año-2/Desarrollo-Python/Unidades/UT02-Control-De-Flujo-Y-Depuracion/Acumuladores-Y-Contadores|Acumuladores y contadores]]: lo que más se vigila en los bucles

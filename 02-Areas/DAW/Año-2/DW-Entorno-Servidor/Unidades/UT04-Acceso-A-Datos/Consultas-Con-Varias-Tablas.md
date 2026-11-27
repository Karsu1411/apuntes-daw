---
tipo: apunte
ambito: daw/año-2/dw-entorno-servidor/unidades/ut04-acceso-a-datos
estado: activo
fecha: 2026-11-20
resumen: "Una operación de negocio suele cruzar tablas (líneas de pedido con productos): JOIN por la clave foránea, agregados con GROUP BY y HAVING, y el resultado se trata como cualquier otro array de filas"
fuente: "Aula virtual de DWES (David Arroyo), U.T. 4 Acceso a datos (RA6), soluciones «Tienda online» y «Registros de accesos web», y esquemas tienda.sql y Pedidos.sql"
aliases: ["JOIN y GROUP BY desde PDO (PHP)"]
autoria: ia
revisado_ia:
tags: [formato/concepto, tema/php, tema/base-de-datos, flashcards/dwes]
cssclasses: [karsu, karsu-tipo-apunte, karsu-formato-concepto, karsu-naturaleza-codigo]
---

> [!info]- Guía: Apunte
> Conocimiento que viene de una **fuente externa**: clase, libro, vídeo, curso...
> **formato/:** se elige al crear. `clase` añade *Apuntes originales de clase* y el aviso *Ampliado*.
> En DAW se añaden las secciones de la naturaleza del módulo (código, infra, visual...).
> **fuente:** autor, título o enlace.
> **resumen:** la idea principal en una línea.
> Secciones opcionales: comando **Insertar bloque**.

# Consultas con varias tablas

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/_MOC|UT04 — Acceso a datos]]

## Concepto

Las reglas de negocio casi nunca viven en una sola tabla: el total de un pedido sale de sus líneas y del precio de cada producto. Se cruzan las tablas por su **clave foránea** (`JOIN`) y, si hace falta resumir, se agrupa (`GROUP BY`) con funciones de agregado (`SUM`, `COUNT`) y se filtran los grupos con `HAVING`. Desde PHP es una consulta más: preparada si lleva datos y con sus filas en un array. El RA6 pide al menos una operación así.

## Sintaxis

```sql
-- JOIN explícito (equivale al FROM a, b WHERE a.x = b.y que usan las soluciones del aula)
SELECT l.cod_producto, p.precio * l.cantidad AS importe
FROM linea_pedido l
JOIN producto p ON p.codigo = l.cod_producto
WHERE l.cod_pedido = :pedido;

-- Agregados
SELECT SUM(p.precio * l.cantidad) AS total FROM ... WHERE l.cod_pedido = :pedido;
SELECT cod_producto, SUM(cantidad) AS vendidas
FROM linea_pedido l JOIN pedido pe ON pe.codigo = l.cod_pedido
WHERE pe.estado = 'FINALIZADO'
GROUP BY cod_producto
ORDER BY vendidas DESC
LIMIT 5;
-- HAVING filtra grupos: GROUP BY URL HAVING COUNT(*) = :maximo
```

## Ejemplo mínimo

```php
<?php
require_once 'pdo.php';
$bd = conectar();
$stmt = $bd->prepare('SELECT SUM(p.precio * l.cantidad)
                      FROM linea_pedido l JOIN producto p ON p.codigo = l.cod_producto
                      WHERE l.cod_pedido = ?');
$stmt->execute(['PE1']);
echo 'Total de PE1: ', $stmt->fetchColumn(), " €\n";   // 3·30,90 + 3·12,90 = 131.40
```

## Errores encontrados

- Olvidar la condición de unión en `FROM a, b`: producto cartesiano (cada fila con todas las de la otra tabla).
- Columna ambigua (`codigo` en dos tablas): `Column 'codigo' in field list is ambiguous`; se califica con alias (`p.codigo`).
- En la solución del aula de "los cinco más vendidos", la consulta ordena por código y pone `LIMIT 2`; para "los más vendidos" se ordena por la suma (`ORDER BY total DESC`) y `LIMIT 5`.
- Filtrar un agregado con `WHERE` (`WHERE COUNT(*) > 3`): error; los grupos se filtran con `HAVING`.

## Cuándo usarlo frente a alternativas

- **SQL frente a PHP:** contar, sumar y filtrar lo hace mejor la base de datos (`GROUP BY`) que un bucle en PHP sobre todas las filas; la solución "Registros de accesos web" hace algunos cálculos en PHP sobre arrays para practicar arrays, no porque sea lo habitual.
- **`JOIN` explícito frente a `FROM a, b WHERE`:** el mismo resultado; el `JOIN` separa la unión del filtro y evita el producto cartesiano por descuido.

## Preguntas de repaso
Consulta con el importe total del pedido `PE1` cruzando `linea_pedido` y `producto`;;`SELECT SUM(p.precio * l.cantidad) FROM linea_pedido l JOIN producto p ON p.codigo = l.cod_producto WHERE l.cod_pedido = 'PE1'`
Diferencia entre `WHERE` y `HAVING`;;`WHERE` filtra filas antes de agrupar; `HAVING` filtra grupos después de `GROUP BY` (con agregados).
¿Qué pasa si en `FROM a, b` falta la condición que une las tablas?;;Sale el producto cartesiano: cada fila de una tabla combinada con todas las de la otra.

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Transacciones-PDO|Transacciones]]: cuando la operación además modifica varias tablas
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Integridad-Referencial|Integridad referencial]]
- Chuleta SQL de Año 1

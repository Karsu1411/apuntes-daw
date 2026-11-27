---
tipo: apunte
ambito: daw/año-2/dw-entorno-servidor/unidades/ut04-acceso-a-datos
estado: activo
fecha: 2026-11-20
resumen: "Cuando una operación de negocio modifica varias tablas, se envuelve en beginTransaction() y commit(); si algo falla, rollBack() en el catch deshace todo"
fuente: "Aula virtual de DWES (David Arroyo), U.T. 4 Acceso a datos (RA6), infografía «Acceso a bases de datos en PHP con PDO» y enunciado de RA6 (fase 5)"
aliases: ["beginTransaction y commit (PHP)"]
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

# Transacciones con PDO

**Parte de:** [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/_MOC|UT04 — Acceso a datos]]

## Concepto

Una **transacción** agrupa varias sentencias para que se apliquen **todas o ninguna**. Hace falta cuando una misma operación de negocio toca varias tablas o filas (servir un pedido: restar stock y marcar el pedido como servido): si la segunda falla, la primera no puede quedarse a medias. Con PDO: `beginTransaction()`, las consultas, `commit()`; ante una excepción, `rollBack()`. El RA6 la exige en operaciones compuestas, no en las de una sola sentencia.

## Sintaxis

```php
try {
    $bd->beginTransaction();
    // varias consultas
    $bd->commit();
} catch (PDOException $e) {
    if ($bd->inTransaction()) {
        $bd->rollBack();
    }
    error_log($e->getMessage());
}
```

## Ejemplo mínimo

Servir el pedido `PE1` de `tienda_online` (la operación del ejercicio "Tienda online" del aula, con transacción):

```php
<?php
require_once 'pdo.php';
$bd = conectar();
try {
    $bd->beginTransaction();
    $stmt = $bd->prepare('UPDATE producto p JOIN linea_pedido l ON p.codigo = l.cod_producto
                          SET p.stock = p.stock - l.cantidad WHERE l.cod_pedido = ?');
    $stmt->execute(['PE1']);
    $stmt = $bd->prepare("UPDATE pedido SET estado = 'FINALIZADO' WHERE codigo = ?");
    $stmt->execute(['PE1']);
    $bd->commit();
    echo "Pedido servido\n";
} catch (PDOException $e) {
    if ($bd->inTransaction()) {
        $bd->rollBack();
    }
    error_log($e->getMessage());
    echo "No se ha podido servir el pedido\n";
}
```

Cómo verificarlo: rompe a propósito la segunda consulta (una columna que no existe) y comprueba que el stock **no** ha bajado.

## Errores encontrados

- Hacer las dos actualizaciones sin transacción (como la solución del aula): si la segunda falla, el stock queda restado y el pedido sin servir.
- `rollBack()` sin transacción activa: lanza otra excepción; se comprueba con `inTransaction()`.
- Tablas MyISAM: no admiten transacciones; las del aula son InnoDB.
- Transacciones sin `ERRMODE_EXCEPTION`: el error no salta al `catch` y se hace `commit()` igualmente.

## Cuándo usarlo frente a alternativas

- **Transacción frente a sentencia suelta:** solo cuando varias sentencias forman una operación indivisible; una sola sentencia ya es atómica.

## Preguntas de repaso
¿Cuándo hace falta una transacción?;;Cuando una operación de negocio modifica varias tablas o filas y tiene que aplicarse entera o nada.
Esqueleto de una transacción con PDO
?
```php
try {
    $bd->beginTransaction();
    // consultas
    $bd->commit();
} catch (PDOException $e) {
    if ($bd->inTransaction()) $bd->rollBack();
}
```

¿Para qué sirve `inTransaction()`?;;Para comprobar que hay una transacción activa antes de hacer `rollBack()`.

## Relacionado
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Modos-De-Error-PDO|Modos de error de PDO]]: sin excepciones no hay `catch`
- [[02-Areas/DAW/Año-2/DW-Entorno-Servidor/Unidades/UT04-Acceso-A-Datos/Consultas-Con-Varias-Tablas|Consultas con varias tablas]]

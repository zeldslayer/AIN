# 01: Primer candidato local y reapertura

**ID:** AIN-01 · **Parent:** SPEC-001
**Status:** closed · aceptación AIN-01 satisfecha 2026-12-09
**Ejecución:** autorizado únicamente AIN-01 el 2026-12-05; cerrado por aceptación explícita del usuario el 2026-12-09 (v1.79).
**Blocked by:** None (raíz técnica); cierre satisfecho.
**Contrato vinculante:** SPEC-001 §§2,4.1–4.2,4.8; WF-19 §9; MODELO_DATOS; WF-20 §§18–19. CONTEXTO y resoluciones tardías prevalecen.

## What to build
Abrir AIN en Windows sin servidor, crear un candidato mínimo de una división, asignar AS permanente, editar metadatos, confirmar revisión y reabrir la misma ficha desde SQLite. Sembrar las cuatro divisiones sin simular sus campos específicos.

## Acceptance criteria — historias asignadas (CA de SPEC-001)

- [x] **US-003** — Como curador, quiero asignar un ID AS global permanente, para mantener identidad a lo largo del tiempo. **CA:** Cambiar nombre, W, región o código no cambia AS; no reutilizar IDs retirados.
- [x] **US-084** — Como operador, quiero guardar todo el catálogo en SQLite local, para mantener una autoridad única. **CA:** Reapertura conserva AS/revisión, geometría, referencias y estados; Excel no es segundo maestro.
- [x] **US-088** — Como operador, quiero respaldar antes de migración, para evitar pérdida de datos. **CA:** Copia previa y migración explícita; histórico y referencias publicadas preservados; sin exigir Git/nube.
- [x] **US-089** — Como autor, quiero distinguir dato conocido, desconocido, no aplicable y pendiente, para no fabricar valores. **CA:** Cero/false/None nativo conocido separado de null con motivo; original y adaptación independientes.

## Criterios adicionales ratificados / demo verificable

- [x] Crear, editar y consultar por AS desde GUI y caso de uso; identidad y revisión persistentes, no histórico de cada pulsación.
- [x] Representar los cuatro estados de dato y demostrar una transacción fallida sin escritura parcial.
- [x] Probar migración explícita de una base de prueba con copia previa y conservación de relaciones; el esquema y la estrategia de empaquetado siguen por concretar.

## Escenarios AT a cargo

- [ ] **AT-14 (integrado; contribución local AIN-01 satisfecha)** — Transacciones y reinicio SQLite. Resultado: Datos e historial íntegros; operación fallida no aplica parcialmente; copia previa a migración. Contribuyen AIN-27, AIN-29. La parte integrada posterior se verifica al completar AIN-27, AIN-29 y en AIN-32; no dar por ejecutada antes.

AT a los que contribuye (sin duplicar propiedad): AT-12, AT-24.

## Dependencia documental / límites
No requiere originales externos para el comportamiento general; usar ejemplos sintéticos identificados.

## Cierre del ticket
Demostración observable en GUI/caso de uso aplicable, persistencia transaccional de cambios y pruebas en frontera pública según SPEC-001 §5. Mantener verde la suite ya existente cuando se implemente; datos sintéticos identificados, sin certificar CS1. Registrar CA satisfechos, pendientes y evidencia de ejecución. No ampliar alcance ni decidir dimensiones de candidatos por ausencia de fuente. No iniciar hasta autorización expresa independiente.

## Evidencia de ejecución v1.77
Los cuatro CA primarios se verificaron en frontera del núcleo, con fixtures sintéticas; el criterio adicional GUI/caso de uso se mantiene abierto por falta de Qt y Windows. AT-14 local probado; no marcar AT integrado completo. 5 pruebas aprobadas, 1 omitida, 0 fallos en ejecución final. Ver [resultado](../../../codigo/evidencia/resultado-final.txt), [revisión](../../../codigo/evidencia/REVISION.md) y [arranque/demo](../../../codigo/README.md). Python 3.13.5, SQLite 3.46.1 Linux. PySide6 no instalado; intento de instalación sin distribución disponible. No existe certificación CS1.

## Adenda v1.78 — corrección de pruebas AIN-01 (2026-12-09)
Evidencia Windows v1.77 aportada por el usuario: 5/6 ok, incluida GUI Qt offscreen; migración ERROR en limpieza temporal WinError 32, dos conexiones abiertas. Python315 en traceback (versión exacta no confirmada). Se corrigen ambas fixtures SQLite de `codigo/tests/test_catalog.py` con cierre explícito conservando transacciones. Reproducción Linux de dos ResourceWarning antes; después 5 ok, 1 omitido (sin Qt), sin ResourceWarning. Código productivo, DDL y SPEC-001 intactos. Ver `codigo/evidencia/v1.78-windows.md` y logs antes/después. AIN-01 sigue en curso hasta suite 6/6 Windows y demo manual nativa; versiones Python/PySide6/Qt/SQLite/Windows pendientes de registrar. No avanzar AIN-02 ni otros tickets; 1 iniciado, 0 cerrados, 31 sin iniciar; 49 aristas y 40/40 WF cerrados intactos. AT-14 integrado pendiente AIN-27/29/32.

## Adenda v1.79 — cierre AIN-01 (2026-12-09)
El usuario aportó suite corregida Windows 6/6 OK (0.182 s, sin ResourceWarning), arranque gráfico nativo y confirmación explícita de las ocho comprobaciones manuales de creación, edición y reapertura. Entorno reportado: Windows 10 build 19045 AMD64, Python 3.15.3, SQLite 3.53.4, PySide6 6.12.1, Qt 6.12.1. Los avisos Qt de fuentes y propagateSizeHints permanecen, sin fallo observado. Evidencia y alcance en `codigo/evidencia/v1.79-aceptacion.md`. AIN-01 cerrado; 1 iniciado acumulado, 1 cerrado, 0 en curso, 31 sin iniciar. AIN-02 es la única frontera técnicamente disponible, pero no está autorizado ni iniciado; no ejecutar hasta nueva orden expresa. Los 32 tickets, 49 aristas, 97 US, 24 AT, 36 P101 y 40/40 WF cerrados permanecen intactos. AT-14 local satisfecho; AT-14 integrado pendiente AIN-27/29/32; AT-12 y AT-24 no completos. No se modifica código, pruebas, esquema, dependencias instalables ni SPEC-001; no certificación CS1. Esta adenda prevalece sobre estados históricos anteriores.

Cierre: 4/4 CA primarios y 3/3 criterios adicionales satisfechos con evidencia combinada de núcleo, Qt y confirmación manual. No se afirma ejecución manual de cada variante del README extendido; las variantes de identidad y dato están cubiertas por pruebas automatizadas. La casilla AT-14 integrada permanece abierta por diseño y no bloquea el cierre del incremento.
